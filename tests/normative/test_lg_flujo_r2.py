#!/usr/bin/env python3
"""Segunda ronda del flujo LG19: la simulación sale de dos instantáneas, no de un payload a mano.

Qué fija este fichero
---------------------
`tests/normative/test_lg_integracion.py` fija el contrato del integrador. Este fichero fija lo que
la segunda ronda le exige al flujo, que es distinto de que las seis etapas corran:

1. **La reforma sale de comparar dos textos.** Las semillas no declaran `payload.cambio`: lo calcula
   el diff de dos instantáneas del mismo corpus (`normative_impact.diff_snapshots`, el mismo módulo
   que usa `lg_monitor.py`). Sin pares de instantáneas no hay reforma que simular, y el flujo lo
   dice (`sin_reforma`, salida 3) en vez de inventarse una.
2. **La clase de cambio es `payload.cambio`; `payload.change` es el alias legado.** Se leen las dos,
   se normaliza la canónica y una discrepancia entre ambas se informa, no se silencia.
3. **La traza va de la reforma a la tarea.** Cada reforma tiene que llegar a un impacto del grafo,
   a un ticket del backlog y a una tarea de la cola que esté de verdad en disco. Una reforma sin
   tarea deja el flujo en `sin_trazabilidad` (salida 3: pendiente, y fallo en contexto estricto),
   no en verde.
4. **La actividad ajena no es un éxito.** El aviso de cobertura del monitor, el inventario del
   backlog para preceptos que no se han reformado, la revisión del auditor y el resto del grafo de
   citas se cuentan aparte (`actividad_ajena`) y no suman en reforma, impacto ni ticket. El control
   negativo —dos instantáneas idénticas— termina en `sin_reforma` con cero tickets.

Todo es offline: repos de juguete en un directorio temporal y, para el último caso, la lectura del
corpus ya fijado en `sources/`. No hay red, ni Catala, ni colas vivas: la cola es un directorio
temporal.
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_integracion as lg  # noqa: E402

COMMIT = "a" * 40
PRE_COMMIT = "b" * 40
SUELTO_COMMIT = "c" * 40
SHA256 = "d" * 64
PRE_SHA256 = "e" * 64
SUELTA_SHA256 = "f" * 64
BOE_ID = "BOE-A-2006-20764"

SOURCE_REL = "sources/prueba/2026/norma.md"
BASE_REL = "sources/prueba/2026/pre2027/norma.pre2027.md"
ADR_REL = "docs/ADR/011-ejemplo.md"
FUENTE = "PRUEBA"

#: Módulo de mentira con el contrato de la línea. Encadena de una etapa a la siguiente por el
#: `payload.de` que él mismo publica, propaga la clase de cambio y deja en la cola lo que dice
#: haber encolado: sin eso, la traza sería una promesa y no una comprobación.
STUB = '''\
"""Módulo de prueba `lg_@KIND@.py`: contrato mínimo, offline y determinista."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

KIND = "@KIND@"
SOURCE = "@SOURCE@"
FUENTE = "@FUENTE@"


def cambio_de(event: dict) -> str | None:
    payload = event.get("payload") or {}
    for key in ("cambio", "change"):
        value = payload.get(key)
        if value in ("alta", "modificacion", "baja"):
            return value
    return None


def precepto_de(event: dict) -> str:
    return (event.get("article") or "").split("#")[-1]


def derive(event: dict) -> dict:
    cambio = cambio_de(event)
    precepto = precepto_de(event)
    payload: dict = {"de": KIND}
    if cambio:
        payload["cambio"] = cambio
    if KIND == "grafo":
        # El grafo publica el grafo de citas entero y, aparte, el impacto del cambio que se le pasa.
        payload["tipo"] = "impacto"
        payload["nodo"] = "module:" + precepto
    if KIND == "backlog":
        payload["ticket"] = {"id": "T-" + precepto, "norm": {"id": FUENTE}}
    if KIND == "cola":
        payload["accion"] = "tarea"
        payload["fuente"] = {"source_id": FUENTE, "boe_id": event.get("boe_id")}
        payload["tarea"] = {"id": "T-" + precepto + ":coder", "ticket": "T-" + precepto}
    return {
        "kind": KIND,
        "boe_id": event.get("boe_id"),
        "article": event.get("article"),
        "tax_year": event.get("tax_year"),
        "source_commit": event.get("source_commit"),
        "evidence": list(event.get("evidence") or []),
        "review_required": False,
        "payload": payload,
    }


