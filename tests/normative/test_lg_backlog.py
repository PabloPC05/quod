"""Tests de `scripts/lg_backlog.py` (inventario por artículo y apartado y backlog LG19).

Se ejecutan sin red, sin Catala y sin tocar `sources/` ni `src/`: el repo de prueba se construye
en un directorio temporal con la forma de los ficheros reales (`MANIFEST`, fuentes de legalize-es
con cabeceras `###### Artículo N.`, módulos con bloques `catala-metadata`/`catala`, la tabla de
`docs/COVERAGE.md` y un fragmento de oleada).

Lo que fijan:

1. **No se da por formalizado lo meramente citado.** Copiar el texto legal, mencionar el artículo
   en la prosa, listarlo en `## Alcance del módulo` o citarlo en un test no formaliza; solo lo
   hace una mención dentro de la docstring o del cuerpo de un `scope` implementado.
2. **El inventario es por artículo y por apartado**, con la precisión de cada evidencia
   (`apartado` frente a `articulo`) y el estado de cada apartado.
3. **Las exclusiones se justifican con evidencia** (frase del módulo o `no_computacional` de
   `COVERAGE`) y nunca tapan una formalización.
4. **Los tickets están deduplicados** por (norma, precepto), no duplican lo ya planificado y
   llevan prioridad, motivos y dependencias de remisión.
5. **El contrato de eventos y la CLI** (`run`, `inventory`, `tickets`, códigos de salida) se
   respetan, incluido `null` cuando falta el dato.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_backlog  # noqa: E402

COMMIT_LIRPF = "a" * 40
COMMIT_SNAPSHOT = "b" * 40
COMMIT_CCAA = "c" * 40

MANIFEST = {
    "source_repo": "https://example.invalid/legalize-es",
    "norms": [
        {
            "id": "LIRPF_35_2006",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/BOE-A-2006-20764.md",
            "sha256": "1" * 64,
            "commit": COMMIT_LIRPF,
        },
        {
            "id": "LIRPF_35_2006_PRE2027_A",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md",
            "sha256": "2" * 64,
            "commit": COMMIT_SNAPSHOT,
            "snapshot_of": "LIRPF_35_2006",
            "use_for": ["LIRPF art. 22"],
        },
        {
            "id": "RIRPF_439_2007",
            "boe_id": "BOE-A-2007-6820",
            "local_path": "sources/lirpf/2026/BOE-A-2007-6820.md",
            "sha256": "3" * 64,
        },
        {
            "id": "CCAA_TESTLAND",
            "boe_id": "BOE-A-9999-1",
            "tax_year": 2026,
            "local_path": "sources/ccaa/2026/testland/BOE-A-9999-1.md",
            "sha256": "4" * 64,
            "commit": COMMIT_CCAA,
        },
        {
            # Sin `boe_id`, `tax_year` ni `commit`: los campos del evento deben ir a `null`.
            "id": "LEY_7_2020_PRUEBA",
            "local_path": "sources/aux/2026/BOE-A-2020-1.md",
            "sha256": "5" * 64,
        },
    ],
}

SOURCE_LIRPF = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

##### PREÁMBULO

Texto del preámbulo que no es de ningún precepto.

###### Artículo 4. Ámbito de aplicación.

La presente Ley se aplica a los contribuyentes residentes.

###### Artículo 22. Rendimientos íntegros del capital inmobiliario.

1\\. Tendrán la consideración de rendimientos íntegros los que deriven del arrendamiento.

2\\. Se computará como rendimiento íntegro el importe satisfecho por el adquirente.

###### Artículo 23. Gastos deducibles y reducciones.

1\\. Para la determinación del rendimiento neto se deducirán los gastos necesarios.

2\\. El rendimiento neto positivo se reducirá en un 30 por ciento.

3\\. La reducción del 30 por ciento tendrá un límite de 300.000 euros.

###### Artículo 24. Rendimiento en caso de parentesco.

El rendimiento neto no podrá ser inferior al 10 por ciento del valor catastral.

###### Artículo 25. Remisión sobre el arrendatario.

En los supuestos del artículo 24 se aplicará lo dispuesto en el artículo 23.

###### Artículo 26. Procedimiento.

La solicitud se presentará en el plazo de un mes; la notificación seguirá el procedimiento
reglamentariamente establecido.

###### Artículo 27. Otra remisión.

Se aplicará lo dispuesto en el artículo 24 y en el artículo 23.

###### Artículo 28. Otra regla.

Texto del artículo 28.

###### Disposición adicional primera. Algo.

Texto de la disposición adicional primera.

###### Disposición transitoria única. Régimen transitorio.

Los contribuyentes podrán aplicar el régimen transitorio.

###### Disposición final única. Entrada en vigor.

La presente Ley entrará en vigor el día siguiente al de su publicación.
"""

