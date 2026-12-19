"""Tests de la segunda ronda del contrato LG19 (`lg_monitor.py` → `lg_grafo.py`).

Se ejecutan sin red, sin Catala y sin tocar `sources/` ni `src/` del repositorio: el corpus es un
repo mínimo en un directorio temporal, con la forma de los ficheros reales (frontmatter de
legalize-es, encabezados `###### Artículo N.`, módulo de `src/` que cita la fuente y su test).

Lo que fijan estos tests:

1. **La clase de cambio canónica.** El monitor emite `payload.cambio` (`alta`, `modificacion`,
   `baja`), sigue leyendo y emitiendo el `payload.change` anterior y **rechaza** un evento cuyas dos
   claves se contradicen, en vez de quedarse con una de las dos.
2. **La identificación del cambio.** El precepto va con su clave (`art-24`, no `art. 24`), con su
   fuente (`payload.source_id`), su BOE ID y su ejercicio; el grafo los usa para identificar el nodo
   real (`LEY_A#art-24`) y lo que no se puede identificar sale como `no_resuelto`, no desaparece.
3. **La cadena de verdad, extremo a extremo.** La reforma del art. 24 del 10 al 12 por ciento se
   detecta con la **salida directa del monitor** (`scan` por su CLI, JSON por stdout) y ese evento
   produce **impacto real** en el grafo (`impacto --events`), con el BOE, el ejercicio y los nodos
   alcanzados.
"""

from __future__ import annotations

import hashlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_grafo  # noqa: E402
import lg_monitor  # noqa: E402

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40

#: La ley de la reforma: el art. 24 lleva el porcentaje que el cambio real mueve del 10 al 12.
LEY_A = """---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 24. Rendimiento en caso de parentesco.

El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.

###### Artículo 25. Otro precepto.

El artículo 25 se remite al artículo 24 de esta Ley.
"""

#: La misma ley antes de la redacción con efectos 2027: también indexa el art. 24 (ambigüedad).
LEY_A_PRE2027 = """---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2025-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 24. Rendimiento en caso de parentesco.

El rendimiento neto total no podrá ser inferior al 8 por ciento del valor catastral.
"""

#: Una segunda ley con su propio art. 24: sin fuente en el evento, el precepto es ambiguo.
LEY_B = """---
title: "Ley 2/2021, de 1 de enero, de prueba"
identifier: "BOE-A-2021-0002"
publication_date: "2021-01-10"
last_updated: "2026-03-27"
status: "in_force"
---

# Ley 2/2021, de 1 de enero, de prueba

###### Artículo 24. Otro precepto distinto.

Texto del art. 24 de la segunda ley, que no habla de porcentajes.
"""

#: El módulo cita el art. 24 con su fuente delante: la cita se resuelve sin revisión.
MODULE = """\
> Module Parentesco

# Copiado de `sources/ley_a.md`

## Artículo 24. Rendimiento en caso de parentesco.

El art. 24 fija el límite del rendimiento neto del arrendamiento.

```catala-metadata
declaration scope Limite:
  # Art. 24.
  output porcentaje content decimal
```

```catala
scope Limite:
  definition porcentaje equals 0.10
```
"""

TEST_MODULE = """\
> Using Parentesco

# Tests — `Parentesco` (art. 24 Ley 1/2020)

Los casos de frontera del art. 24 se calculan a mano desde el BOE.

```catala
#[test]
declaration scope Test_Limite:
  output decimal scope Parentesco.Limite
```
"""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def by_code(events: list[dict], code: str) -> list[dict]:
    return [event for event in events if event["payload"].get("code") == code]


def by_tipo(events: list[dict], tipo: str) -> list[dict]:
    return [event for event in events if event["payload"].get("tipo") == tipo]


