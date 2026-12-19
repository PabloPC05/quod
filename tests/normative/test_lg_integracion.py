"""Tests de `scripts/lg_integracion.py`: contrato, flujo, evidencia, informe y cola.

Se ejecutan sin red, sin Catala y **sin depender de los seis módulos reales** de la línea: cada test
construye un repo mínimo (`sources/MANIFEST.json`, una fuente fijada, un ADR) y escribe sus propios
`scripts/lg_<kind>.py` de mentira con el contrato común. Así se fija lo que el integrador promete,
que es orquestar y verificar, no el contenido de `lg_monitor.py` ni de `lg_grafo.py`:

1. **El contrato se comprueba de verdad**: firma `run(root, events)`, retorno `list[dict]`, no
   mutación de la entrada, eventos con los ocho campos y CLI que imprime un array JSON. Un módulo
   ausente es `pendiente` (salida 3), no un éxito ni un fallo genérico.
2. **El flujo encadena Reforma → Impacto → Tickets** sobre la historia acumulada, cuenta las tres
   cifras y deja los tickets en una cola temporal de un `mkdtemp` (o la que se le pida), con los
   ficheros que realmente existen.
3. **Una etapa ausente o rota no se disimula**: `estado` pasa a `incompleto` o `fallido`, la etapa
   queda en `pendientes` y el código de salida lo dice.
4. **La evidencia se clasifica, no se adorna**: una ruta fijada en el `MANIFEST`, un `commit:` o un
   `boe:` verifican; una ruta que no existe, una fuente sin fijar y la prosa libre se listan con su
   motivo y nunca cuentan como verificadas.
"""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_integracion as lg  # noqa: E402

COMMIT = "a" * 40
OTRO_COMMIT = "b" * 40
SHA256 = "c" * 64
SHA256_PRE = "d" * 64
#: Huella y commit que **no** están en el `MANIFEST`: una evidencia que no verifica.
SUELTA_SHA256 = "f" * 64
SUELTO_COMMIT = "e" * 40
BOE_ID = "BOE-A-2006-20764"
SOURCE_REL = "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md"
BASE_REL = "sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027.md"
ADR_REL = "docs/ADR/011-ejemplo.md"

#: Las dos instantáneas de prueba del mismo corpus. El diff es real: art. 24 cambia de texto, el
#: art. 25 desaparece y el art. 26 aparece, que son las tres clases de cambio de la línea.
BASE_SNAPSHOT = """\
---
title: "Norma de prueba"
publication_date: "2006-11-29"
entry_into_force: "2007-01-01"
last_updated: "2012-01-01"
---

###### Artículo 24. Precepto que la reforma cambia.

Texto anterior del precepto veinticuatro.

###### Artículo 25. Precepto que la versión fijada ya no tiene.

Texto que sale de la norma.
"""

HEAD_SNAPSHOT = """\
---
title: "Norma de prueba"
publication_date: "2006-11-29"
entry_into_force: "2007-01-01"
last_updated: "2026-01-01"
---

###### Artículo 24. Precepto que la reforma cambia.

Texto nuevo del precepto veinticuatro, ya reformado.

###### Artículo 26. Precepto que añade la reforma.

Texto que entra con la reforma.
"""

CHANGE_BY_ARTICLE = {"art-24": "modificacion", "art-25": "baja", "art-26": "alta"}