SOURCE_LIRPF_SNAPSHOT = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

###### Artículo 22. Rendimientos íntegros del capital inmobiliario.

1\\. Redacción vigente en 2026 del primer apartado.

2\\. Redacción vigente en 2026 del segundo apartado.
"""

SOURCE_RIRPF = """# Real Decreto 439/2007, de 30 de marzo, del Reglamento del IRPF

###### Artículo 15. Rentas notoriamente irregulares.

Se entiende por rentas notoriamente irregulares las siguientes.

###### Artículo 16. Suprimido.

Texto sin efecto desde el 1 de enero de 2015.
"""

SOURCE_AUX = """# Ley 7/2020, de 1 de enero, de prueba

###### Artículo 3. Regla de prueba.

Se aplicará un tipo del 5 por ciento.
"""

SOURCE_CCAA = """# Ley 1/2020, de 1 de enero, de la comunidad de prueba

###### Artículo 4. Escala autonómica.

1\\. La escala será la siguiente.

2\\. Se aplicará un tipo del 10 por ciento.
"""

MODULE_DEMO = """> Module Demo
> Using Fiscal_types

# Módulo de prueba

El art. 22 LIRPF se copia aquí para contexto; el art. 25 se cita sin modelarlo.

## 1. Texto legal

### Artículo 22. Rendimientos íntegros del capital inmobiliario.

1\\. Tendrán la consideración de rendimientos íntegros.

## Alcance del módulo

- `DemoScope` — art. 23.1 LIRPF: gastos deducibles.
- `DemoScope` — art. 28 LIRPF: declarado en el alcance.

```catala-metadata
declaration scope DemoScope:
  input gross content money
  output net content money
  # Art. 23.1 LIRPF: gastos deducibles del rendimiento neto.
```

```catala
scope DemoScope:
  # Art. 22.2 LIRPF: el importe satisfecho por el adquirente.
  definition net equals gross

  # Art. 23.1 LIRPF: gastos deducibles.
  output net content money
```

La reducción del art. 23.3 LIRPF queda copiada pero no modelada.

La definición de rentas irregulares del art. 15 RIRPF queda copiada pero no modelada.
"""

MODULE_SECOND = """> Module Second

# Módulo segundo

El art. 24 LIRPF se cita en la prosa sin modelarlo.

El art. 26 LIRPF regula el procedimiento.

El art. 27 LIRPF remite al art. 24 y al art. 23.

El art. 3 de la Ley 7/2020 fija un tipo del 5 por ciento.
"""

MODULE_THIRD = """> Module Third

# Módulo tercero

La regla del art. 24 LIRPF se aplica al parentesco.
"""

MODULE_CORE = """> Module Core_util

# Utilidades

El art. 99 se cita sin decir de qué norma es.

Lo dispuesto en el art. 2 de la Ley 29/1994 no está fijado en `sources/`.
"""

MODULE_CCAA_TEST = """> Module Test_testland_scale

# Test de la escala autonómica