class Fixture:
    """Repo mínimo: dos leyes (una con instantánea `pre2027`), un módulo y su test."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "src" / "lirpf" / "2026").mkdir(parents=True)
        (root / "src" / "lirpf" / "tests").mkdir(parents=True)
        (root / "sources" / "ley_a.md").write_text(LEY_A, encoding="utf-8")
        (root / "sources" / "ley_a_pre2027.md").write_text(LEY_A_PRE2027, encoding="utf-8")
        (root / "sources" / "ley_b.md").write_text(LEY_B, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "parentesco.catala_en.md").write_text(
            MODULE, encoding="utf-8"
        )
        (root / "src" / "lirpf" / "tests" / "test_parentesco.catala_en.md").write_text(
            TEST_MODULE, encoding="utf-8"
        )
        self.write_manifest()

    def manifest(self) -> dict:
        return {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [
                self._entry(
                    "LEY_A",
                    "BOE-A-2020-0001",
                    "sources/ley_a.md",
                    COMMIT_A,
                    source_effective_date="2026-11-26",
                ),
                self._entry(
                    "LEY_A_PRE2027",
                    "BOE-A-2020-0001",
                    "sources/ley_a_pre2027.md",
                    COMMIT_B,
                    source_effective_date="2025-11-26",
                    snapshot_of="LEY_A",
                ),
                self._entry(
                    "LEY_B",
                    "BOE-A-2021-0002",
                    "sources/ley_b.md",
                    COMMIT_B,
                    source_effective_date="2026-03-27",
                ),
            ],
        }

    def _entry(self, entry_id: str, boe_id: str, local_path: str, commit: str, **extra) -> dict:
        path = self.root / local_path
        entry = {
            "id": entry_id,
            "boe_id": boe_id,
            "title": "Ley de prueba",
            "tax_year": 2026,
            "local_path": local_path,
            "commit": commit,
            "sha256": digest(path),
            "bytes": path.stat().st_size,
            "source_updated_at": "2026-11-25T11:55:41Z",
        }
        entry.update(extra)
        return entry

    def write_manifest(self, manifest: dict | None = None) -> None:
        payload = manifest if manifest is not None else self.manifest()
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def edit(self, name: str, old: str, new: str) -> None:
        """Cambia el texto de una fuente y vuelve a fijar su huella, como haría el `MANIFEST`."""
        path = self.root / "sources" / name
        text = path.read_text(encoding="utf-8")
        assert old in text, f"no está en {name}: {old!r}"
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        self.write_manifest()

    def state(self, name: str = "estado") -> Path:
        return self.root / name

    # -- CLI de los dos módulos (la prueba usa la salida real, no la función interna)

    def monitor_scan(self, *args: str) -> tuple[int, dict]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = lg_monitor.main(
                [
                    "--root",
                    str(self.root),
                    "--state-dir",
                    str(self.state()),
                    "scan",
                    *args,
                ]
            )
        return code, json.loads(out.getvalue())

    def grafo_impacto(self, events: list[dict]) -> tuple[int, dict, str]:
        path = self.state("cambios.json")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(events, ensure_ascii=False), encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = lg_grafo.main(
                [
                    "--root",
                    str(self.root),
                    "--no-cache",
                    "impacto",
                    "--events",
                    str(path),
                ]
            )
        payload = json.loads(out.getvalue()) if out.getvalue().strip() else {}
        return code, payload, err.getvalue()


class FixtureTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.fixture = Fixture(self.root)

    def reforma(self) -> dict:
        """Fija la foto sin reforma, aplica el 10 → 12 por ciento y devuelve el evento del monitor."""
        code, first = self.fixture.monitor_scan()
        self.assertEqual(code, 0, first)
        self.fixture.edit("ley_a.md", "10 por ciento", "12 por ciento")
        code, second = self.fixture.monitor_scan("--no-write", "--all")
        self.assertEqual(code, 0, second)
        cambios = by_code(second["events"], "cambio_articulo")
        self.assertEqual(len(cambios), 1, second["events"])
        return cambios[0]


# ------------------------------------------------------ contrato de la clase de cambio


class ContratoDeCambioTests(FixtureTestCase):
    def test_el_evento_emite_la_clave_canonica_y_la_anterior(self) -> None:
        event = self.reforma()
        self.assertEqual(event["payload"]["cambio"], "modificacion")
        self.assertEqual(event["payload"]["change"], "modificacion")

    def test_las_tres_clases_de_cambio(self) -> None:
        self.fixture.monitor_scan()
        # Modificación: el art. 24 cambia de porcentaje.
        self.fixture.edit("ley_a.md", "10 por ciento", "12 por ciento")
        # Alta: un precepto nuevo al final del fichero.
        self.fixture.edit(
            "ley_a.md",
            ART_25_CUERPO,
            ART_25_CUERPO + ART_26,
        )
        # Baja: el art. 25 desaparece con su remisión (el art. 26 se queda).
        self.fixture.edit("ley_a.md", ART_25_SECCION, "")
        code, scan = self.fixture.monitor_scan("--no-write", "--all")
        self.assertEqual(code, 0, scan)
        clases = {
            event["article"]: event["payload"]["cambio"]
            for event in by_code(scan["events"], "cambio_articulo")
        }
        self.assertEqual(clases.get("art-24"), "modificacion")
        self.assertEqual(clases.get("art-26"), "alta")
        self.assertEqual(clases.get("art-25"), "baja")
        for event in by_code(scan["events"], "cambio_articulo"):
            self.assertEqual(event["payload"]["change"], event["payload"]["cambio"])

    def test_validate_event_acepta_los_eventos_emitidos(self) -> None:
        self.reforma()
        code, scan = self.fixture.monitor_scan("--no-write", "--all")
        self.assertEqual(code, 0, scan)
        self.assertTrue(scan["events"])
        for event in scan["events"]:
            self.assertEqual(lg_monitor.validate_event(event), [], event)

    def test_validate_event_rechaza_una_contradiccion(self) -> None:
        event = self.reforma()
        event["payload"]["cambio"] = "alta"
        problems = lg_monitor.validate_event(event)
        self.assertTrue(any("se contradicen" in item for item in problems), problems)

    def test_validate_event_pide_la_clave_canonica(self) -> None:
        event = self.reforma()
        # Solo el nombre anterior: el evento se puede leer, pero no cumple el contrato de emisión.
        del event["payload"]["cambio"]
        problems = lg_monitor.validate_event(event)
        self.assertTrue(any("payload.change anterior" in item for item in problems), problems)
        # Sin ninguna de las dos, el código que declara cambio no tiene clase de cambio.
        del event["payload"]["change"]
        problems = lg_monitor.validate_event(event)
        self.assertTrue(any("payload.cambio" in item for item in problems), problems)

    def test_lectura_del_change_anterior(self) -> None:
        self.assertEqual(lg_monitor.cambio_de_payload({"change": "alta"}), "alta")
        self.assertEqual(lg_monitor.cambio_de_payload({"cambio": "baja"}), "baja")
        self.assertEqual(
            lg_monitor.cambio_de_payload({"cambio": "modificacion", "change": "modificacion"}),
            "modificacion",
        )
        self.assertIsNone(lg_monitor.cambio_de_payload({"code": "cobertura"}))
        self.assertIsNone(lg_monitor.cambio_de_payload({}))

    def test_un_valor_fuera_del_contrato_se_rechaza(self) -> None:
        with self.assertRaises(lg_monitor.MonitorError):
            lg_monitor.cambio_de_payload({"cambio": "modificado"})
        with self.assertRaises(lg_monitor.MonitorError):
            lg_monitor.cambio_de_payload({"cambio": "alta", "change": "baja"})

    def test_la_emision_no_elige_entre_dos_claves(self) -> None:
        with self.assertRaises(lg_monitor.MonitorError):
            lg_monitor._make_event(
                "cambio_fichero",
                boe_id="BOE-A-2020-0001",
                article=None,
                tax_year=2026,
                source_commit=COMMIT_A,
                evidence=["dos clases de cambio que no coinciden"],
                payload={"scope": "manifiesto", "cambio": "alta", "change": "baja"},
                review_required=True,
            )


class IdentificacionDelMonitorTests(FixtureTestCase):
    def test_el_precepto_va_con_su_clave_su_fuente_su_boe_y_su_ejercicio(self) -> None:
        event = self.reforma()
        self.assertEqual(event["article"], "art-24")
        self.assertFalse(any(char.isspace() for char in event["article"]))
        self.assertEqual(event["payload"]["source_id"], "LEY_A")
        self.assertEqual(event["boe_id"], "BOE-A-2020-0001")
        self.assertEqual(event["tax_year"], 2026)
        self.assertEqual(event["source_commit"], COMMIT_A)
        self.assertNotEqual(
            event["payload"]["article_sha256"]["baseline"],
            event["payload"]["article_sha256"]["head"],
        )

    def test_validate_event_pide_la_fuente_del_precepto(self) -> None:
        event = self.reforma()
        del event["payload"]["source_id"]
        problems = lg_monitor.validate_event(event)
        self.assertTrue(any("source_id" in item for item in problems), problems)

    def test_validate_event_rechaza_un_article_que_no_es_clave(self) -> None:
        event = self.reforma()
        event["article"] = "art. 24"
        problems = lg_monitor.validate_event(event)
        self.assertTrue(any("clave de precepto" in item for item in problems), problems)


# ------------------------------------------------------------ contrato del grafo


class GrafoContratoTests(FixtureTestCase):
    def _evento(self, **extra) -> dict:
        payload = {"code": "cambio_articulo", "source_id": "LEY_A", "cambio": "modificacion"}
        payload.update(extra.pop("payload", {}))
        event = {
            "kind": "monitor",
            "boe_id": "BOE-A-2020-0001",
            "article": "art-24",
            "tax_year": 2026,
            "source_commit": COMMIT_A,
            "evidence": ["reforma del art. 24"],
            "review_required": True,
            "payload": payload,
        }
        event.update(extra)
        return event

    def test_lee_el_change_anterior(self) -> None:
        event = self._evento(payload={"cambio": None, "change": "modificacion"})
        del event["payload"]["cambio"]
        eventos = lg_grafo.run(self.root, [event], cache=False)
        impacto = by_tipo(eventos, "impacto")
        self.assertTrue(impacto, "el payload.change anterior debía seguir impactando")
        self.assertEqual(impacto[0]["article"], "LEY_A#art-24")

    def test_rechaza_una_contradiccion(self) -> None:
        event = self._evento(payload={"cambio": "alta", "change": "baja"})
        with self.assertRaises(lg_grafo.GrafoError):
            lg_grafo.run(self.root, [event], cache=False)

    def test_identifica_el_precepto_por_la_fuente_del_evento(self) -> None:
        identificado, motivo = lg_grafo.identificar_cambio(
            lg_grafo.load_corpus(self.root, cache=False), self._evento()
        )
        self.assertIsNone(motivo)
        self.assertEqual(identificado.nodo, "LEY_A#art-24")
        self.assertEqual(identificado.identidad, "payload.source_id")
        impacto = by_tipo(lg_grafo.run(self.root, [self._evento()], cache=False), "impacto")
        self.assertTrue(impacto)
        for event in impacto:
            self.assertEqual(event["boe_id"], "BOE-A-2020-0001")
            self.assertEqual(event["tax_year"], 2026)
            self.assertEqual(event["source_commit"], COMMIT_A)

    def test_identifica_por_el_boe_id_cuando_el_evento_no_trae_la_fuente(self) -> None:
        # El BOE ID lo comparten la ley y su instantánea `pre2027`: la principal es la que manda y
        # una instantánea no desplaza a la ley de la que sale.
        event = self._evento(payload={"source_id": None})
        del event["payload"]["source_id"]
        identificado, motivo = lg_grafo.identificar_cambio(
            lg_grafo.load_corpus(self.root, cache=False), event
        )
        self.assertIsNone(motivo)
        self.assertEqual(identificado.nodo, "LEY_A#art-24")
        self.assertEqual(identificado.identidad, "boe_id")

    def test_la_fuente_que_declara_el_evento_se_respeta(self) -> None:
        # Si el evento nombra la instantánea, es la que el `MANIFEST` fija para ese cambio.
        declarada = self._evento(article="art-24", payload={"source_id": "LEY_A_PRE2027"})
        identificado, motivo = lg_grafo.identificar_cambio(
            lg_grafo.load_corpus(self.root, cache=False), declarada
        )
        self.assertIsNone(motivo)
        self.assertEqual(identificado.nodo, "LEY_A_PRE2027#art-24")

    def test_un_precepto_ambiguo_se_informa_y_no_se_impacta(self) -> None:
        # Sin fuente y sin BOE ID, la principal no basta: `art-24` está en LEY_A y en LEY_B, dos
        # leyes principales. Que la instantánea `pre2027` también lo tenga no decide nada.
        event = self._evento(payload={"source_id": None})
        del event["payload"]["source_id"]
        event["boe_id"] = None
        eventos = lg_grafo.run(self.root, [event], cache=False)
        self.assertEqual(by_tipo(eventos, "impacto"), [])
        pendientes = [item for item in by_tipo(eventos, "no_resuelto")]
        self.assertEqual(pendientes[0]["payload"]["motivo"], "precepto_ambiguo")
        self.assertEqual(pendientes[0]["boe_id"], None)

    def test_un_precepto_fuera_del_corpus_se_informa(self) -> None:
        event = self._evento(article="art-999")
        eventos = lg_grafo.run(self.root, [event], cache=False)
        self.assertEqual(by_tipo(eventos, "impacto"), [])
        pendientes = by_tipo(eventos, "no_resuelto")
        self.assertEqual(pendientes[0]["payload"]["motivo"], "precepto_no_indexado")
        self.assertIn("art-999", pendientes[0]["payload"]["detalle"])
        self.assertEqual(pendientes[0]["boe_id"], "BOE-A-2020-0001")
        self.assertEqual(pendientes[0]["tax_year"], 2026)

    def test_el_boe_contradicho_no_se_impacta(self) -> None:
        event = self._evento(boe_id="BOE-A-9999-0000")
        with self.assertRaises(lg_grafo.GrafoError):
            lg_grafo.run(self.root, [event], cache=False)

    def test_el_ejercicio_declarado_como_texto_se_lee_como_numero(self) -> None:
        event = lg_grafo._evento(
            {"tipo": "impacto"},
            source={"boe_id": "BOE-A-2020-0001", "tax_year": "2026", "commit": None},
            article="LEY_A#art-24",
            evidencia=["ejercicio declarado como texto en el MANIFEST"],
            review_required=False,
        )
        self.assertEqual(event["tax_year"], 2026)


# ------------------------------------------- la cadena real: monitor (CLI) → grafo (CLI)


ART_25_SECCION = """###### Artículo 25. Otro precepto.