STUB_TEMPLATE = '''\
"""Módulo de prueba `lg_@KIND@.py`: contrato mínimo, offline y determinista."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

KIND = "@KIND@"
SOURCE = "@SOURCE@"
DE = "@DE@"


def change_of(event: dict) -> str:
    for key in ("cambio", "change"):
        value = (event.get("payload") or {}).get(key)
        if value in ("alta", "modificacion", "baja"):
            return value
    return ""


def precepto_of(event: dict) -> str:
    """El precepto sin la norma: el `article` del contrato va como `NORMA#art-24`."""
    article = event.get("article") or ""
    return article.split("#")[-1]


def derive(event: dict) -> dict:
    cambio = change_of(event)
    precepto = precepto_of(event)
    payload = {"de": KIND, "modulo": KIND, "cambio": cambio} if cambio else {"de": KIND, "modulo": KIND}
    if KIND == "grafo":
        payload["tipo"] = "impacto"
        payload["nodo"] = "module:%s" % precepto
    if KIND == "backlog":
        payload["ticket"] = {"id": "T-%s" % precepto}
    if KIND == "cola":
        payload["accion"] = "tarea"
        payload["tarea"] = {
            "id": "T-%s:coder" % precepto,
            "ticket": "T-%s" % precepto,
        }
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


def run(root: Path, events: list[dict]) -> list[dict]:
    produced = [
        derive(event)
        for event in events
        if event.get("kind") == SOURCE and event.get("payload", {}).get("de") == (DE or None)
    ]
    if KIND == "cola":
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

#: Cadena del flujo: quién consume a quién en los módulos de mentira.
CHAIN: dict[str, tuple[str, str]] = {
    "monitor": ("monitor", ""),
    "temporal": ("monitor", "monitor"),
    "grafo": ("temporal", "temporal"),
    "auditoria": ("grafo", "grafo"),
    "backlog": ("auditoria", "auditoria"),
    "cola": ("backlog", "backlog"),
}


def canonical_event(**overrides) -> dict:
    event = {
        "kind": "monitor",
        "boe_id": BOE_ID,
        "article": "art-24",
        "tax_year": 2026,
        "source_commit": COMMIT,
        "evidence": [f"{SOURCE_REL}#art-24", f"commit:{COMMIT}"],
        "review_required": False,
        "payload": {"tipo": "reforma_publicada", "cambio": "modificacion"},
    }
    event.update(overrides)
    return event


class Repo:
    """Repo mínimo de juguete: fuentes fijadas, un ADR y `scripts/` para los módulos.

    Trae **dos instantáneas** del mismo corpus (la fijada y su `pre2027`), que es de donde la
    simulación saca los cambios: sin par de instantáneas no hay reforma que simular.
    """

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "scripts").mkdir(parents=True, exist_ok=True)
        (root / "sources" / "lirpf_35_2006" / "2026" / "pre2027").mkdir(parents=True, exist_ok=True)
        (root / "docs" / "ADR").mkdir(parents=True, exist_ok=True)
        (root / BASE_REL).write_text(BASE_SNAPSHOT, encoding="utf-8")
        (root / SOURCE_REL).write_text(HEAD_SNAPSHOT, encoding="utf-8")
        (root / ADR_REL).write_text("# ADR 011\n", encoding="utf-8")
        self.write_manifest()

    def write_manifest(self, norms=None) -> None:
        if norms is None:
            norms = [
                {
                    "id": "LIRPF_35_2006",
                    "boe_id": BOE_ID,
                    "local_path": SOURCE_REL,
                    "sha256": SHA256,
                    "commit": COMMIT,
                    "tax_year": 2026,
                },
                {
                    "id": "LIRPF_35_2006_PRE",
                    "boe_id": BOE_ID,
                    "local_path": BASE_REL,
                    "sha256": SHA256_PRE,
                    "commit": OTRO_COMMIT,
                    "tax_year": 2026,
                    "snapshot_of": "LIRPF_35_2006",
                },
            ]
        manifest = {
            "source_repo": "https://github.com/legalize-dev/legalize-es",
            "norms": norms,
        }
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    @property
    def scripts(self) -> Path:
        return self.root / "scripts"

    def write_stub(self, kind: str, *, source: str | None = None, de: str | None = None) -> Path:
        source_kind, source_de = CHAIN[kind]
        body = (
            STUB_TEMPLATE.replace("@KIND@", kind)
            .replace("@SOURCE@", source if source is not None else source_kind)
            .replace("@DE@", de if de is not None else source_de)
        )
        path = self.scripts / f"lg_{kind}.py"
        path.write_text(body, encoding="utf-8")
        return path

    def write_all(self) -> None:
        for kind in lg.KINDS:
            self.write_stub(kind)

    def write_raw(self, kind: str, body: str) -> Path:
        path = self.scripts / f"lg_{kind}.py"
        path.write_text(body, encoding="utf-8")
        return path


class RepoCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="lg19-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.repo = Repo(self.root)

    def run_main(self, argv: list[str]) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = lg.main(["--root", str(self.root), *argv])
        return code, out.getvalue(), err.getvalue()


# ---------------------------------------------------------------------------
# Contrato del evento
# ---------------------------------------------------------------------------


class EventContractTests(unittest.TestCase):
    def test_evento_canonico_no_tiene_hallazgos(self) -> None:
        self.assertEqual(lg.validate_event(canonical_event()), [])

    def test_los_ocho_campos_son_obligatorios(self) -> None:
        for key in lg.REQUIRED_KEYS:
            event = canonical_event()
            del event[key]
            issues = lg.validate_event(event)
            self.assertTrue(
                any(issue.code == "campo_ausente" and key in issue.detail for issue in issues),
                f"falta `{key}` y no se detecta: {issues}",
            )

    def test_un_campo_de_mas_solo_avisa(self) -> None:
        issues = lg.validate_event(canonical_event(extra="x"))
        self.assertEqual([issue.level for issue in issues], [lg.AVISO])
        self.assertEqual(issues[0].code, "campo_desconocido")

    def test_kind_fuera_de_la_linea_es_error(self) -> None:
        codes = [issue.code for issue in lg.validate_event(canonical_event(kind="inventado"))]
        self.assertIn("kind_desconocido", codes)

    def test_el_cierre_de_integracion_se_acepta_con_su_lista(self) -> None:
        closure = canonical_event(kind=lg.INTEGRATION_KIND, article=None, tax_year=None)
        self.assertEqual(lg.validate_event(closure, allowed=lg.ALL_EVENT_KINDS), [])
        self.assertIn(
            "kind_desconocido",
            [issue.code for issue in lg.validate_event(closure, allowed=lg.KINDS)],
        )

    def test_tax_year_int_o_null_y_nunca_una_cadena(self) -> None:
        self.assertEqual(lg.validate_event(canonical_event(tax_year=None)), [])
        codes = [issue.code for issue in lg.validate_event(canonical_event(tax_year="2026"))]
        self.assertIn("tax_year_forma", codes)
        codes = [issue.code for issue in lg.validate_event(canonical_event(tax_year=True))]
        self.assertIn("tax_year_forma", codes)
        codes = [issue.code for issue in lg.validate_event(canonical_event(tax_year=1200))]
        self.assertIn("tax_year_rango", codes)

    def test_review_required_no_admite_null(self) -> None:
        codes = [issue.code for issue in lg.validate_event(canonical_event(review_required=None))]
        self.assertIn("review_no_bool", codes)

    def test_evidence_es_lista_de_cadenas_no_vacias(self) -> None:
        codes = [issue.code for issue in lg.validate_event(canonical_event(evidence="x"))]
        self.assertIn("evidence_forma", codes)
        codes = [issue.code for issue in lg.validate_event(canonical_event(evidence=["  "]))]
        self.assertIn("evidence_item", codes)
        issues = lg.validate_event(canonical_event(evidence=[]))
        self.assertEqual([issue.code for issue in issues], ["sin_evidencia"])
        self.assertEqual(issues[0].level, lg.AVISO)

    def test_commit_de_40_hex_en_minusculas(self) -> None:
        self.assertEqual(lg.validate_event(canonical_event(source_commit=None)), [])
        self.assertEqual(lg.validate_event(canonical_event(source_commit=COMMIT)), [])
        for bad in ("abc", COMMIT.upper(), 42):
            codes = [issue.code for issue in lg.validate_event(canonical_event(source_commit=bad))]
            self.assertIn("commit_forma", codes)

    def test_payload_tiene_que_ser_objeto(self) -> None:
        codes = [issue.code for issue in lg.validate_event(canonical_event(payload=[1]))]
        self.assertIn("payload_forma", codes)

    def test_una_lista_que_no_es_lista(self) -> None:
        issues = lg.validate_events({"events": []})
        self.assertEqual([issue.code for issue in issues], ["eventos_no_lista"])

    def test_la_lista_valida_indica_el_indice(self) -> None:
        issues = lg.validate_events([canonical_event(), {"kind": "monitor"}])
        self.assertTrue(all(issue.index == 1 for issue in issues))
        self.assertTrue(issues)


# ---------------------------------------------------------------------------
# Contrato de los módulos
# ---------------------------------------------------------------------------


class ContractTests(RepoCase):
    def test_los_seis_stubs_cumplen(self) -> None:
        self.repo.write_all()
        report = lg.check_contract(self.root)
        self.assertTrue(report["ok"], report)
        self.assertEqual(report["pendientes"], [])
        self.assertEqual(report["incumplen"], [])
        self.assertEqual([entry["kind"] for entry in report["kinds"]], list(lg.KINDS))

    def test_un_modulo_ausente_es_pendiente_y_no_fallo(self) -> None:
        for kind in lg.KINDS[:3]:
            self.repo.write_stub(kind)
        report = lg.check_contract(self.root, probe=False)
        self.assertFalse(report["ok"])
        self.assertEqual(report["pendientes"], ["auditoria", "backlog", "cola"])
        self.assertEqual(report["incumplen"], [])
        code, _out, _err = self.run_main(["contract", "--no-cli", "--json"])
        self.assertEqual(code, lg.EXIT_PENDIENTE)

    def test_la_firma_tiene_que_ser_root_events(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(events):\n    return []\n\ndef main():\n    return 0\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertFalse(check.ok)
        self.assertTrue(any("firma" in error for error in check.errors), check.errors)

    def test_el_retorno_tiene_que_ser_una_lista(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(root, events):\n    return {'kind': 'monitor'}\n\n"
            "def main():\n    return 0\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertFalse(check.ok)
        self.assertTrue(any("list[dict]" in error for error in check.errors), check.errors)

    def test_un_evento_incompleto_rompe_el_contrato(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(root, events):\n    return [{'kind': 'monitor'}]\n\n"
            "def main():\n    return 0\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertFalse(check.ok)
        self.assertTrue(any("campo_ausente" in error for error in check.errors), check.errors)

    def test_mutar_la_entrada_es_un_aviso(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(root, events):\n"
            "    events.append({'kind': 'monitor'})\n"
            "    return []\n\n"
            "def main():\n    return 0\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertTrue(check.ok, check.errors)
        self.assertTrue(any("muta" in warning for warning in check.warnings), check.warnings)

    def test_importar_red_es_un_aviso(self) -> None:
        self.repo.write_raw(
            "monitor",
            "import socket\n\n\ndef run(root, events):\n    return []\n\n"
            "def main():\n    return 0\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertTrue(check.ok, check.errors)
        self.assertTrue(any("red" in warning for warning in check.warnings), check.warnings)

    def test_un_run_que_revienta_es_un_error(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(root, events):\n    raise RuntimeError('boom')\n\n"
            "def main():\n    return 0\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertFalse(check.ok)
        self.assertTrue(any("revienta" in error for error in check.errors), check.errors)

    def test_la_cli_tiene_que_imprimir_un_array_json(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(root, events):\n    return []\n\n"
            "def main():\n"
            "    print('no soy json')\n"
            "    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=True, timeout=30)
        self.assertFalse(check.ok)
        self.assertTrue(any("cli" in error for error in check.errors), check.errors)

    def test_la_cli_que_sale_mal_se_informa(self) -> None:
        self.repo.write_raw(
            "monitor",
            "import sys\n\n\ndef run(root, events):\n    return []\n\n"
            "def main():\n"
            "    print('fallo interno', file=sys.stderr)\n"
            "    return 1\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=True, timeout=30)
        self.assertFalse(check.ok)
        self.assertTrue(any("sale 1" in error for error in check.errors), check.errors)

    def test_la_cli_tolera_logs_antes_del_array(self) -> None:
        self.repo.write_raw(
            "monitor",
            "import json\n\n\ndef run(root, events):\n    return []\n\n"
            "def main():\n"
            "    print('arrancando modulo de prueba')\n"
            "    print(json.dumps(run(None, [])))\n"
            "    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=True, timeout=30)
        self.assertTrue(check.ok, check.errors)

    def test_una_cli_sin_salida_se_informa(self) -> None:
        self.repo.write_raw(
            "monitor",
            "def run(root, events):\n    return []\n\n"
            "def main():\n    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=True, timeout=30)
        self.assertFalse(check.ok)
        self.assertTrue(any("stdout vacío" in error for error in check.errors), check.errors)

    def test_un_modulo_que_no_importa_se_informa(self) -> None:
        self.repo.write_raw("monitor", "def run(root, events:\n    return []\n")
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertFalse(check.ok)
        self.assertTrue(any("import" in error for error in check.errors), check.errors)

    def test_sin_run_no_hay_contrato(self) -> None:
        self.repo.write_raw("monitor", "def otra_cosa(root, events):\n    return []\n")
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=False)
        self.assertFalse(check.ok)
        self.assertTrue(any("no expone `run`" in error for error in check.errors), check.errors)

    def test_el_contrato_en_markdown_lista_ausentes(self) -> None:
        self.repo.write_stub("monitor")
        report = lg.check_contract(self.root, probe=False)
        text = lg.render_contract_markdown(report)
        self.assertIn("INCOMPLETO", text)
        self.assertIn("`cola`", text)


# ---------------------------------------------------------------------------
# Flujo de extremo a extremo
# ---------------------------------------------------------------------------


class PipelineTests(RepoCase):
    def test_flujo_completo_reforma_impacto_tickets(self) -> None:
        self.repo.write_all()
        queue = self.root / "_target" / "lg19" / "cola"
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root), queue_dir=queue)

        self.assertEqual(report["estado"], "completo", report["etapas"])
        self.assertEqual(report["pendientes"], [])
        self.assertEqual([stage["status"] for stage in report["etapas"]], ["ejecutada"] * 6)
        # Las tres semillas son los tres cambios reales del diff: modificación, baja y alta.
        self.assertEqual(report["resumen"]["semilla"], 3)
        self.assertEqual(report["resumen"]["cambios"], 3)
        # `reforma` cuenta eventos: 3 semillas + 3 de monitor + 3 de temporal.
        self.assertEqual(report["resumen"]["reforma"], 9)
        self.assertEqual(report["resumen"]["impacto"], 3)
        self.assertEqual(report["resumen"]["tickets"], 6)
        self.assertEqual(report["resumen"]["por_kind"]["cola"], 3)
        # Los eventos del auditor no son reforma, impacto ni ticket: actividad ajena.
        self.assertEqual(report["resumen"]["actividad_ajena"], 3)

        self.assertEqual(len(report["cola_ficheros"]), 3)
        self.assertTrue(all(name.startswith("ticket-") for name in report["cola_ficheros"]))
        for name in report["cola_ficheros"]:
            payload = json.loads((queue / name).read_text(encoding="utf-8"))
            self.assertEqual(payload["kind"], "cola")
            self.assertEqual(payload["payload"]["modulo"], "cola")

        # Cada reforma llega a su ticket y a su tarea, y la tarea está en la cola.
        trace = report["trazabilidad"]
        self.assertTrue(trace["ok"], trace)
        self.assertEqual(trace["reformas"], 3)
        self.assertEqual(
            sorted(row["precepto"] for row in trace["filas"]), ["art-24", "art-25", "art-26"]
        )
        for row in trace["filas"]:
            self.assertEqual(row["fuente"], "LIRPF_35_2006")
            self.assertEqual(row["cambio"], CHANGE_BY_ARTICLE[row["precepto"]])
            self.assertEqual(row["article"], f"LIRPF_35_2006#{row['precepto']}")
            self.assertTrue(row["impacto"])
            self.assertEqual(row["tickets"], [f"T-{row['precepto']}"])
            self.assertEqual(row["en_cola"], row["tareas"])


    def test_el_flujo_pasa_la_historia_acumulada(self) -> None:
        self.repo.write_all()
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        entradas = {stage["kind"]: stage["entrada"] for stage in report["etapas"]}
        # Cada etapa ve más que la anterior: la cadena no se reinicia.
        self.assertEqual(
            [entradas[kind] for kind in lg.KINDS],
            sorted(entradas[kind] for kind in lg.KINDS),
        )
        self.assertGreater(entradas["cola"], entradas["monitor"])

    def test_una_etapa_ausente_deja_el_flujo_incompleto(self) -> None:
        for kind in lg.KINDS:
            if kind != "grafo":
                self.repo.write_stub(kind)
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        self.assertEqual(report["estado"], "incompleto")
        self.assertEqual(report["pendientes"], ["grafo"])
        self.assertEqual(report["resumen"]["impacto"], 0)
        status = {stage["kind"]: stage["status"] for stage in report["etapas"]}
        self.assertEqual(status["grafo"], "ausente")
        # Las etapas posteriores sí corren: no se finge un corte que no hubo.
        self.assertEqual(status["cola"], "ejecutada")

    def test_una_salida_invalida_para_el_flujo(self) -> None:
        self.repo.write_all()
        self.repo.write_raw(
            "grafo",
            "def run(root, events):\n"
            "    return [{'kind': 'grafo', 'boe_id': None}]\n\n"
            "def main():\n    return 0\n",
        )
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        self.assertEqual(report["estado"], "fallido")
        self.assertEqual(report["pendientes"], ["grafo", "auditoria", "backlog", "cola"])
        status = {stage["kind"]: stage["status"] for stage in report["etapas"]}
        self.assertEqual(status["grafo"], "salida_invalida")
        self.assertEqual(status["auditoria"], "no_ejecutada")

    def test_una_etapa_que_revienta_para_el_flujo(self) -> None:
        self.repo.write_all()
        self.repo.write_raw(
            "backlog",
            "def run(root, events):\n    raise RuntimeError('boom')\n\n"
            "def main():\n    return 0\n",
        )
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        self.assertEqual(report["estado"], "fallido")
        self.assertEqual(report["pendientes"], ["backlog", "cola"])
        backlog = [stage for stage in report["etapas"] if stage["kind"] == "backlog"][0]
        self.assertEqual(backlog["status"], "fallo")
        self.assertTrue(backlog["errors"])

    def test_la_cola_no_puede_vivir_en_sources(self) -> None:
        self.repo.write_all()
        with self.assertRaises(ValueError):
            lg.run_pipeline(
                self.root,
                lg.synthetic_events(self.root),
                queue_dir=self.root / "sources" / "cola",
            )
        with self.assertRaises(ValueError):
            lg.run_pipeline(
                self.root,
                lg.synthetic_events(self.root),
                queue_dir=self.root / "src" / "cola",
            )

    def test_la_cola_puede_vivir_en_target(self) -> None:
        self.repo.write_all()
        queue = self.root / lg.DEFAULT_QUEUE_DIRNAME
        self.assertIsNone(lg.check_queue_dir(queue, self.root))
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root), queue_dir=queue)
        self.assertEqual(report["estado"], "completo")

    def test_la_cola_por_defecto_es_un_temporal(self) -> None:
        previous = os.environ.pop(lg.QUEUE_ENV, None)
        self.addCleanup(lambda: os.environ.__setitem__(lg.QUEUE_ENV, previous) if previous else None)
        queue = lg.default_queue_dir()
        self.assertTrue(queue.is_dir())
        self.assertFalse(str(queue).startswith(str(self.root)))

    def test_la_cola_respeta_la_variable_de_entorno(self) -> None:
        target = self.root / "_target" / "cola-env"
        previous = os.environ.get(lg.QUEUE_ENV)
        os.environ[lg.QUEUE_ENV] = str(target)
        try:
            self.assertEqual(lg.default_queue_dir(), target)
        finally:
            if previous is None:
                os.environ.pop(lg.QUEUE_ENV, None)
            else:
                os.environ[lg.QUEUE_ENV] = previous

    def test_simulate_marca_la_ejecucion_como_sintetica(self) -> None:
        self.repo.write_all()
        code, out, _err = self.run_main(["simulate", "--json"])
        self.assertEqual(code, lg.EXIT_OK)
        report = json.loads(out)
        self.assertTrue(report["sintetico"])
        self.assertEqual(report["estado"], "completo")
        self.assertEqual(report["evidencia"]["modo"], "estructural")
        self.assertIn("cola_ficheros", report)
        self.assertTrue(report["cola_ficheros"])

    def test_simulate_sin_modulos_sale_pendiente(self) -> None:
        code, out, _err = self.run_main(["simulate"])
        self.assertEqual(code, lg.EXIT_PENDIENTE)
        self.assertIn("incompleto", out)
        self.assertIn("Pendientes", out)

    def test_pipeline_con_eventos_reales_por_fichero(self) -> None:
        self.repo.write_all()
        events = [canonical_event()]
        path = self.root / "eventos.json"
        path.write_text(json.dumps({"events": events}), encoding="utf-8")
        code, out, _err = self.run_main(["pipeline", "--events", str(path), "--json"])
        self.assertEqual(code, lg.EXIT_OK)
        report = json.loads(out)
        self.assertFalse(report["sintetico"])
        self.assertEqual(report["estado"], "completo")
        self.assertEqual(report["evidencia"]["modo"], "fijada")
        self.assertEqual(report["resumen"]["semilla"], 1)
        self.assertEqual(report["resumen"]["reforma"], 3)

    def test_pipeline_rechaza_una_semilla_invalida(self) -> None:
        self.repo.write_all()
        path = self.root / "eventos.json"
        path.write_text(json.dumps([{"kind": "monitor"}]), encoding="utf-8")
        code, _out, err = self.run_main(["pipeline", "--events", str(path)])
        self.assertEqual(code, lg.EXIT_FALLO)
        self.assertIn("campo_ausente", err)

    def test_pipeline_exige_events_y_sale_dos(self) -> None:
        code, _out, err = self.run_main(["pipeline"])
        self.assertEqual(code, lg.EXIT_USO)
        self.assertIn("--events", err)

    def test_strict_sale_uno_si_la_evidencia_no_verifica(self) -> None:
        self.repo.write_all()
        event = canonical_event(evidence=["sources/inventada/doc.md"])
        path = self.root / "eventos.json"
        path.write_text(json.dumps([event]), encoding="utf-8")
        code, _out, _err = self.run_main(["pipeline", "--events", str(path), "--strict"])
        self.assertEqual(code, lg.EXIT_FALLO)
        code, _out, _err = self.run_main(["pipeline", "--events", str(path)])
        self.assertEqual(code, lg.EXIT_OK)

    def test_run_devuelve_eventos_y_cierre(self) -> None:
        self.repo.write_all()
        events = lg.run(self.root, lg.synthetic_events(self.root))
        self.assertIsInstance(events, list)
        errors, _warnings = lg.split_issues(lg.validate_events(events, allowed=lg.ALL_EVENT_KINDS))
        # El cierre no lleva evidencia propia (es un informe) y eso es un aviso, no un error.
        self.assertEqual(errors, [])
        closure = events[-1]
        self.assertEqual(closure["kind"], lg.INTEGRATION_KIND)
        self.assertFalse(closure["review_required"])
        self.assertEqual(closure["payload"]["estado"], "completo")
        self.assertEqual(closure["payload"]["resumen"]["impacto"], 3)
        self.assertEqual(closure["payload"]["trazabilidad"]["reformas"], 3)
        self.assertTrue(closure["payload"]["trazabilidad"]["ok"])
        self.assertTrue(Path(closure["payload"]["queue_dir"]).is_dir())

    def test_run_marca_revision_si_falta_una_etapa(self) -> None:
        for kind in lg.KINDS:
            if kind != "cola":
                self.repo.write_stub(kind)
        events = lg.run(self.root, lg.synthetic_events(self.root))
        closure = events[-1]
        self.assertTrue(closure["review_required"])
        self.assertEqual(closure["payload"]["estado"], "incompleto")
        self.assertEqual(closure["payload"]["pendientes"], ["cola"])


# ---------------------------------------------------------------------------
# Compatibilidad con los módulos de la línea
# ---------------------------------------------------------------------------


class CompatibilityTests(RepoCase):
    """Lo que el integrador hace cuando un módulo no es idéntico a los demás.

    Los seis módulos se escribieron en paralelo: sus CLI no son la misma (subcomandos, documentos
    con `events`) y el de la cola simula por defecto. El flujo tiene que aceptar esa variedad sin
    fingir que todos son iguales, y tiene que informar de qué forma ha usado.
    """

    def test_la_invocacion_de_la_cli_que_funciona_se_registra(self) -> None:
        self.repo.write_raw(
            "monitor",
            "import json\n\n\ndef run(root, events):\n    return []\n\n"
            "def main():\n    print(json.dumps({'schema': 'x', 'events': run(None, [])}))\n"
            "    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        check = lg.check_kind(self.root, self.repo.scripts, "monitor", probe=True, timeout=30)
        self.assertTrue(check.ok, check.errors)
        self.assertIsNotNone(check.cli)
        self.assertIn("scan", check.cli)
        self.assertIn(str(self.root), check.cli)

    def test_un_documento_con_events_es_una_salida_valida(self) -> None:
        self.assertEqual(lg._cli_events({"events": []}), [])
        self.assertEqual(lg._cli_events({"eventos": [{"kind": "monitor"}]}), [{"kind": "monitor"}])
        self.assertIsNone(lg._cli_events({"nada": 1}))
        self.assertIsNone(lg._cli_events("texto"))

    def test_las_formas_de_invocacion_son_por_etapa_y_genericas(self) -> None:
        self.assertIn(("run", "--root", "{root}", "--events", "{events}", "--format", "json"), lg.cli_invocations("cola"))
        self.assertEqual(lg.cli_invocations("backlog"), lg.CLI_FALLBACK)
        self.assertIn(
            ("--root", "{root}", "impacto", "--events", "{events}"), lg.cli_invocations("grafo")
        )
        self.assertEqual(lg.cli_invocations("monitor")[-1], lg.CLI_FALLBACK[-1])

    def test_el_flujo_activa_apply_si_la_etapa_lo_declara(self) -> None:
        self.repo.write_all()
        self.repo.write_raw(
            "cola",
            "import json\nimport os\nfrom pathlib import Path\n\n\n"
            "def run(root, events, *, apply=False):\n"
            "    queue = Path(os.environ['QUOD_LG19_QUEUE_DIR'])\n"
            "    queue.mkdir(parents=True, exist_ok=True)\n"
            "    (queue / 'apply.txt').write_text(str(apply), encoding='utf-8')\n"
            "    return []\n\n"
            "def main():\n    print('[]')\n    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        apply_file = self.root / report["queue_dir"] / "apply.txt"
        self.assertTrue(apply_file.is_file())
        self.assertEqual(apply_file.read_text(encoding="utf-8"), "True")

    def test_solo_se_incorpora_lo_que_la_etapa_aporta(self) -> None:
        a, b = canonical_event(), canonical_event(article="art-25")
        self.assertEqual(lg.new_events([a, b], [a]), [b])
        self.assertEqual(lg.new_events([b], [a]), [b])
        self.assertEqual(lg.new_events([], []), [])
        self.assertEqual(lg.new_events([a], []), [a])

    def test_una_etapa_que_acumula_no_duplica_la_historia(self) -> None:
        self.repo.write_all()
        self.repo.write_raw(
            "auditoria",
            "def run(root, events):\n"
            "    events.append({\n"
            "        'kind': 'auditoria',\n"
            "        'boe_id': 'BOE-A-2006-20764',\n"
            "        'article': 'art-24',\n"
            "        'tax_year': 2026,\n"
            "        'source_commit': None,\n"
            "        'evidence': ['sources/lirpf_35_2006/2026/BOE-A-2006-20764.md'],\n"
            "        'review_required': False,\n"
            "        'payload': {'tipo': 'resumen'},\n"
            "    })\n"
            "    return events\n\n"
            "def main():\n    print('[]')\n    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        # Este módulo añade un único evento y devuelve la historia: no se duplica nada.
        self.assertEqual(report["resumen"]["por_kind"]["auditoria"], 1)
        # 3 semillas + 3 de monitor + 3 de temporal + 3 del grafo + 1 del auditor = 13, y ni uno
        # de más: el auditor devuelve la historia entera y aun así no se duplica. El backlog y la
        # cola de este módulo de prueba no reconocen su evento (`payload.de` es suyo), así que no
        # añaden nada; lo que se mide aquí es la no duplicación, no la cadena completa.
        self.assertEqual(report["resumen"]["eventos"], 13)
        auditoria = [stage for stage in report["etapas"] if stage["kind"] == "auditoria"][0]
        self.assertTrue(
            any("se incorpora solo lo nuevo" in warning for warning in auditoria["warnings"]),
            auditoria["warnings"],
        )
        self.assertEqual(auditoria["salida"], 1)

    def test_la_etapa_recibe_una_copia_de_la_historia(self) -> None:
        self.repo.write_all()
        self.repo.write_raw(
            "temporal",
            "def run(root, events):\n"
            "    events.clear()\n"
            "    return []\n\n"
            "def main():\n    print('[]')\n    return 0\n\n"
            "if __name__ == '__main__':\n    raise SystemExit(main())\n",
        )
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        # La etapa ha vaciado su copia, no la historia del flujo.
        self.assertEqual(report["resumen"]["semilla"], 3)
        self.assertEqual(report["resumen"]["por_kind"]["monitor"], 6)
        # La etapa se ha llevado por delante su cadena: la reforma ya no llega a una tarea y el
        # flujo no se declara completo aunque las seis etapas hayan corrido.
        self.assertEqual(report["estado"], "sin_trazabilidad")

    def test_sin_apply_declarado_no_se_pasa_nada_de_mas(self) -> None:
        def run(root, events):  # firma del contrato, sin extras
            return []

        self.assertEqual(lg.stage_kwargs(run), {})
        self.assertEqual(lg.stage_kwargs(lambda root, events, *, apply=False: []), {"apply": True})

    def test_los_artefactos_declarados_se_cuentan_en_disco(self) -> None:
        queue = self.root / "_target" / "lg_cola" / "queue.json"
        queue.parent.mkdir(parents=True)
        queue.write_text(json.dumps({"tasks": [{"id": "a"}, {"id": "b"}]}), encoding="utf-8")
        rows = lg.collect_artifacts(self.root, lg.KINDS)
        cola = [row for row in rows if row["kind"] == "cola"]
        self.assertEqual(len(cola), len(lg.STAGE_ARTIFACTS["cola"]))
        self.assertTrue(cola[0]["existe"])
        self.assertEqual(cola[0]["tareas"], 2)
        self.assertFalse(cola[1]["existe"])

    def test_el_informe_publica_los_artefactos_y_las_tareas(self) -> None:
        self.repo.write_all()
        queue = self.root / "_target" / "lg_cola" / "queue.json"
        queue.parent.mkdir(parents=True)
        queue.write_text(json.dumps({"tasks": [{"id": "a"}]}), encoding="utf-8")
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        self.assertEqual(report["cola_artefactos"][0]["tareas"], 1)
        text = lg.render_markdown(report)
        self.assertIn("## 5. Cola temporal", text)
        self.assertIn("_target/lg_cola/queue.json", text)

    def test_el_cierre_cuenta_los_tickets_encolados_de_verdad(self) -> None:
        self.repo.write_all()
        queue = self.root / "_target" / "lg_cola" / "queue.json"
        queue.parent.mkdir(parents=True)
        queue.write_text(json.dumps({"tasks": [{"id": "a"}, {"id": "b"}, {"id": "c"}]}), encoding="utf-8")
        events = lg.run(self.root, lg.synthetic_events(self.root))
        self.assertEqual(events[-1]["payload"]["tickets_en_cola"], 3)


# ---------------------------------------------------------------------------
# Evidencias
# ---------------------------------------------------------------------------


class EvidenceTests(RepoCase):
    def classify(self, text: str, mode: str = "fijada") -> str:
        status, _detail = lg.classify_evidence(
            self.root, text, manifest=lg.load_manifest(self.root), mode=mode
        )
        return status

    def test_una_fuente_fijada_verifica(self) -> None:
        self.assertEqual(self.classify(SOURCE_REL), "ok")
        self.assertEqual(self.classify(f"{SOURCE_REL}#art-24"), "ok")

    def test_una_ruta_que_no_existe_se_distingue(self) -> None:
        self.assertEqual(self.classify("sources/no-existe/doc.md"), "ruta_ausente")

    def test_una_fuente_sin_fijar_no_vale_como_evidencia(self) -> None:
        stray = self.root / "sources" / "suelta" / "doc.md"
        stray.parent.mkdir(parents=True)
        stray.write_text("# no fijada\n", encoding="utf-8")
        self.assertEqual(self.classify("sources/suelta/doc.md"), "fuente_no_fijada")

    def test_el_commit_se_comprueba_contra_el_manifest(self) -> None:
        self.assertEqual(self.classify(f"commit:{COMMIT}"), "ok")
        self.assertEqual(self.classify(f"commit:{SUELTO_COMMIT}"), "commit_no_fijado")
        self.assertEqual(self.classify("commit:no-es-un-sha"), "commit_invalido")

    def test_boe_y_huella(self) -> None:
        self.assertEqual(self.classify(f"boe:{BOE_ID}"), "ok")
        self.assertEqual(self.classify("boe:BOE-A-1999-00001"), "boe_no_fijado")
        self.assertEqual(self.classify(f"sha256:{SHA256}"), "ok")
        self.assertEqual(self.classify(f"sha256:{SUELTA_SHA256}"), "sha256_no_fijado")

    def test_la_prosa_detras_de_la_ruta_no_rompe_la_evidencia(self) -> None:
        self.assertEqual(self.classify(f"{ADR_REL}:3 sección «Tests (Coder)»"), "ok")
        self.assertEqual(self.classify(f"{SOURCE_REL}:12 con efectos 2027"), "ok")
        self.assertEqual(self.classify("x" * 5000), "sin_esquema")

    def test_las_rutas_del_repo_se_comprueban(self) -> None:
        self.assertEqual(self.classify(ADR_REL), "ok")
        self.assertEqual(self.classify(f"{ADR_REL}:42"), "ok")
        self.assertEqual(self.classify("docs/ADR/999-no-existe.md"), "ruta_ausente")

    def test_la_prosa_no_es_evidencia(self) -> None:
        self.assertEqual(self.classify("lo dijo el BOE en septiembre"), "sin_esquema")
        self.assertEqual(self.classify("https://www.boe.es/x"), "sin_esquema")

    def test_el_modo_estructural_no_finge_verificacion(self) -> None:
        self.assertEqual(self.classify(SOURCE_REL, mode="estructural"), "forma_ok")
        self.assertEqual(self.classify("sources/no-existe/doc.md", mode="estructural"), "forma_ok")
        self.assertEqual(self.classify("lo dijo el BOE", mode="estructural"), "sin_esquema")

    def test_un_modo_desconocido_es_un_error(self) -> None:
        with self.assertRaises(ValueError):
            lg.classify_evidence(self.root, SOURCE_REL, mode="inventado")

    def test_el_informe_marca_los_eventos_con_pendiente(self) -> None:
        events = [
            canonical_event(),
            canonical_event(article="art-25", evidence=["sources/inventada.md"]),
            canonical_event(article="art-26", evidence=[]),
        ]
        validation = lg.validate_evidence(self.root, events)
        self.assertEqual(validation["modo"], "fijada")
        self.assertTrue(validation["manifest"])
        self.assertEqual(validation["totales"]["ok"], 2)
        self.assertEqual(validation["totales"]["ruta_ausente"], 1)
        self.assertEqual(validation["eventos_con_pendiente"], [1])
        self.assertEqual(validation["eventos_sin_evidencia"], [2])
        self.assertFalse(validation["ok"])
        self.assertFalse(lg.evidence_ok(validation, 1))
        self.assertTrue(lg.evidence_ok(validation, 0))

    def test_el_conjunto_de_pendientes_se_consulta_una_vez(self) -> None:
        events = [canonical_event(), canonical_event(evidence=["fuera/de/sitio.md"])]
        validation = lg.validate_evidence(self.root, events)
        self.assertEqual(lg.pending_events(validation), {1})
        self.assertFalse(lg.evidence_ok(validation, 1))
        self.assertTrue(lg.evidence_ok(validation, 0))

    def test_un_evento_limpio_deja_la_validacion_en_verde(self) -> None:
        validation = lg.validate_evidence(self.root, [canonical_event()])
        self.assertTrue(validation["ok"])
        self.assertEqual(validation["findings"], [])

    def test_la_cli_de_evidencia_sale_uno_con_hallazgos(self) -> None:
        path = self.root / "eventos.json"
        path.write_text(json.dumps([canonical_event(evidence=["texto libre"])]), encoding="utf-8")
        code, out, _err = self.run_main(["evidence", "--events", str(path), "--json"])
        self.assertEqual(code, lg.EXIT_FALLO)
        payload = json.loads(out)
        self.assertEqual(payload["totales"]["sin_esquema"], 1)

    def test_sin_manifest_la_ruta_no_se_da_por_fijada(self) -> None:
        (self.root / "sources" / "MANIFEST.json").unlink()
        self.assertEqual(self.classify(SOURCE_REL), "fuente_no_fijada")


# ---------------------------------------------------------------------------
# Informe: cobertura e impacto
# ---------------------------------------------------------------------------


class ReportTests(RepoCase):
    def test_el_impacto_agrupa_por_norma_precepto_y_ejercicio(self) -> None:
        events = [
            canonical_event(kind="monitor", article="art-24", tax_year=2026),
            canonical_event(kind="grafo", article="art-24", tax_year=2026, review_required=True),
            canonical_event(kind="grafo", article="art-25", tax_year=2027),
        ]
        rows = lg.impact_rows(events)
        self.assertEqual(
            [(row["boe_id"], row["article"], row["tax_year"]) for row in rows],
            [(BOE_ID, "art-24", 2026), (BOE_ID, "art-25", 2027)],
        )
        self.assertEqual(rows[0]["kinds"], ["grafo", "monitor"])
        self.assertEqual(rows[0]["eventos"], 2)
        self.assertTrue(rows[0]["review_required"])
        self.assertFalse(rows[1]["review_required"])

    def test_el_impacto_arrastra_la_evidencia_pendiente(self) -> None:
        events = [
            canonical_event(kind="grafo", evidence=["sources/inventada.md"]),
            canonical_event(kind="grafo", article="art-25", evidence=[SOURCE_REL]),
        ]
        validation = lg.validate_evidence(self.root, events)
        rows = lg.impact_rows(events, validation)
        self.assertFalse(rows[0]["evidencia_ok"])
        self.assertTrue(rows[1]["evidencia_ok"])

    def test_la_cobertura_dice_que_aporta_cada_etapa(self) -> None:
        events = [
            canonical_event(kind="monitor"),
            canonical_event(kind="grafo", article="art-24", review_required=True),
        ]
        rows = lg.coverage_rows(events, lg.KINDS)
        self.assertEqual([row["kind"] for row in rows], list(lg.KINDS))
        monitor = rows[0]
        self.assertEqual(monitor["eventos"], 1)
        self.assertEqual(monitor["normas"], 1)
        self.assertEqual(monitor["preceptos"], 1)
        grafo = rows[2]
        self.assertEqual(grafo["revision"], 1)

    def test_la_cobertura_incorpora_el_contrato_si_se_le_pasa(self) -> None:
        self.repo.write_all()
        checks = [lg.check_kind(self.root, self.repo.scripts, kind, probe=False) for kind in lg.KINDS]
        rows = lg.coverage_rows([canonical_event()], lg.KINDS, checks)
        self.assertTrue(all(row["modulo"] and row["contrato_ok"] for row in rows))

    def test_el_informe_markdown_tiene_las_secciones(self) -> None:
        self.repo.write_all()
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root), synthetic=True)
        text = lg.render_markdown(report)
        for expected in (
            "# Integración LG19",
            "## 1. Etapas",
            "## 2. Impacto posible",
            "## 3. Cobertura por etapa",
            "## 4. Evidencias",
            "## 5. Cola temporal",
            "Ejecución sintética",
            "`ticket-000.json`",
        ):
            self.assertIn(expected, text)

    def test_el_informe_declara_los_pendientes(self) -> None:
        self.repo.write_stub("monitor")
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        text = lg.render_markdown(report)
        self.assertIn("Pendientes", text)
        self.assertIn("`grafo`", text)

    def test_el_informe_no_arrastra_todos_los_eventos_al_json(self) -> None:
        events = [canonical_event(article=f"art-{index}") for index in range(10)]
        report = lg.build_report(
            self.root,
            events,
            stages=[],
            pendientes=[],
            queue_dir=self.root / "_target" / "cola",
            synthetic=False,
            evidence_validation=lg.validate_evidence(self.root, events),
            kinds=lg.KINDS,
            failed=False,
        )
        self.assertEqual(report["eventos_totales"], 10)
        self.assertFalse(report["eventos_truncados"])
        trimmed = lg.limit_events(report, 4)
        self.assertEqual(len(trimmed["eventos"]), 4)
        self.assertEqual(trimmed["eventos_totales"], 10)
        self.assertEqual(trimmed["eventos_incluidos"], 4)
        self.assertTrue(trimmed["eventos_truncados"])
        # Las cifras no cambian al recortar la lista publicada.
        self.assertEqual(trimmed["resumen"], report["resumen"])
        self.assertEqual(lg.limit_events(report, 0), report)
        self.assertEqual(lg.limit_events(report, 50)["eventos_totales"], 10)

    def test_el_reporte_reutiliza_un_informe_guardado(self) -> None:
        self.repo.write_all()
        report = lg.run_pipeline(self.root, lg.synthetic_events(self.root))
        path = self.root / "informe.json"
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        code, out, _err = self.run_main(["report", "--report", str(path), "--json"])
        self.assertEqual(code, lg.EXIT_OK)
        payload = json.loads(out)
        self.assertEqual(payload["estado"], "completo")
        self.assertTrue(payload["impacto"])

    def test_el_reporte_tambien_lee_eventos_sueltos(self) -> None:
        path = self.root / "eventos.json"
        path.write_text(json.dumps([canonical_event()]), encoding="utf-8")
        code, out, _err = self.run_main(["report", "--events", str(path), "--json"])
        self.assertEqual(code, lg.EXIT_OK)
        payload = json.loads(out)
        self.assertEqual(payload["resumen"]["eventos"], 1)
        self.assertEqual(payload["resumen"]["reforma"], 1)

    def test_el_reporte_no_acepta_cualquier_json(self) -> None:
        path = self.root / "otra-cosa.json"
        path.write_text(json.dumps({"hola": 1}), encoding="utf-8")
        code, _out, err = self.run_main(["report", "--report", str(path)])
        self.assertEqual(code, lg.EXIT_USO)
        self.assertIn("no parece un informe", err)

    def test_un_fichero_de_eventos_invalido_no_se_traga(self) -> None:
        path = self.root / "roto.json"
        path.write_text("{no es json", encoding="utf-8")
        code, _out, err = self.run_main(["evidence", "--events", str(path)])
        self.assertEqual(code, lg.EXIT_USO)
        self.assertIn("JSON inválido", err)


# ---------------------------------------------------------------------------
# Simulación offline
# ---------------------------------------------------------------------------


class SimulationTests(RepoCase):
    def test_las_semillas_son_deterministas_y_sinteticas(self) -> None:
        first = lg.synthetic_events(self.root, tax_year=2026)
        second = lg.synthetic_events(self.root, tax_year=2026)
        self.assertEqual(first, second)
        self.assertTrue(all(event["payload"]["sintetico"] for event in first))
        self.assertTrue(all(event["kind"] == "monitor" for event in first))
        self.assertEqual(lg.validate_events(first), [])

    def test_las_semillas_apuntan_al_corpus_fijado(self) -> None:
        seeds = lg.synthetic_events(self.root)
        self.assertIn(f"{SOURCE_REL}#art-24", seeds[0]["evidence"])
        self.assertEqual(seeds[0]["source_commit"], COMMIT)
        validation = lg.validate_evidence(self.root, seeds)
        self.assertTrue(validation["ok"], validation["findings"])

    def test_la_simulacion_no_depende_de_la_red(self) -> None:
        source = Path(lg.__file__).read_text(encoding="utf-8")
        self.assertEqual(lg.network_imports(source), [])
        self.assertNotIn("urllib.request", source)


if __name__ == "__main__":
    unittest.main()