```catala
scope TestScale:
  # Art. 4 de la comunidad: escala autonómica.
  definition scale equals 0
```
"""

COVERAGE = """# Matriz de cobertura normativa

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Art. 25 | Remisión | `src/lirpf/2026/demo.catala_en.md` | `no_computacional` | 0 | Fuera del alcance |
| RIRPF | Art. 16 | Suprimido | — | `no_computacional` | 0 | Suprimido en 2015 |

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W1-00 | `Demo` | `src/lirpf/2026/demo.catala_en.md` | `pendiente` |
"""

BACKLOG = {
    "wave": "1",
    "identifier": "lirpf_demo",
    "source_norm": "LIRPF_35_2006",
    "norm_ids": ["LIRPF_35_2006"],
    "tickets": [
        {"id": "W1-99", "articles": ["LIRPF 4"], "module_name": None, "target_file": None}
    ],
}


def build_repo(base: Path) -> Path:
    """Escribe el repo mínimo de prueba y devuelve su raíz."""
    files = {
        "sources/MANIFEST.json": json.dumps(MANIFEST, ensure_ascii=False, indent=2),
        "sources/lirpf/2026/BOE-A-2006-20764.md": SOURCE_LIRPF,
        "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md": SOURCE_LIRPF_SNAPSHOT,
        "sources/lirpf/2026/BOE-A-2007-6820.md": SOURCE_RIRPF,
        "sources/ccaa/2026/testland/BOE-A-9999-1.md": SOURCE_CCAA,
        "sources/aux/2026/BOE-A-2020-1.md": SOURCE_AUX,
        "src/lirpf/2026/demo.catala_en.md": MODULE_DEMO,
        "src/lirpf/2026/second.catala_en.md": MODULE_SECOND,
        "src/lirpf/2026/third.catala_en.md": MODULE_THIRD,
        "src/core/util.catala_en.md": MODULE_CORE,
        "src/ccaa/tests/test_testland_scale.catala_en.md": MODULE_CCAA_TEST,
        "docs/COVERAGE.md": COVERAGE,
        "docs/wave1_backlog/lirpf_demo.json": json.dumps(BACKLOG, ensure_ascii=False, indent=2),
    }
    for relative, content in files.items():
        path = base / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return base


class LgBacklogTestCase(unittest.TestCase):
    """Base con un repo temporal nuevo por test."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = build_repo(Path(self._tmp.name))
        self.inventory = lg_backlog.inventory(self.root)
        self.entries = {
            (entry["norm_id"], entry["id"]): entry for entry in self.inventory["preceptos"]
        }
        self.tickets = {ticket["id"]: ticket for ticket in self.inventory["tickets"]}

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def entry(self, norm: str, identifier: str) -> dict:
        key = (norm, identifier)
        self.assertIn(key, self.entries, f"falta el precepto {key}")
        return self.entries[key]

    def ticket(self, identifier: str) -> dict:
        self.assertIn(identifier, self.tickets, f"falta el ticket {identifier}")
        return self.tickets[identifier]

    def event(self, article: str) -> dict:
        for event in self.inventory["events"]:
            if event["article"] == article:
                return event
        self.fail(f"falta el evento de {article}")

    def event_articles(self) -> set[str]:
        return {event["article"] for event in self.inventory["events"]}


class ContractTests(LgBacklogTestCase):
    def test_evento_cumple_el_contrato_comun(self) -> None:
        events = lg_backlog.run(self.root)
        self.assertTrue(events)
        expected = {
            "kind",
            "boe_id",
            "article",
            "tax_year",
            "source_commit",
            "evidence",
            "review_required",
            "payload",
        }
        for event in events:
            self.assertEqual(set(event), expected)
            self.assertEqual(event["kind"], "backlog")
            self.assertIsInstance(event["evidence"], list)
            self.assertTrue(all(isinstance(item, str) for item in event["evidence"]))
            self.assertIsInstance(event["review_required"], bool)
            self.assertEqual(event["payload"]["schema"], "quod.lg.backlog.ticket/1")
            ticket = event["payload"]["ticket"]
            self.assertEqual(ticket["precepto"]["id"], event["article"])
            self.assertTrue(ticket["id"].startswith("LG19-"))

    def test_run_es_lista_de_eventos_y_no_escribe(self) -> None:
        before = sorted(path.relative_to(self.root).as_posix() for path in self.root.rglob("*"))
        events = lg_backlog.run(self.root, [])
        after = sorted(path.relative_to(self.root).as_posix() for path in self.root.rglob("*"))
        self.assertEqual(before, after)
        self.assertIsInstance(events, list)
        self.assertTrue(all(isinstance(event, dict) for event in events))

    def test_inventario_expone_contadores_y_limites(self) -> None:
        self.assertIn("counts", self.inventory)
        self.assertIn("limits", self.inventory)
        counts = self.inventory["counts"]
        self.assertEqual(counts["tickets"], len(self.inventory["tickets"]))
        self.assertGreaterEqual(counts["preceptos"], 10)
        self.assertTrue(any("grafo es de citas" in limit for limit in self.inventory["limits"]))

    def test_tax_year_y_commit_null_cuando_falta_el_dato(self) -> None:
        # La entrada auxiliar no declara `boe_id`, `tax_year` ni `commit`.
        event = self.event("art-3")
        self.assertIsNone(event["boe_id"])
        self.assertIsNone(event["tax_year"])
        self.assertIsNone(event["source_commit"])
        entry = self.entry("RIRPF_439_2007", "art-15")
        self.assertIsNone(entry["tax_year"])

    def test_determinista(self) -> None:
        first = lg_backlog.run(self.root, [])
        second = lg_backlog.run(self.root, [])
        self.assertEqual(first, second)
        self.assertEqual(
            [ticket["id"] for ticket in lg_backlog.tickets(self.root)],
            [ticket["id"] for ticket in lg_backlog.tickets(self.root)],
        )

    def test_repo_sin_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as empty:
            self.assertEqual(lg_backlog.run(Path(empty), []), [])
            inventory = lg_backlog.inventory(Path(empty))
            self.assertEqual(inventory["counts"]["tickets"], 0)
            self.assertEqual(inventory["preceptos"], [])