El artículo 25 se remite al artículo 24 de esta Ley.
"""

ART_25_CUERPO = "El artículo 25 se remite al artículo 24 de esta Ley."

ART_26 = """

###### Artículo 26. Precepto nuevo.

Texto del artículo 26, que antes no estaba.
"""


class CadenaRealTests(FixtureTestCase):
    def test_el_monitor_detecta_el_art_24_del_diez_al_doce_por_ciento(self) -> None:
        event = self.reforma()
        self.assertEqual(event["payload"]["cambio"], "modificacion")
        self.assertEqual(event["article"], "art-24")
        self.assertEqual(event["payload"]["scope"], "manifiesto")
        # Las dos redacciones están en el disco y el evento lo dice con sus huellas.
        pre2027 = (self.root / "sources" / "ley_a_pre2027.md").read_text(encoding="utf-8")
        self.assertIn("8 por ciento", pre2027)
        self.assertIn(
            "sha256 del precepto",
            " ".join(event["evidence"]),
        )
        self.assertRegex(event["payload"]["fingerprint"], r"^[0-9a-f]{16}:.*:modificacion$")
        self.assertTrue(any("base (" in line or "MANIFEST actual" in line for line in event["evidence"]))

    def test_el_evento_del_monitor_produce_impacto_real_en_el_grafo(self) -> None:
        event = self.reforma()
        code, payload, err = self.fixture.grafo_impacto([event])
        self.assertEqual(code, 0, err)
        self.assertEqual(payload["cambios"], ["LEY_A#art-24"])
        self.assertEqual(
            payload["identificacion"],
            [{"nodo": "LEY_A#art-24", "por": "payload.source_id", "cambio": "modificacion"}],
        )
        self.assertEqual(payload["sin_identificar"], [])
        self.assertGreater(payload["resumen"]["nodos_impactados"], 0)
        nodos = {fila["nodo"] for fila in payload["impacto"]}
        self.assertIn("rule:Parentesco.Limite", nodos)
        self.assertIn("test:src/lirpf/tests/test_parentesco.catala_en.md", nodos)
        self.assertEqual(payload["impacto"][0]["articulo"], "LEY_A#art-24")
        for fila in payload["impacto"]:
            self.assertEqual(fila["articulo"], "LEY_A#art-24")
        for item in payload["eventos"]:
            self.assertEqual(item["payload"]["tipo"], "impacto")
            self.assertEqual(item["boe_id"], "BOE-A-2020-0001")
            self.assertEqual(item["tax_year"], 2026)
            self.assertEqual(item["source_commit"], COMMIT_A)

    def test_la_misma_reforma_con_el_payload_anterior_tambien_impacta(self) -> None:
        event = self.reforma()
        antiguo = json.loads(json.dumps(event))
        antiguo["payload"]["change"] = antiguo["payload"].pop("cambio")
        code, payload, err = self.fixture.grafo_impacto([antiguo])
        self.assertEqual(code, 0, err)
        self.assertEqual(payload["cambios"], ["LEY_A#art-24"])
        self.assertGreater(payload["resumen"]["nodos_impactados"], 0)

    def test_un_evento_contradicho_no_deja_impacto_parcial(self) -> None:
        event = self.reforma()
        roto = json.loads(json.dumps(event))
        roto["payload"]["change"] = "baja"
        code, payload, err = self.fixture.grafo_impacto([roto])
        self.assertEqual(code, 2)
        self.assertEqual(payload, {})
        self.assertIn("se contradicen", err)


if __name__ == "__main__":
    unittest.main()