def feeds(event: dict) -> bool:
    """Cada etapa consume la salida de la anterior; la primera, las semillas."""
    payload = event.get("payload") or {}
    if event.get("kind") != SOURCE:
        return False
    if "de" in payload:
        return payload["de"] == SOURCE
    # Los eventos sin `de` son las semillas: solo la primera etapa las consume.
    return KIND == "monitor" and SOURCE == "monitor"


def run(root: Path, events: list[dict]) -> list[dict]:
    income = [event for event in events if feeds(event)]
    produced = [derive(event) for event in income]
    if KIND == "cola" and os.environ.get("@QUEUE_ESCRIBE@", "1") == "1":
        queue = Path(os.environ.get("QUOD_LG19_QUEUE_DIR", "queue"))
        queue.mkdir(parents=True, exist_ok=True)
        for index, event in enumerate(produced):
            (queue / ("ticket-%03d.json" % index)).write_text(
                json.dumps(event, ensure_ascii=False), encoding="utf-8"
            )
    return produced


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--events", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.events is None or str(args.events) == "-":
        events = json.loads(sys.stdin.read() or "[]")
    else:
        events = json.loads(args.events.read_text(encoding="utf-8"))
    print(json.dumps(run(args.root, events), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

#: Cadena del flujo: cada etapa consumes a la anterior.
CHAIN = {
    "monitor": "monitor",
    "temporal": "monitor",
    "grafo": "temporal",
    "auditoria": "grafo",
    "backlog": "auditoria",
    "cola": "backlog",
}

FRONTMATTER = """\
---
title: "Norma de prueba"
publication_date: "2006-11-29"
entry_into_force: "2007-01-01"
last_updated: "{updated}"
---
"""


def snapshot(updated: str, articles: dict[str, str]) -> str:
    """Un documento del corpus con sus preceptos, en la forma que lee `normative_impact`."""

    lines = [FRONTMATTER.format(updated=updated)]
    for label, text in articles.items():
        lines.append(f"###### Artículo {label}.\n\n{text}\n")
    return "\n".join(lines)


BASE_ARTICLES = {
    "24": "Texto anterior del precepto veinticuatro.",
    "25": "Texto que sale de la norma.",
}
HEAD_ARTICLES = {
    "24": "Texto nuevo del precepto veinticuatro, ya reformado.",
    "26": "Texto que entra con la reforma.",
}


class TinyRepo:
    """Repo de juguete con dos instantáneas, su `MANIFEST` y los módulos que se le pidan."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "scripts").mkdir(parents=True, exist_ok=True)
        (root / "sources" / "prueba" / "2026" / "pre2027").mkdir(parents=True, exist_ok=True)
        (root / "docs" / "ADR").mkdir(parents=True, exist_ok=True)
        (root / ADR_REL).write_text("# ADR 011\n", encoding="utf-8")
        self.write_snapshots(snapshot("2012-01-01", BASE_ARTICLES), snapshot("2026-01-01", HEAD_ARTICLES))

    def write_snapshots(self, base: str | None, head: str | None) -> None:
        """Las dos instantáneas del mismo corpus. `None` en la base = sin par que comparar."""

        if head is not None:
            (self.root / SOURCE_REL).write_text(head, encoding="utf-8")
        norms = [
            {
                "id": FUENTE,
                "boe_id": BOE_ID,
                "local_path": SOURCE_REL,
                "sha256": SHA256,
                "commit": COMMIT,
                "tax_year": 2026,
            }
        ]
        if base is not None:
            (self.root / BASE_REL).write_text(base, encoding="utf-8")
            norms.append(
                {
                    "id": f"{FUENTE}_PRE",
                    "boe_id": BOE_ID,
                    "local_path": BASE_REL,
                    "sha256": PRE_SHA256,
                    "commit": PRE_COMMIT,
                    "tax_year": 2026,
                    "snapshot_of": FUENTE,
                }
            )
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps({"source_repo": "https://example.invalid/x", "norms": norms}, indent=2),
            encoding="utf-8",
        )

    def write_stub(self, kind: str, *, source: str | None = None, extra: str = "") -> Path:
        body = (
            STUB.replace("@KIND@", kind)
            .replace("@SOURCE@", source if source is not None else CHAIN[kind])
            .replace("@FUENTE@", FUENTE)
            .replace("@QUEUE_ESCRIBE@", "QUOD_LG19_STUB_ESCRIBE")
        )
        path = self.root / "scripts" / f"lg_{kind}.py"
        path.write_text(body + extra, encoding="utf-8")
        return path

    def write_all(self) -> None:
        for kind in lg.KINDS:
            self.write_stub(kind)


class FlowCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="lg19-r2-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.repo = TinyRepo(self.root)

    def main(self, argv: list[str]) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = lg.main(["--root", str(self.root), *argv])
        return code, out.getvalue(), err.getvalue()

    def seeds(self, **kwargs) -> tuple[list[dict], dict | None]:
        return lg.reform_seeds(self.root, **kwargs)

    def pipeline(self) -> dict:
        return lg.run_pipeline(self.root, lg.synthetic_events(self.root))


# ---------------------------------------------------------------------------
# La reforma sale del diff de dos instantáneas
# ---------------------------------------------------------------------------


class SnapshotSeedTests(FlowCase):
    def test_las_semillas_son_el_diff_y_lo_dicen(self) -> None:
        seeds, origin = self.seeds()
        self.assertEqual(origin["base"]["id"], f"{FUENTE}_PRE")
        self.assertEqual(origin["head"]["id"], FUENTE)
        self.assertEqual(origin["cambios"], 3)
        kinds = {seed["payload"]["precepto"]: seed["payload"]["cambio"] for seed in seeds}
        self.assertEqual(kinds, {"art-24": "modificacion", "art-25": "baja", "art-26": "alta"})
        for seed in seeds:
            self.assertEqual(seed["payload"]["cambio_origen"], "diff_instantaneas")
            self.assertEqual(seed["payload"]["source_id"], FUENTE)
            self.assertEqual(seed["article"], f"{FUENTE}#{seed['payload']['precepto']}")
            self.assertEqual(lg.validate_event(seed), [])

    def test_el_cambio_sale_del_texto_no_de_una_constante(self) -> None:
        # Se acorta el precepto en la instantánea base: las líneas del diff tienen que cambiar.
        largo = snapshot("2012-01-01", {"24": "Una.\nDos.\nTres.\nCuatro.\n", "25": "Sale."})
        self.repo.write_snapshots(largo, snapshot("2026-01-01", HEAD_ARTICLES))
        antes = {s["payload"]["precepto"]: s["payload"]["lineas_antes"] for s in self.seeds()[0]}
        self.repo.write_snapshots(
            snapshot("2012-01-01", {"24": "Una.", "25": "Sale."}),
            snapshot("2026-01-01", HEAD_ARTICLES),
        )
        ahora = {s["payload"]["precepto"]: s["payload"]["lineas_antes"] for s in self.seeds()[0]}
        self.assertNotEqual(antes["art-24"], ahora["art-24"])
        self.assertEqual(antes["art-25"], ahora["art-25"])

    def test_sin_par_de_instantaneas_no_hay_reforma(self) -> None:
        self.repo.write_snapshots(None, snapshot("2026-01-01", HEAD_ARTICLES))
        seeds, origin = self.seeds()
        self.assertEqual(seeds, [])
        self.assertIsNone(origin)
        self.repo.write_all()
        code, out, _err = self.main(["simulate", "--json"])
        self.assertEqual(code, lg.EXIT_PENDIENTE)
        report = json.loads(out)
        self.assertEqual(report["estado"], "sin_reforma")
        self.assertEqual(report["resumen"]["cambios"], 0)
        self.assertEqual(report["resumen"]["tickets"], 0)
        self.assertEqual(report["trazabilidad"]["reformas"], 0)

    def test_el_par_elegido_es_el_que_menos_cambia(self) -> None:
        # Un segundo par, histórico, que cambiaría dos preceptos más: no debe ser el elegido.
        historico = self.root / "sources" / "prueba" / "2012" / "norma.historica.md"
        historico.parent.mkdir(parents=True)
        historico.write_text(
            snapshot(
                "2010-01-01",
                {"24": "Otro texto.", "25": "Otro más.", "26": "Ya estaba.", "27": "Solo aquí."},
            ),
            encoding="utf-8",
        )
        manifest = json.loads((self.root / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
        manifest["norms"].append(
            {
                "id": f"{FUENTE}_HISTORICA",
                "boe_id": BOE_ID,
                "local_path": "sources/prueba/2012/norma.historica.md",
                "sha256": SUELTA_SHA256,
                "commit": SUELTO_COMMIT,
                "tax_year": 2012,
                "historical_of": FUENTE,
            }
        )
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )
        pairs = [(base["id"], head["id"]) for base, head in lg.snapshot_pairs(self.root)]
        self.assertEqual(len(pairs), 2)
        _seeds, origin = self.seeds()
        # El par histórico cambia cuatro preceptos; el de la reforma, tres.
        self.assertEqual(origin["base"]["id"], f"{FUENTE}_PRE")
        self.assertEqual(origin["cambios"], 3)

    def test_el_par_se_puede_fijar_a_mano(self) -> None:
        seeds, origin = self.seeds(base_id=f"{FUENTE}_PRE", head_id=FUENTE)
        self.assertEqual(origin["cambios"], 3)
        self.assertEqual(len(seeds), 3)
        seeds, origin = self.seeds(base_id="NO_EXISTE")
        self.assertIsNone(origin)
        self.assertEqual(seeds, [])
        code, _out, err = self.main(["simulate", "--snapshot-base", "NO_EXISTE"])
        self.assertEqual(code, lg.EXIT_USO)
        self.assertIn("instantáneas", err)


# ---------------------------------------------------------------------------
# El contrato del cambio: `cambio` canónico, `change` legado
# ---------------------------------------------------------------------------


class ChangeContractTests(FlowCase):
    def test_la_clave_canonica_y_el_alias_se_leen_igual(self) -> None:
        self.assertEqual(lg.change_kind({"payload": {"cambio": "alta"}}), "alta")
        self.assertEqual(lg.change_kind({"payload": {"change": "baja"}}), "baja")
        self.assertIsNone(lg.change_kind({"payload": {"cambio": "inventado"}}))
        self.assertIsNone(lg.change_kind({"payload": {}}))
        self.assertIsNone(lg.change_kind({}))

    def test_el_alias_se_normaliza_sin_borrar_lo_publicado(self) -> None:
        events = [
            {"kind": "monitor", "article": "art-24", "payload": {"change": "modificacion"}},
            {"kind": "monitor", "article": "art-25", "payload": {"cambio": "alta"}},
        ]
        canonical, alias, conflicts = lg.canonicalise_changes(events)
        self.assertEqual(alias, 1)
        self.assertEqual(conflicts, [])
        self.assertEqual(canonical[0]["payload"]["cambio"], "modificacion")
        self.assertEqual(canonical[0]["payload"]["change"], "modificacion")
        self.assertNotIn("cambio", events[0]["payload"])  # la entrada no se muta

    def test_dos_claves_que_no_coinciden_se_informan(self) -> None:
        events = [{"kind": "monitor", "article": "art-24", "payload": {"cambio": "alta", "change": "baja"}}]
        canonical, _alias, conflicts = lg.canonicalise_changes(events)
        self.assertEqual(canonical[0]["payload"]["cambio"], "alta")
        self.assertEqual(len(conflicts), 1)
        self.assertIn("no coinciden", conflicts[0])
        report = lg.build_report(
            self.root,
            canonical,
            stages=[],
            pendientes=[],
            queue_dir=self.root / "_target" / "cola",
            synthetic=False,
            evidence_validation=lg.validate_evidence(self.root, canonical),
            kinds=lg.KINDS,
            failed=False,
            conflictos=conflicts,
        )
        self.assertEqual(report["contrato_cambio"]["clave"], "cambio")
        self.assertEqual(report["contrato_cambio"]["alias_legado"], "change")
        self.assertEqual(report["contrato_cambio"]["discrepancias"], conflicts)

    def test_el_flujo_cierra_la_interfaz_legada_del_monitor(self) -> None:
        # Un evento que solo publica `change` (como `lg_monitor`) llega al grafo con `cambio`.
        self.repo.write_all()
        seed = {
            "kind": "monitor",
            "boe_id": BOE_ID,
            "article": f"{FUENTE}#art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": [f"{SOURCE_REL}#art-24", f"commit:{COMMIT}"],
            "review_required": False,
            "payload": {"tipo": "cambio_articulo", "change": "modificacion"},
        }
        report = lg.run_pipeline(self.root, [seed])
        self.assertEqual(report["estado"], "completo", report["etapas"])
        self.assertEqual(report["contrato_cambio"]["alias_normalizados"], 1)
        self.assertEqual(report["resumen"]["impacto"], 1)
        self.assertTrue(report["trazabilidad"]["ok"], report["trazabilidad"])


# ---------------------------------------------------------------------------
# Trazabilidad de la reforma a la tarea, y control negativo
# ---------------------------------------------------------------------------


class TraceabilityTests(FlowCase):
    def test_reforma_impacto_ticket_tarea_en_cola(self) -> None:
        self.repo.write_all()
        report = self.pipeline()
        self.assertEqual(report["estado"], "completo", report["etapas"])
        self.assertEqual(report["resumen"]["cambios"], 3)
        self.assertEqual(report["resumen"]["actividad_ajena"], 3)  # solo el auditor
        rows = report["trazabilidad"]["filas"]
        self.assertEqual(len(rows), 3)
        for row in rows:
            self.assertEqual(row["fuente"], FUENTE)
            self.assertTrue(row["ok"], row)
            self.assertTrue(row["impacto"])
            self.assertEqual(row["tickets"], [f"T-{row['precepto']}"])
            self.assertEqual(row["en_cola"], row["tareas"])
            self.assertEqual(row["tareas_sin_fichero"], [])
        self.assertTrue(report["trazabilidad"]["ok"])

    def test_una_tarea_que_no_esta_en_disco_rompe_la_traza(self) -> None:
        for kind in lg.KINDS:
            self.repo.write_stub(kind)
        self.repo.write_stub("cola", extra="\nimport os\nos.environ['QUOD_LG19_STUB_ESCRIBE'] = '0'\n")
        report = self.pipeline()
        self.assertEqual(report["estado"], "sin_trazabilidad")
        row = report["trazabilidad"]["filas"][0]
        self.assertFalse(row["ok"])
        self.assertTrue(row["tareas_sin_fichero"], row)
        self.assertFalse(report["trazabilidad"]["ok"])
        code, out, _err = self.main(["simulate", "--json"])
        self.assertEqual(code, lg.EXIT_PENDIENTE)
        self.assertEqual(json.loads(out)["estado"], "sin_trazabilidad")

    def test_el_grafo_entero_no_es_el_impacto(self) -> None:
        # El grafo publica sus citas y, aparte, el impacto: solo lo segundo es de la reforma.
        self.repo.write_all()
        grafo = self.repo.write_stub("grafo")
        grafo.write_text(
            grafo.read_text(encoding="utf-8").replace(
                "payload[\"tipo\"] = \"impacto\"",
                "payload[\"tipo\"] = \"impacto\" if precepto.endswith('-24') else \"cita\"",
            ),
            encoding="utf-8",
        )
        report = self.pipeline()
        # Solo el impacto del art-24 cuenta; las citas de los demás preceptos son actividad del
        # grafo, no impacto de la reforma.
        self.assertEqual(report["resumen"]["impacto"], 1)

    def test_la_actividad_ajena_no_es_un_exito(self) -> None:
        self.repo.write_all()
        seed = {
            "kind": "monitor",
            "boe_id": BOE_ID,
            "article": f"{FUENTE}#art-24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": [f"{SOURCE_REL}#art-24"],
            "review_required": False,
            "payload": {"cambio": "modificacion"},
        }
        ajeno = {
            "kind": "monitor",
            "boe_id": BOE_ID,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {"code": "cobertura", "detail": "sin catálogo"},
        }
        report = lg.run_pipeline(self.root, [seed, ajeno])
        # La reforma se cuenta por eventos que declaran el cambio (semilla + monitor + temporal);
        # el aviso de cobertura no está entre ellos y no hay más cambios que uno.
        self.assertEqual(report["resumen"]["cambios"], 1)
        self.assertEqual(report["resumen"]["reforma"], 3)
        self.assertGreaterEqual(report["resumen"]["actividad_ajena"], 2)

    def test_el_inventario_de_otros_preceptos_no_es_un_ticket(self) -> None:
        self.repo.write_all()
        # Un backlog que, como el de verdad, habla de todo el inventario menos del precepto
        # reformado: la reforma se queda sin ticket, aunque la cadena funcione.
        backlog = self.repo.write_stub("backlog")
        backlog.write_text(
            backlog.read_text(encoding="utf-8").replace(
                '"article": event.get("article"),', '"article": "art-99",'
            ),
            encoding="utf-8",
        )
        report = self.pipeline()
        self.assertEqual(report["resumen"]["tickets"], 0)
        self.assertEqual(report["estado"], "sin_trazabilidad")
        self.assertTrue(all(not row["ok"] for row in report["trazabilidad"]["filas"]))

    def test_control_negativo_sin_reforma(self) -> None:
        # Las dos instantáneas son el mismo texto: no hay reforma que trazar.
        mismo = snapshot("2026-01-01", HEAD_ARTICLES)
        self.repo.write_snapshots(mismo, mismo)
        self.repo.write_all()
        code, out, _err = self.main(["simulate", "--json"])
        self.assertEqual(code, lg.EXIT_PENDIENTE)
        report = json.loads(out)
        self.assertEqual(report["estado"], "sin_reforma")
        self.assertEqual(report["resumen"]["reforma"], 0)
        self.assertEqual(report["resumen"]["impacto"], 0)
        self.assertEqual(report["resumen"]["tickets"], 0)
        self.assertEqual(report["resumen"]["cambios"], 0)
        self.assertEqual(report["trazabilidad"], {"reformas": 0, "trazadas": 0, "ok": False, "filas": []})
        text = lg.render_markdown(report)
        self.assertIn("Sin reforma que trazar", text)

    def test_el_informe_publica_la_trazabilidad(self) -> None:
        self.repo.write_all()
        report = self.pipeline()
        text = lg.render_markdown(report)
        self.assertIn("## 6. Trazabilidad reforma → impacto → ticket → tarea", text)
        self.assertIn("Completa: sí", text)
        self.assertIn(f"{FUENTE}#art-24", text)


# ---------------------------------------------------------------------------
# Identidad de la reforma entre etapas
# ---------------------------------------------------------------------------


class IdentityTests(unittest.TestCase):
    def test_la_fuente_se_lee_de_cada_etapa(self) -> None:
        self.assertEqual(lg.event_source({"article": "LIRPF_35_2006#art-24"}), "LIRPF_35_2006")
        self.assertEqual(
            lg.event_source({"payload": {"fuente": {"source_id": "LIRPF_35_2006"}}}),
            "LIRPF_35_2006",
        )
        self.assertEqual(
            lg.event_source({"payload": {"ticket": {"norm": {"id": "LIRPF_35_2006"}}}}),
            "LIRPF_35_2006",
        )
        self.assertIsNone(lg.event_source({"article": "art-24"}))

    def test_el_precepto_se_compara_sin_apartado(self) -> None:
        self.assertEqual(lg.precept_key("LIRPF_35_2006#art-24.1"), "art-24")
        self.assertEqual(lg.precept_key("LIRPF_35_2006#da-61.ª"), "da-61")
        self.assertEqual(lg.precept_key("art-24"), "art-24")
        self.assertIsNone(lg.precept_key(None))
        self.assertIsNone(lg.precept_key(""))

    def test_dos_eventos_de_la_misma_reforma_se_reconocen(self) -> None:
        seed = {
            "kind": "monitor",
            "article": "LIRPF_35_2006#art-24",
            "payload": {"cambio": "modificacion"},
        }
        grafo = {
            "kind": "grafo",
            "article": "ISD_29_1987#art-24",  # quien cita no es quien se reforma
            "payload": {"tipo": "impacto", "nodo": "module:x"},
        }
        impacto = {
            "kind": "grafo",
            "article": "LIRPF_35_2006#art-24.2",
            "payload": {"tipo": "impacto", "nodo": "module:y"},
        }
        reforms = lg.reform_identities([seed])
        self.assertTrue(lg.is_impact_of(impacto, reforms))
        self.assertFalse(lg.is_impact_of(grafo, reforms))
        cita = {"kind": "grafo", "article": "LIRPF_35_2006#art-24", "payload": {"tipo": "cita"}}
        self.assertFalse(lg.is_impact_of(cita, reforms))


# ---------------------------------------------------------------------------
# El corpus fijado: dos instantáneas reales
# ---------------------------------------------------------------------------


class RealSnapshotTests(unittest.TestCase):
    """El par `pre2027` de la LIRPF que ya está en `sources/`: el diff es el de verdad."""

    def setUp(self) -> None:
        self.root = Path(lg.__file__).resolve().parents[1]

    def pair(self):
        for base, head in lg.snapshot_pairs(self.root):
            if head["id"] == "LIRPF_35_2006" and base["id"].endswith("PRE2027_A"):
                return base, head
        return None

    def test_el_diff_del_corpus_da_los_cuatro_preceptos(self) -> None:
        pair = self.pair()
        if pair is None:
            self.skipTest("el corpus fijado no trae el par pre2027 de la LIRPF")
        base, head = pair
        rows = lg.snapshot_changes(self.root, base, head)
        self.assertEqual(
            [row["precepto"] for row in rows], ["art-101", "art-24", "art-85", "da-61"]
        )
        for row in rows:
            self.assertEqual(row["cambio"], "modificacion")
            self.assertEqual(row["efectos_con_fecha"], ["2027-01-01"])
        seeds, origin = lg.reform_seeds(
            self.root, base_id=base["id"], head_id=head["id"]
        )
        self.assertEqual(origin["cambios"], 4)
        self.assertEqual(
            [seed["article"] for seed in seeds],
            ["LIRPF_35_2006#art-101", "LIRPF_35_2006#art-24", "LIRPF_35_2006#art-85", "LIRPF_35_2006#da-61"],
        )
        validation = lg.validate_evidence(self.root, seeds)
        self.assertTrue(validation["ok"], validation["findings"])

    def test_la_simulacion_por_defecto_es_determinista(self) -> None:
        first = lg.synthetic_events(self.root)
        second = lg.synthetic_events(self.root)
        self.assertEqual(first, second)
        self.assertTrue(first)
        kinds = {lg.change_kind(seed) for seed in first}
        self.assertEqual(kinds, {"modificacion"})


if __name__ == "__main__":
    unittest.main()