class FormalizacionTests(LgBacklogTestCase):
    def test_mera_cita_no_formaliza(self) -> None:
        entry = self.entry("LIRPF_35_2006", "art-24")
        self.assertEqual(entry["status"], "cita_sin_formalizar")
        self.assertEqual(entry["apartados"][0]["status"], "cita_sin_formalizar")
        self.assertIn("LG19-LIRPF-art-24", self.tickets)

    def test_texto_legal_copiado_no_formaliza(self) -> None:
        # `demo` copia el texto legal del art. 22 y solo modela el apartado 2 en el cuerpo.
        entry = self.entry("LIRPF_35_2006", "art-22")
        self.assertEqual(entry["status"], "formalizado_parcial")
        self.assertEqual(entry["apartados_faltantes"], ["1"])
        self.assertEqual(
            [apartado["status"] for apartado in entry["apartados"]],
            ["cita_sin_formalizar", "formalizado"],
        )
        self.assertEqual(entry["apartados"][1]["evidence_precision"], "apartado")
        self.assertTrue(
            any("src/lirpf/2026/demo.catala_en.md" in item for item in entry["evidence"])
        )

    def test_alcance_declara_sin_formalizar(self) -> None:
        entry = self.entry("LIRPF_35_2006", "art-28")
        self.assertEqual(entry["status"], "declarado_sin_formalizar")
        ticket = self.ticket("LG19-LIRPF-art-28")
        self.assertTrue(
            any("declara el precepto" in reason for reason in ticket["priority_reasons"])
        )
        self.assertEqual(ticket["apartados_faltantes"], ["unico"])

    def test_test_solo_cita(self) -> None:
        entry = self.entry("CCAA_TESTLAND", "art-4")
        self.assertNotEqual(entry["status"], "formalizado")
        cited = [item for apartado in entry["apartados"] for item in apartado["cited_in"]]
        self.assertTrue(any("src/ccaa/tests/test_testland_scale" in item for item in cited))

    def test_apartados_del_inventario(self) -> None:
        entry = self.entry("LIRPF_35_2006", "art-23")
        self.assertEqual([apartado["id"] for apartado in entry["apartados"]], ["1", "2", "3"])
        self.assertEqual(entry["apartados_faltantes"], ["2"])


class ExclusionTests(LgBacklogTestCase):
    def test_frase_de_exclusion_justifica(self) -> None:
        entry = self.entry("RIRPF_439_2007", "art-15")
        self.assertEqual(entry["status"], "exclusion_justificada")
        self.assertEqual(entry["exclusion"]["reason"], "frase_de_exclusion")
        self.assertTrue(any("no modelada" in phrase for phrase in entry["exclusion"]["phrases"]))
        self.assertTrue(
            any("src/lirpf/2026/demo.catala_en.md" in item for item in entry["exclusion"]["evidence"])
        )
        self.assertNotIn("LG19-RIRPF-art-15", self.tickets)

    def test_coverage_no_computacional_justifica(self) -> None:
        entry = self.entry("LIRPF_35_2006", "art-25")
        self.assertEqual(entry["status"], "exclusion_justificada")
        self.assertEqual(entry["exclusion"]["reason"], "no_computacional")
        self.assertTrue(any("docs/COVERAGE.md" in item for item in entry["exclusion"]["evidence"]))
        self.assertNotIn("LG19-LIRPF-art-25", self.tickets)

        suprimido = self.entry("RIRPF_439_2007", "art-16")
        self.assertEqual(suprimido["status"], "exclusion_justificada")

    def test_exclusion_no_tapa_una_formalizacion(self) -> None:
        # 23.1 está formalizado en el cuerpo; la exclusión del 23.3 no lo alcanza y el 23.2,
        # que nadie cita, sigue faltando.
        entry = self.entry("LIRPF_35_2006", "art-23")
        self.assertEqual(entry["status"], "formalizado_parcial")
        self.assertEqual(entry["apartados_faltantes"], ["2"])
        self.assertEqual(entry["apartados"][0]["status"], "formalizado")
        self.assertEqual(entry["apartados"][2]["status"], "exclusion_justificada")
        self.assertIn("LG19-LIRPF-art-23", self.tickets)

    def test_ambiguedad_pide_revision_en_el_ticket(self) -> None:
        ticket = self.ticket("LG19-LIRPF-art-26")
        self.assertTrue(ticket["review_required"])
        self.assertIn("ambiguedad", ticket["gaps"])
        self.assertIn("procedimiento", ticket["gaps"])
        # La ambigüedad no crea un precepto nuevo: el ticket es del art. 26.
        self.assertEqual(ticket["precepto"]["id"], "art-26")


class TicketTests(LgBacklogTestCase):
    def test_dedupe_entre_modulos(self) -> None:
        matches = [ticket for ticket in self.inventory["tickets"] if ticket["precepto"]["id"] == "art-24"]
        self.assertEqual(len(matches), 1)
        evidence = " ".join(matches[0]["evidence"])
        self.assertIn("src/lirpf/2026/second.catala_en.md", evidence)
        self.assertIn("src/lirpf/2026/third.catala_en.md", evidence)

    def test_planificado_no_duplica(self) -> None:
        entry = self.entry("LIRPF_35_2006", "art-4")
        self.assertEqual(entry["status"], "planificado")
        self.assertNotIn("LG19-LIRPF-art-4", self.tickets)

    def test_solo_estados_sin_formalizar_generan_ticket(self) -> None:
        permitidos = {"cita_sin_formalizar", "declarado_sin_formalizar", "formalizado_parcial"}
        for ticket in self.inventory["tickets"]:
            self.assertIn(ticket["status"], permitidos)
            self.assertNotEqual(ticket["status"], "formalizado")
            self.assertNotEqual(ticket["status"], "exclusion_justificada")

    def test_prioridad_y_motivos(self) -> None:
        ticket = self.ticket("LG19-LIRPF-art-24")
        self.assertIn(ticket["priority"], {"alta", "media", "baja"})
        self.assertIsInstance(ticket["priority_score"], int)
        self.assertTrue(ticket["priority_reasons"])
        self.assertEqual(ticket["priority"], "media")
        self.assertTrue(
            any("magnitudes computables" in reason for reason in ticket["priority_reasons"])
        )

    def test_dependencias_de_remision(self) -> None:
        ticket = self.ticket("LG19-LIRPF-art-27")
        self.assertIn("LG19-LIRPF-art-23", ticket["depends_on"])
        self.assertIn("LG19-LIRPF-art-24", ticket["depends_on"])
        targets = {item["target"] for item in ticket["remisiones"]}
        self.assertIn("LIRPF_35_2006#art-24", targets)

    def test_dependencia_sin_ticket_se_documenta(self) -> None:
        ticket = self.ticket("LG19-LIRPF-art-27")
        # El art. 25 está excluido por COVERAGE: si el texto lo citara, quedaría `sin_ticket`.
        for item in ticket["remisiones"]:
            if item["ticket"] is None:
                self.assertIn(item["reason"], {"sin_ticket", None})

    def test_source_entry_y_commit_de_la_instantanea(self) -> None:
        entry = self.entry("LIRPF_35_2006", "art-22")
        self.assertEqual(entry["source_entry"], "LIRPF_35_2006_PRE2027_A")
        event = self.event("art-22")
        self.assertEqual(event["source_commit"], COMMIT_SNAPSHOT)
        self.assertEqual(event["tax_year"], 2026)

    def test_include_uncited(self) -> None:
        self.assertNotIn("LG19-LIRPF-da-1", self.tickets)
        inventory = lg_backlog.inventory(self.root, include_uncited=True)
        ids = {ticket["id"] for ticket in inventory["tickets"]}
        self.assertIn("LG19-LIRPF-da-1", ids)
        incluido = next(ticket for ticket in inventory["tickets"] if ticket["id"] == "LG19-LIRPF-da-1")
        self.assertEqual(incluido["status"], "sin_citar")
        self.assertEqual(incluido["priority"], "baja")


class AtribucionTests(LgBacklogTestCase):
    def test_no_atribuye_sin_alias(self) -> None:
        counts = self.inventory["counts"]
        self.assertGreaterEqual(counts["unmatched_mentions"], 2)
        for entry in self.inventory["preceptos"]:
            for item in entry["evidence"]:
                self.assertNotIn("src/core/util.catala_en.md", item)

    def test_ley_no_fijada_no_se_atribuye_a_la_norma_del_modulo(self) -> None:
        # «art. 2 de la Ley 29/1994» no puede acabar como art-2 de la LIRPF.
        entry = self.entries.get(("LIRPF_35_2006", "art-2"))
        if entry is not None:
            for item in entry["evidence"]:
                self.assertNotIn("src/core/util.catala_en.md", item)

    def test_atribuye_el_ambito_de_la_comunidad_a_su_test(self) -> None:
        entry = self.entry("CCAA_TESTLAND", "art-4")
        cited = " ".join(
            item for apartado in entry["apartados"] for item in apartado["cited_in"]
        )
        self.assertIn("src/ccaa/tests/test_testland_scale.catala_en.md", cited)


class EventosDeEntradaTests(LgBacklogTestCase):
    def test_evento_ajeno_suma_evidencia_y_revision(self) -> None:
        incoming = [
            {
                "kind": "inventory",
                "boe_id": "BOE-A-2006-20764",
                "article": "art-24",
                "tax_year": 2026,
                "source_commit": COMMIT_LIRPF,
                "evidence": ["src/otro_modulo.catala_en.md:7"],
                "review_required": True,
                "payload": {},
            },
            {
                "kind": "inventory",
                "boe_id": "BOE-A-2006-20764",
                "article": "art-999",
                "tax_year": 2026,
                "source_commit": COMMIT_LIRPF,
                "evidence": [],
                "review_required": False,
                "payload": {},
            },
        ]
        inventory = lg_backlog.inventory(self.root, events=incoming)
        tickets = {ticket["id"]: ticket for ticket in inventory["tickets"]}
        self.assertIn("src/otro_modulo.catala_en.md:7", tickets["LG19-LIRPF-art-24"]["evidence"])
        self.assertTrue(tickets["LG19-LIRPF-art-24"]["review_required"])
        self.assertEqual(inventory["incoming_events"]["received"], 2)
        self.assertEqual(inventory["incoming_events"]["matched"], 1)
        self.assertEqual(inventory["incoming_events"]["ignored"], 1)
        self.assertEqual(inventory["incoming_events"]["by_kind"], {"inventory": 2})

    def test_evento_mal_formado_no_rompe(self) -> None:
        inventory = lg_backlog.inventory(self.root, events=[{"kind": None}, "no-es-un-dict"])
        self.assertEqual(inventory["incoming_events"]["received"], 1)


class CliTests(LgBacklogTestCase):
    def _cli(self, argv: list[str]) -> tuple[int, str, str]:
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = lg_backlog.main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_run_emite_json(self) -> None:
        code, out, err = self._cli(["run", "--root", str(self.root)])
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        events = json.loads(out)
        self.assertIsInstance(events, list)
        self.assertTrue(events)
        self.assertEqual(events[0]["kind"], "backlog")

    def test_inventory_y_tickets(self) -> None:
        code, out, _ = self._cli(["inventory", "--root", str(self.root), "--pretty"])
        self.assertEqual(code, 0)
        inventory = json.loads(out)
        self.assertIn("preceptos", inventory)
        self.assertIn("events", inventory)

        code, out, _ = self._cli(["tickets", "--root", str(self.root)])
        self.assertEqual(code, 0)
        tickets = json.loads(out)
        self.assertIsInstance(tickets, list)
        self.assertTrue(all(ticket["id"].startswith("LG19-") for ticket in tickets))

    def test_fail_on_review_y_fail_on_gaps(self) -> None:
        code, _, _ = self._cli(["run", "--root", str(self.root), "--fail-on-review"])
        self.assertEqual(code, 1)
        code, _, _ = self._cli(["run", "--root", str(self.root), "--fail-on-gaps"])
        self.assertEqual(code, 1)
        # Sin el flag, la misma ejecución sale 0.
        code, _, _ = self._cli(["run", "--root", str(self.root)])
        self.assertEqual(code, 0)

    def test_raiz_inexistente_sale_2(self) -> None:
        code, out, err = self._cli(["run", "--root", str(self.root / "no-existe")])
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("raíz inexistente", err)

    def test_eventos_ilegibles_salen_2(self) -> None:
        bad = self.root / "eventos_rotos.json"
        bad.write_text("{no es json", encoding="utf-8")
        code, _, err = self._cli(["run", "--root", str(self.root), "--events", str(bad)])
        self.assertEqual(code, 2)
        self.assertIn("ilegibles", err)

        code, _, err = self._cli(["inventory", "--root", str(self.root), "--events", str(bad)])
        self.assertEqual(code, 2)

    def test_events_por_fichero(self) -> None:
        path = self.root / "eventos.json"
        path.write_text(
            json.dumps(
                {
                    "events": [
                        {
                            "kind": "inventory",
                            "boe_id": "BOE-A-2006-20764",
                            "article": "art-24",
                            "tax_year": 2026,
                            "source_commit": COMMIT_LIRPF,
                            "evidence": ["src/otro.catala_en.md:3"],
                            "review_required": True,
                            "payload": {},
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        code, out, _ = self._cli(
            ["inventory", "--root", str(self.root), "--events", str(path)]
        )
        self.assertEqual(code, 0)
        inventory = json.loads(out)
        self.assertEqual(inventory["incoming_events"]["matched"], 1)

    def test_include_uncited_por_cli(self) -> None:
        code, out, _ = self._cli(
            ["tickets", "--root", str(self.root), "--include-uncited"]
        )
        self.assertEqual(code, 0)
        ids = {ticket["id"] for ticket in json.loads(out)}
        self.assertIn("LG19-LIRPF-da-1", ids)

    def test_eventos_por_stdin(self) -> None:
        payload = json.dumps(
            [
                {
                    "kind": "inventory",
                    "boe_id": "BOE-A-2006-20764",
                    "article": "art-24",
                    "tax_year": 2026,
                    "source_commit": COMMIT_LIRPF,
                    "evidence": ["src/stdin.catala_en.md:1"],
                    "review_required": False,
                    "payload": {},
                }
            ]
        )
        old_stdin = sys.stdin
        sys.stdin = io.StringIO(payload)
        try:
            code, out, _ = self._cli(["inventory", "--root", str(self.root), "--events", "-"])
        finally:
            sys.stdin = old_stdin
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["incoming_events"]["matched"], 1)


class ReferenciasTests(unittest.TestCase):
    def test_rango_de_apartados(self) -> None:
        refs = lg_backlog.extract_refs("arts. 68.1 a 68.9").refs
        self.assertEqual(len(refs), 1)
        self.assertEqual(refs[0].id, "art-68")
        self.assertEqual(
            refs[0].apartados, tuple(str(value) for value in range(1, 10))
        )

    def test_lista_de_articulos(self) -> None:
        refs = lg_backlog.extract_refs("arts. 4, 5, 7 y 20 a 25").refs
        numbers = [ref.number for ref in refs]
        self.assertEqual(numbers, ["4", "5", "7"] + [str(value) for value in range(20, 26)])

    def test_disposicion_con_ordinal(self) -> None:
        refs = lg_backlog.extract_refs(
            "disposición adicional sexagésima primera y disposición transitoria única"
        ).refs
        self.assertEqual([ref.id for ref in refs], ["da-61", "dt-unica"])

    def test_ordinales(self) -> None:
        self.assertEqual(lg_backlog.parse_ordinal("sexagésima primera"), 61)
        self.assertEqual(lg_backlog.parse_ordinal("centésima décima cuarta"), 114)
        self.assertEqual(lg_backlog.parse_ordinal("única"), "unica")
        self.assertIsNone(lg_backlog.parse_ordinal("vigésima inventada"))

    def test_indice_de_preceptos(self) -> None:
        text = (
            "# Ley de prueba\n\n"
            "###### Artículo 68. Plazos.\n\n1\\. Uno.\n\n2\\. Dos.\n\n"
            "###### Disposición adicional sexagésima primera. Algo.\n\nTexto.\n\n"
            "###### Disposición final única. Entrada en vigor.\n\nTexto.\n"
        )
        preceptos = {precepto.id: precepto for precepto in lg_backlog.index_preceptos(text)}
        self.assertIn("art-68", preceptos)
        self.assertEqual(preceptos["art-68"].apartados, ("1", "2"))
        self.assertIn("da-61", preceptos)
        self.assertIn("df-unica", preceptos)

    def test_especificaciones_de_backlog(self) -> None:
        self.assertEqual([ref.id for ref in lg_backlog.parse_ref_spec("101.11")], ["art-101"])
        self.assertEqual(lg_backlog.parse_ref_spec("101.11")[0].apartados, ("11",))
        self.assertEqual([ref.id for ref in lg_backlog.parse_ref_spec("DA 61")], ["da-61"])
        self.assertEqual(lg_backlog.parse_ref_spec("611-1")[0].apartados, ("1",))

    def test_plural_y_singular(self) -> None:
        self.assertEqual(lg_backlog.extract_refs("art. 61.3.ª").refs[0].apartados, ("3",))
        self.assertEqual(lg_backlog.extract_refs("artículo 24").refs[0].id, "art-24")
        self.assertEqual(lg_backlog.extract_refs("arts. 51, 53 y 54").refs[-1].id, "art-54")


class ClasificacionTests(unittest.TestCase):
    def _precepto(self, text: str, kind: str = "art") -> lg_backlog.Precepto:
        return lg_backlog.Precepto(
            norm_id="LIRPF_35_2006",
            kind=kind,
            number="99",
            title="Prueba",
            text=text,
            apartados=("1",),
            line_start=1,
            line_end=2,
        )

    def test_ejes_del_texto(self) -> None:
        precepto = self._precepto(
            "1\\. Se aplicará el artículo 24, salvo que proceda otra cosa; "
            "la solicitud se presentará en el plazo de un mes y podrá resolverse "
            "reglamentariamente. Se entiende por renta el importe satisfecho."
        )
        classification = lg_backlog.classify_precepto(precepto)
        self.assertTrue(classification[lg_backlog.GAP_EXCEPTION])
        self.assertTrue(classification[lg_backlog.GAP_CROSS_REFERENCE])
        self.assertTrue(classification[lg_backlog.GAP_PROCEDURE])
        self.assertTrue(classification[lg_backlog.GAP_DEFINITION])
        self.assertTrue(classification[lg_backlog.GAP_AMBIGUITY])

    def test_transitoria_por_tipo(self) -> None:
        classification = lg_backlog.classify_precepto(self._precepto("Texto.", kind="dt"))
        self.assertTrue(classification[lg_backlog.GAP_TRANSITIONAL])

    def test_gaps_ordenados(self) -> None:
        precepto = self._precepto("Se aplicará salvo el artículo 24.")
        gaps = lg_backlog._gaps_of(lg_backlog.classify_precepto(precepto))
        self.assertEqual(gaps, [lg_backlog.GAP_EXCEPTION, lg_backlog.GAP_CROSS_REFERENCE])


if __name__ == "__main__":
    unittest.main()
