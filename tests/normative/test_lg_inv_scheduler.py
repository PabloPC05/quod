"""Tests de `scripts/lg_inv_scheduler.py` (INV19 10/12: scheduler de unidades).

Se ejecutan sin red, sin Catala y **sin lanzar agentes**: el repo de juguete (`sources/` con su
`MANIFEST.json`, un módulo y su test) se construye en un directorio temporal y el despacho se
ejercita con un ejecutor falso que solo apunta el `argv`. La cola viva del scheduler no se lee ni se
escribe en ningún test: la cola es siempre la propia (`_target/lg_inv_scheduler/`) de la raíz
temporal.

Lo que estos tests fijan:

1. **El contrato del evento**: sobre de ocho claves del formato LG19, `kind` `inv_scheduler`,
   identificador **completo** de INV19 (`art-684-2` no se degrada), `payload.source_id`,
   `payload.unit_path` y `null` cuando falta el dato; más la CLI y sus códigos de salida.
2. **La adaptación a la interfaz real del scheduler**: las tareas son `scheduler.Task` válidas
   (`task_problems` en vacío), el Planner nace `READY` en sandbox y la ejecución nace `BLOCKED`.
3. **Los prerrequisitos**: fuente, unidad hoja, evidencia literal, spec congelada, aprobación,
   vigencia, cierre de revisión, destino y tests, con su estado y su evidencia.
4. **Los bloqueos de revisión**: una duda con `needs_adr` en el cierre del auditor bloquea la
   ejecución.
5. **La deduplicación**: el mismo evento dos veces no duplica tareas; un commit nuevo sí crea
   trabajo nuevo; dos versiones de la misma unidad en el mismo lote se bloquean.
6. **`find_ticket` de los tickets `INV19-…`**: sin el contexto del módulo el scheduler no los
   resuelve; con él, `build_prompt` emite el prompt real del Coder.
7. **El despacho hasta el comando de T3**: con ejecutor falso se captura el `t3 thread start …`
   exacto, no se lanza ningún agente y no se escribe nada.
"""

from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import lg_inv_scheduler as inv  # noqa: E402
import run_wave2_queue as rq  # noqa: E402
import wave2c_scheduler as scheduler  # noqa: E402

BOE = "BOE-A-2006-20764"
BOE_CAT = "BOE-A-2024-6951"
SOURCE = "LIRPF_35_2006"
SOURCE_CAT = "CCAA_CATALUNA"
COMMIT = "a" * 40
COMMIT_B = "b" * 40
COMMIT_C = "e" * 40
SHA_TEXT = "c" * 64
SCRIPT = REPO / "scripts" / "lg_inv_scheduler.py"

CONTRACT_KEYS = {
    "kind",
    "boe_id",
    "article",
    "tax_year",
    "source_commit",
    "evidence",
    "review_required",
    "payload",
}

META = (
    "declaration scope PruebaUnit:\n"
    "  # Art. 24: rendimiento en caso de parentesco.\n"
    "  input base content money\n"
    "  output total content money"
)
META_SHA = hashlib.sha256(META.encode("utf-8")).hexdigest()

SOURCE_MD = """---
title: "Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas"
identifier: "BOE-A-2006-20764"
publication_date: "2006-11-29"
last_updated: "2026-11-25"
status: "in_force"
---

# Ley 35/2006

###### Artículo 24. Rendimiento en caso de parentesco.

1. El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.

###### Artículo 684-2. Escala autonómica.

Texto del artículo compuesto.
"""

SOURCE_CAT_MD = """---
title: "Llei 5/2020, de mesures fiscals"
identifier: "BOE-A-2024-6951"
publication_date: "2024-04-01"
last_updated: "2026-11-25"
status: "in_force"
---

# Llei 5/2020

###### Artículo 684-2. Escala autonómica.

1. La escala autonómica se aplica sobre la base liquidable general.
"""


def build_root(base: Path) -> Path:
    """Repo de juguete con la forma de los reales: manifiesto, fuentes y un módulo con su test."""
    root = Path(base)
    (root / "sources").mkdir(parents=True)
    (root / "sources" / "lirpf.md").write_text(SOURCE_MD, encoding="utf-8")
    (root / "sources" / "catalana.md").write_text(SOURCE_CAT_MD, encoding="utf-8")
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps(
            {
                "norms": [
                    {
                        "id": SOURCE,
                        "boe_id": BOE,
                        "tax_year": 2026,
                        "commit": COMMIT,
                        "sha256": SHA_TEXT,
                        "local_path": "sources/lirpf.md",
                    },
                    {
                        "id": f"{SOURCE}_PRE2027_A",
                        "boe_id": BOE,
                        "tax_year": 2026,
                        "commit": COMMIT_C,
                        "sha256": "e" * 64,
                        "local_path": "sources/lirpf.md",
                        "snapshot_of": SOURCE,
                    },
                    {
                        "id": SOURCE_CAT,
                        "boe_id": BOE_CAT,
                        "tax_year": 2026,
                        "commit": COMMIT_B,
                        "sha256": "d" * 64,
                        "local_path": "sources/catalana.md",
                    },
                ]
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (root / "src" / "lirpf").mkdir(parents=True)
    (root / "src" / "lirpf" / "mod.catala_en.md").write_text(
        "> Module Mod\n\n```catala\nscope Mod:\n  # Art. 24.\n  definition x equals 1\n```\n",
        encoding="utf-8",
    )
    (root / "src" / "lirpf" / "tests").mkdir(parents=True)
    (root / "src" / "lirpf" / "tests" / "test_mod.catala_en.md").write_text(
        "> Module TestMod\n\n```catala\nscope TestMod:\n  # Art. 24.\n  definition x equals 1\n```\n",
        encoding="utf-8",
    )
    return root


def unidad(
    *,
    article: str = "art-24",
    unit_path: list[str] | None = None,
    unidad_id: str | None = None,
    source_id: str = SOURCE,
    boe_id: str = BOE,
    commit: str = COMMIT,
    tax_year: object = 2026,
    evidence: list[str] | None = None,
    review: bool = True,
    payload: dict | None = None,
) -> dict:
    """Evento de unidad del inventario INV19 (`inv_inventario`)."""
    ruta = list(unit_path if unit_path is not None else ["1"])
    body = {
        "source_id": source_id,
        "unit_path": ruta,
        "unidad_id": unidad_id or inv.unidad_id(article, ruta),
        "cuenta": True,
        "version": {"commit": commit, "sha256": SHA_TEXT, "tax_year": 2026},
        "targets": ["src/lirpf/mod.catala_en.md"],
        "tests": ["src/lirpf/tests/test_mod.catala_en.md"],
    }
    body.update(payload or {})
    return {
        "kind": "inv_inventario",
        "boe_id": boe_id,
        "article": article,
        "tax_year": tax_year,
        "source_commit": commit,
        "evidence": evidence
        if evidence is not None
        else [f"sources/lirpf.md#art-24", f"commit:{commit}"],
        "review_required": review,
        "payload": body,
    }


def spec_event(
    *,
    article: str = "art-24",
    unit_path: list[str] | None = None,
    estado: str = "borrador",
    congelada: bool = True,
    metadata: str = META,
    metadata_sha: str | None = None,
    aprobado: bool = False,
    needs_adr: bool = False,
    target_file: str = "src/lirpf/mod.catala_en.md",
    test_file: str = "src/lirpf/tests/test_mod.catala_en.md",
    source_id: str = SOURCE,
    boe_id: str = BOE,
) -> dict:
    """Evento de borrador de spec de la unidad (`inv_spec`), con su spec congelada."""
    ruta = list(unit_path if unit_path is not None else ["1"])
    sha = metadata_sha if metadata_sha is not None else hashlib.sha256(metadata.encode()).hexdigest()
    freeze = {
        "ticket": {
            "estado": "congelada" if congelada else "ausente",
            "verificada": bool(congelada),
            "catala_metadata_sha256": sha if congelada else None,
            "bloques": [{"scope": "PruebaUnit", "texto": metadata}],
        }
    }
    return {
        "kind": "inv_spec",
        "boe_id": boe_id,
        "article": article,
        "tax_year": 2026,
        "source_commit": COMMIT,
        "evidence": [f"sources/lirpf.md#art-24"],
        "review_required": True,
        "payload": {
            "source_id": source_id,
            "unit_path": ruta,
            "rule_id": f"{source_id}#{inv.unidad_id(article, ruta)}",
            "estado": estado,
            "aprobado": aprobado,
            "needs_adr": needs_adr,
            "ticket": {
                "id": "W1-04",
                "titulo": "Rendimiento en caso de parentesco",
                "modulo": "Mod",
                "target_file": target_file,
                "test_file": test_file,
                "oracle_test_file": "src/lirpf/tests/test_mod_oracle.catala_en.md",
                "scopes": ["PruebaUnit"],
            },
            "freeze": freeze,
            "limites": [{"valor": "$10,000.00", "threshold_articles": ["art. 24"]}],
            "edge_classes": {"declaradas": ["negative_money"]},
        },
    }


def vigencia_event(estado: str = "resuelto", bloqueos: list[dict] | None = None) -> dict:
    return {
        "kind": "inv_vigencia",
        "boe_id": BOE,
        "article": "art-24",
        "tax_year": 2026,
        "source_commit": COMMIT,
        "evidence": ["sources/lirpf.md#art-24"],
        "review_required": estado != "resuelto",
        "payload": {
            "source_id": SOURCE,
            "unit_path": ["1"],
            "estado": estado,
            "bloqueos": list(bloqueos or []),
        },
    }


def accion(item: dict) -> str:
    return str((item.get("payload") or {}).get("accion"))


def tareas_de(salidas: list[dict]) -> list[dict]:
    return [
        (item.get("payload") or {}).get("tarea")
        for item in salidas
        if accion(item) == "tarea"
    ]


def por_id(salidas: list[dict]) -> dict[str, dict]:
    return {tarea["id"]: tarea for tarea in tareas_de(salidas)}


class ContratoDelEvento(unittest.TestCase):
    """El sobre y la unidad: nada se inventa y el identificador completo se conserva."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_sobre_de_ocho_claves_y_kind_propio(self) -> None:
        salidas = inv.run(self.root, [unidad()])
        self.assertTrue(salidas)
        for salida in salidas:
            self.assertEqual(set(salida), CONTRACT_KEYS)
            self.assertEqual(salida["kind"], "inv_scheduler")
            self.assertEqual(salida["article"], "art-24")
            self.assertEqual(salida["boe_id"], BOE)
            self.assertEqual(salida["tax_year"], 2026)
            self.assertEqual(salida["source_commit"], COMMIT)

    def test_payload_con_source_id_y_unit_path(self) -> None:
        salidas = inv.run(self.root, [unidad(unit_path=["1", "b"])])
        payload = salidas[0]["payload"]
        self.assertEqual(payload["source_id"], SOURCE)
        self.assertEqual(payload["unit_path"], ["1", "b"])
        self.assertEqual(payload["unidad_id"], "art-24.1.b")
        self.assertEqual(payload["rule_id"], f"{SOURCE}#art-24.1.b")
        self.assertEqual(payload["ticket"], "INV19-LIRPF_35_2006-art-24.1.b-2026")

    def test_identificador_compuesto_no_se_degrada(self) -> None:
        evento = unidad(
            article="art-684-2",
            unit_path=[],
            source_id=SOURCE_CAT,
            boe_id=BOE_CAT,
            commit=COMMIT_B,
        )
        evento["payload"]["targets"] = ["src/ccaa/cat/2026/escala.catala_en.md"]
        (self.root / "src" / "ccaa" / "cat" / "2026").mkdir(parents=True)
        (self.root / "src" / "ccaa" / "cat" / "2026" / "escala.catala_en.md").write_text(
            "> Module Escala\n", encoding="utf-8"
        )
        salidas = inv.run(self.root, [evento])
        self.assertEqual(salidas[0]["article"], "art-684-2")
        self.assertEqual(salidas[0]["payload"]["unidad_id"], "art-684-2")
        ticket = por_id(salidas)
        self.assertIn("INV19-CCAA_CATALUNA-art-684-2-2026:planner:", " ".join(ticket))

    def test_instantanea_declarada_en_el_evento(self) -> None:
        """La unidad puede citar su instantánea (`pre2027`); no es una fuente divergente."""
        evento = unidad(
            unit_path=[],
            payload={"source_id": f"{SOURCE}_PRE2027_A", "unit_path": [], "unidad_id": "art-24"},
        )
        evento["source_commit"] = COMMIT_C
        evento["evidence"] = ["sources/lirpf.md#art-24", f"commit:{COMMIT_C}"]
        salidas = inv.run(self.root, [evento])
        self.assertEqual(accion(salidas[0]), "tarea", salidas[0])
        self.assertEqual(salidas[0]["payload"]["source_id"], f"{SOURCE}_PRE2027_A")
        self.assertEqual(salidas[0]["source_commit"], COMMIT_C)

    def test_tax_year_admite_cadena_y_se_normaliza(self) -> None:
        salidas = inv.run(self.root, [unidad(tax_year="2026")])
        self.assertEqual(salidas[0]["tax_year"], 2026)

    def test_evento_suelto_y_sin_mutar_la_entrada(self) -> None:
        eventos = [unidad(), spec_event()]
        copia = copy.deepcopy(eventos)
        inv.run(self.root, eventos)
        self.assertEqual(eventos, copia)

    def test_unit_path_profundo(self) -> None:
        salidas = inv.run(self.root, [unidad(unit_path=["1", "b", "2", "x"], unidad_id="art-24")])
        self.assertEqual(accion(salidas[0]), "bloqueo")
        motivos = " ".join(salidas[0]["payload"]["motivos"])
        self.assertIn("unit_path_demasiado_profundo", motivos)


class NormalizacionDeLaUnidad(unittest.TestCase):
    def test_rutas_validas(self) -> None:
        self.assertEqual(inv.normalise_unit_path([]), ([], ""))
        self.assertEqual(inv.normalise_unit_path(None), ([], ""))
        self.assertEqual(inv.normalise_unit_path(["1"]), (["1"], ""))
        self.assertEqual(inv.normalise_unit_path(["1", "b"]), (["1", "b"], ""))
        self.assertEqual(inv.normalise_unit_path(["2", "a", "1"]), (["2", "a", "1"], ""))

    def test_rutas_invalidas(self) -> None:
        for ruta in (["a"], [1], ["1", "2"], ["1", "b", "x"], ["1", ""]):
            normalizada, motivo = inv.normalise_unit_path(ruta)
            self.assertIsNone(normalizada, ruta)
            self.assertTrue(motivo)

    def test_cita_legible(self) -> None:
        ident = inv._identificador("art-684-2") or {}
        self.assertEqual(inv.cita_de(ident, ["2"]), "art. 684-2.2")
        ident = inv._identificador("da-61") or {}
        self.assertEqual(inv.cita_de(ident, []), "DA 61.ª")


class ValidacionYBloqueos(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _motivos(self, evento: dict) -> str:
        salidas = inv.run(self.root, [evento])
        self.assertEqual(accion(salidas[0]), "bloqueo", salidas[0])
        return " ".join(salidas[0]["payload"]["motivos"])

    def test_sin_evidencia(self) -> None:
        self.assertIn("sin_evidencia", self._motivos(unidad(evidence=[])))

    def test_fuente_no_fijada(self) -> None:
        self.assertIn("fuente_no_fijada", self._motivos(unidad(boe_id="BOE-A-2099-9999")))

    def test_commit_no_fijado(self) -> None:
        self.assertIn("commit_no_fijado", self._motivos(unidad(commit="f" * 40)))

    def test_fuente_divergente(self) -> None:
        evento = unidad()
        evento["payload"]["source_id"] = "OTRA_NORMA"
        self.assertIn("fuente_divergente", self._motivos(evento))

    def test_articulo_no_interpretable(self) -> None:
        evento = unidad()
        evento["article"] = "art. 24"
        self.assertIn("articulo_no_interpretable", self._motivos(evento))

    def test_tax_year_divergente(self) -> None:
        self.assertIn("tax_year_divergente", self._motivos(unidad(tax_year=2019)))

    def test_unit_path_no_interpretable(self) -> None:
        self.assertIn("unit_path_no_interpretable", self._motivos(unidad(unit_path=["a"])))

    def test_unidad_incoherente(self) -> None:
        self.assertIn("unidad_incoherente", self._motivos(unidad(unit_path=["1"], unidad_id="art-24.2")))

    def test_unidad_contenedora_y_retirada(self) -> None:
        self.assertIn("unidad_no_cuenta", self._motivos(unidad(payload={"cuenta": False})))
        self.assertIn("unidad_retirada", self._motivos(unidad(payload={"estado": "retirado"})))

    def test_ruta_no_valida_y_fuera_del_repo(self) -> None:
        self.assertIn("ruta_no_valida", self._motivos(unidad(payload={"targets": ["../fuera.py"]})))
        self.assertIn(
            "lo regenera el merge_worker",
            self._motivos(unidad(payload={"targets": ["docs/COVERAGE.md"]})),
        )

    def test_url_no_oficial(self) -> None:
        evento = unidad()
        evento["evidence"] = ["sources/lirpf.md#art-24", "https://ejemplo.com/boe"]
        self.assertIn("fuente_no_oficial", self._motivos(evento))

    def test_dependencia_sin_forma(self) -> None:
        self.assertIn(
            "dependencia_invalida",
            self._motivos(unidad(payload={"depends_on": ["no-es-una-clave"]})),
        )

    def test_sin_manifest(self) -> None:
        (self.root / "sources" / "MANIFEST.json").unlink()
        self.assertIn("sin_manifest", self._motivos(unidad()))

    def test_conflicto_de_versiones_en_el_lote(self) -> None:
        primera = unidad()
        segunda = unidad(payload={"version": {"commit": COMMIT, "sha256": "f" * 64, "tax_year": 2026}})
        salidas = inv.run(self.root, [primera, segunda])
        self.assertEqual([accion(item) for item in salidas], ["bloqueo", "bloqueo"])
        self.assertIn("unidad_en_conflicto", " ".join(salidas[0]["payload"]["motivos"]))


class IdentificadorCalificadoYBloqueos(unittest.TestCase):
    """`fuente#art-24.1.a`: el extractor identifica la unidad con el precepto y su ruta pegada.

    El productor tiene que separar lo derivable —precepto y ruta— sin inventar artículos, y un
    bloqueo no puede publicar `payload.unit_path` sin `article`: el integrador lo rechaza con
    `unidad_sin_articulo` y, sin la referencia original, no se sabría qué unidad se bloqueó.
    """

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_identificador_calificado_con_su_fuente(self) -> None:
        ident = inv._identificador("LIRPF_35_2006#art-24") or {}
        self.assertEqual(ident["identifier"], "art-24")
        self.assertEqual(ident["unit_path"], [])
        self.assertEqual(ident["raw"], "LIRPF_35_2006#art-24")

    def test_identificador_con_la_ruta_pegada(self) -> None:
        ident = inv._identificador("LIRPF_35_2006#art-24.1.a") or {}
        self.assertEqual((ident["identifier"], ident["unit_path"]), ("art-24", ["1", "a"]))
        ident = inv._identificador("art-684-2.5") or {}
        self.assertEqual((ident["identifier"], ident["unit_path"]), ("art-684-2", ["5"]))
        ident = inv._identificador("da-61") or {}
        self.assertEqual((ident["identifier"], ident["unit_path"]), ("da-61", []))

    def test_identificador_que_no_casa_no_se_inventa(self) -> None:
        for texto in ("art. 24", "LIRPF_35_2006#art-", "", None, 24):
            self.assertIsNone(inv._identificador(texto), texto)

    def test_una_ruta_pegada_fuera_de_grano_se_bloquea(self) -> None:
        evento = unidad(article="art-24.a.1.x", payload={"unit_path": [], "unidad_id": ""})
        salida = inv.run(self.root, [evento])[0]
        self.assertEqual(accion(salida), "bloqueo")
        self.assertIn("identificador_no_interpretable", " ".join(salida["payload"]["motivos"]))

    def test_la_unidad_con_ruta_pegada_planifica_sin_bloquearse(self) -> None:
        evento = unidad(
            article="LIRPF_35_2006#art-24.1",
            payload={"unit_path": [], "unidad_id": "art-24.1"},
        )
        salidas = inv.run(self.root, [evento, spec_event()])
        self.assertNotEqual([accion(item) for item in salidas], ["bloqueo"], salidas)
        self.assertIn("tarea", {accion(item) for item in salidas})

    def test_la_ruta_pegada_y_el_sobre_tienen_que_coincidir(self) -> None:
        evento = unidad(
            article="LIRPF_35_2006#art-24.1",
            payload={"unit_path": ["2"], "unidad_id": "art-24.2"},
        )
        salidas = inv.run(self.root, [evento])
        self.assertEqual(accion(salidas[0]), "bloqueo")
        self.assertIn("unidad_incoherente", " ".join(salidas[0]["payload"]["motivos"]))

    def test_un_bloqueo_no_publica_ruta_sin_precepto(self) -> None:
        evento = unidad()
        evento["article"] = "art. 24"
        salida = inv.run(self.root, [evento])[0]
        self.assertEqual(accion(salida), "bloqueo")
        self.assertIsNone(salida["article"])
        self.assertEqual(salida["payload"]["unit_path"], [])
        self.assertEqual(salida["payload"]["unidad_original"], "art. 24")
        self.assertTrue(salida["payload"]["motivos"])

    def test_un_bloqueo_con_precepto_conocido_conserva_la_ruta(self) -> None:
        """Un bloqueo de una unidad que sí se entiende mantiene su ruta y su precepto."""
        salida = inv.run(self.root, [unidad(evidence=[])])[0]
        self.assertEqual(accion(salida), "bloqueo")
        self.assertEqual(salida["article"], "art-24")
        self.assertEqual(salida["payload"]["unit_path"], ["1"])

    def test_ninguna_salida_lleva_ruta_sin_precepto(self) -> None:
        eventos = [unidad(), spec_event(), unidad(article="art. 24"), unidad(evidence=[])]
        for salida in inv.run(self.root, eventos):
            with self.subTest(evento=salida["payload"].get("accion")):
                if salida["payload"].get("unit_path"):
                    self.assertIsNotNone(salida.get("article"), salida)


class PlanDeTareas(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_planner_ready_y_ejecucion_bloqueada(self) -> None:
        salidas = inv.run(self.root, [unidad(), spec_event()])
        tareas = por_id(salidas)
        planner = tareas["INV19-LIRPF_35_2006-art-24.1-2026:planner:" + next(
            item["payload"]["version"] for item in salidas
        )]
        self.assertEqual(planner["state"], "READY")
        self.assertEqual(planner["files_owned"], [])
        self.assertEqual(planner["phase"], "F0")
        for tarea in tareas.values():
            if tarea["role"] != "planner":
                self.assertEqual(tarea["state"], "BLOCKED", tarea["id"])
            self.assertEqual(tarea["feedback"], "")
            self.assertTrue(tarea["brief"])

    def test_revision_aparte_y_sin_tocar_codigo(self) -> None:
        tareas = por_id(inv.run(self.root, [unidad(), spec_event()]))
        auditor = [t for t in tareas.values() if t["role"] == "auditor"][0]
        coder = [t for t in tareas.values() if t["role"] == "coder"][0]
        self.assertTrue(auditor["files_owned"][0].endswith("__auditor.json"))
        self.assertIn("src/lirpf/mod.catala_en.md", coder["files_owned"])
        self.assertIn(auditor["id"], coder["depends_on"])
        self.assertTrue(all("__auditor.json" not in path for path in coder["files_owned"]))

    def test_regresion_solo_con_tests(self) -> None:
        con_tests = por_id(inv.run(self.root, [unidad(), spec_event()]))
        self.assertIn("fuzz", {t["role"] for t in con_tests.values()})
        sin_tests = unidad(payload={"tests": []})
        sin = por_id(inv.run(self.root, [sin_tests, spec_event()]))
        self.assertNotIn("fuzz", {t["role"] for t in sin.values()})

    def test_sin_destino_no_crea_correccion(self) -> None:
        evento = unidad(payload={"targets": [], "tests": []})
        salidas = inv.run(self.root, [evento])
        roles = {t["role"] for t in tareas_de(salidas) if t}
        self.assertEqual(roles, {"planner", "auditor"})
        payload = salidas[0]["payload"]
        self.assertIn(inv.FILTRO_CORRECCION_SIN_DESTINO, payload["filtros"])
        self.assertEqual(payload["motivo_revision"], "sin_destino_ejecutable")

    def test_tareas_validas_para_el_motor(self) -> None:
        salidas = inv.run(self.root, [unidad(), spec_event()])
        for data in tareas_de(salidas):
            tarea = scheduler.Task.from_dict(data)
            self.assertEqual(scheduler.task_problems(tarea), [], tarea.id)
            self.assertIn(tarea.role, scheduler.ROLES)
            self.assertIn(tarea.phase, scheduler.PHASES)

    def test_dependencias_de_evidencia(self) -> None:
        otra = unidad(unit_path=[], unidad_id="art-24", payload={"targets": [], "tests": []})
        primera = unidad(unit_path=["1"], payload={"depends_on": [f"{SOURCE}#art-24"]})
        salidas = inv.run(self.root, [otra, primera])
        coder = [
            data
            for data in tareas_de(salidas)
            if data and data["role"] == "coder" and "art-24.1" in data["ticket"]
        ][0]
        self.assertTrue(any("art-24-2026:coder" in dep for dep in coder["depends_on"]))

    def test_dependencia_sin_tarea_no_se_inventa(self) -> None:
        evento = unidad(payload={"depends_on": [f"{SOURCE}#art-99"]})
        salidas = inv.run(self.root, [evento])
        payload = salidas[0]["payload"]
        self.assertIn(f"{SOURCE}#art-99", payload["dependencias_sin_tarea"])
        for data in tareas_de(salidas):
            self.assertFalse(any("art-99" in dep for dep in data["depends_on"]))


class PrerrequisitosYRevision(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _items(self, eventos: list[dict]) -> dict[str, dict]:
        salidas = inv.run(self.root, eventos)
        items = {}
        for item in salidas:
            for requisito in item["payload"].get("prerrequisitos") or []:
                items[requisito["id"]] = requisito
        return items

    def test_estados_completos_y_evidencia(self) -> None:
        items = self._items([unidad(), spec_event()])
        esperados = {
            "fuente_fijada",
            "unidad_hoja",
            "evidencia_literal",
            "spec_congelada",
            "spec_aprobada",
            "vigencia_resuelta",
            "cierre_de_revision",
            "destino_ejecutable",
            "tests_de_regresion",
        }
        self.assertEqual(set(items), esperados)
        self.assertEqual(items["fuente_fijada"]["estado"], inv.CUMPLE)
        self.assertEqual(items["spec_congelada"]["estado"], inv.CUMPLE)
        self.assertEqual(items["spec_aprobada"]["estado"], inv.PENDIENTE)
        self.assertTrue(items["evidencia_literal"]["evidencia"].startswith("sources/"))

    def test_spec_no_arrancable_bloquea_la_ejecucion(self) -> None:
        items = self._items([unidad(), spec_event(estado="no_arrancable")])
        self.assertEqual(items["spec_congelada"]["estado"], inv.BLOQUEADO)

    def test_metadata_que_no_casa_no_se_usa(self) -> None:
        evento = spec_event(metadata_sha="0" * 64)
        salidas = inv.run(self.root, [unidad(), evento])
        items = {
            requisito["id"]: requisito
            for requisito in salidas[0]["payload"]["prerrequisitos"]
        }
        self.assertEqual(items["spec_congelada"]["estado"], inv.PENDIENTE)

    def test_vigencia_bloqueada(self) -> None:
        items = self._items(
            [
                unidad(),
                spec_event(),
                vigencia_event("bloqueado", [{"motivo": "sin_redaccion_vigente"}]),
            ]
        )
        self.assertEqual(items["vigencia_resuelta"]["estado"], inv.BLOQUEADO)
        self.assertIn("sin_redaccion_vigente", items["vigencia_resuelta"]["motivo"])

    def test_vigencia_resuelta(self) -> None:
        items = self._items([unidad(), spec_event(), vigencia_event()])
        self.assertEqual(items["vigencia_resuelta"]["estado"], inv.CUMPLE)

    def test_cierre_de_revision_con_needs_adr_bloquea(self) -> None:
        (self.root / "docs" / "ticket_reports").mkdir(parents=True)
        (self.root / "docs" / "ticket_reports" / "INV19-LIRPF_35_2006-art-24.1-2026__auditor.json").write_text(
            json.dumps(
                {
                    "open_doubts": [
                        {"article": "24", "summary": "la regla admite dos lecturas", "needs_adr": True}
                    ],
                    "checks_run": [],
                }
            ),
            encoding="utf-8",
        )
        items = self._items([unidad(), spec_event()])
        self.assertEqual(items["cierre_de_revision"]["estado"], inv.BLOQUEADO)
        self.assertIn("needs_adr", items["cierre_de_revision"]["motivo"])

    def test_tarea_de_ejecucion_nace_bloqueada_por_revision(self) -> None:
        salidas = inv.run(self.root, [unidad(), spec_event()])
        coder = [t for t in tareas_de(salidas) if t and t["role"] == "coder"][0]
        self.assertEqual(coder["state"], "BLOCKED")


class Deduplicacion(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_mismo_evento_dos_veces_en_el_lote_no_duplica(self) -> None:
        primera = inv.run(self.root, [unidad(), unidad(), spec_event(), spec_event()])
        acciones = [accion(item) for item in primera]
        self.assertIn("tarea", acciones)
        self.assertIn("sin_cambios", acciones)

    def test_evento_ya_encolado_no_duplica(self) -> None:
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        segunda = inv.run(self.root, [unidad(), spec_event()])
        self.assertTrue(segunda)
        self.assertEqual({accion(item) for item in segunda}, {"sin_cambios"})

    def test_commit_nuevo_crea_trabajo_nuevo(self) -> None:
        inv.run(self.root, [unidad()], apply=True)
        nueva = unidad(commit=COMMIT_C, evidence=[f"sources/lirpf.md#art-24", f"commit:{COMMIT_C}"])
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(
                {
                    "norms": [
                        {
                            "id": SOURCE,
                            "boe_id": BOE,
                            "tax_year": 2026,
                            "commit": COMMIT_C,
                            "sha256": SHA_TEXT,
                            "local_path": "sources/lirpf.md",
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        salidas = inv.run(self.root, [nueva])
        self.assertEqual(accion(salidas[0]), "tarea")
        self.assertIn(":planner:", salidas[0]["payload"]["tarea"]["id"])

    def test_apply_y_lectura_con_la_interfaz_del_motor(self) -> None:
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        self.assertTrue(tareas)
        for tarea in tareas:
            self.assertEqual(scheduler.task_problems(tarea), [])
        registro = inv.load_tickets(self.root / inv.TICKETS_REL)
        self.assertEqual(registro["schema"], inv.TICKETS_SCHEMA)
        self.assertTrue(registro["tickets"])


class ResolucionDeTickets(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        self.ticket = "INV19-LIRPF_35_2006-art-24.1-2026"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_find_ticket_propio(self) -> None:
        ticket, backlog = inv.find_ticket(self.root, self.ticket)
        self.assertEqual(ticket["id"], self.ticket)
        self.assertEqual(ticket["target_file"], "src/lirpf/mod.catala_en.md")
        self.assertEqual(backlog["wave"], "19")
        self.assertEqual(backlog["freeze"]["catala_metadata_sha256"], META_SHA)

    def test_find_ticket_ajeno_sigue_fallando(self) -> None:
        with self.assertRaises(RuntimeError):
            inv.find_ticket(self.root, "W4-IS-01")

    def test_el_scheduler_no_resuelve_sin_el_contexto(self) -> None:
        with self.assertRaises(RuntimeError):
            scheduler.find_ticket(self.root, self.ticket)

    def test_el_scheduler_resuelve_dentro_del_contexto(self) -> None:
        with inv.tickets_resueltos(self.root):
            ticket, backlog = scheduler.find_ticket(self.root, self.ticket)
        self.assertEqual(ticket["id"], self.ticket)
        self.assertIn("freeze", backlog)
        self.assertEqual(scheduler.find_ticket, scheduler.find_ticket)  # restaurado
        with self.assertRaises(RuntimeError):
            scheduler.find_ticket(self.root, self.ticket)

    def test_build_prompt_del_coder_con_la_spec_congelada(self) -> None:
        tarea = scheduler.Task(
            id=f"{self.ticket}:coder:v1",
            role="coder",
            ticket=self.ticket,
            phase="P4",
            files_owned=["src/lirpf/mod.catala_en.md"],
        )
        with self.assertRaises(RuntimeError):
            scheduler.build_prompt(self.root, tarea, self.root)
        prompt = inv.prompt_of(self.root, tarea, self.root)
        self.assertIn("rol **Catala Coder**", prompt)
        self.assertIn("PruebaUnit", prompt)
        self.assertIn("spec congelada", prompt.lower())

    def test_prompt_del_planner_en_sandbox(self) -> None:
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        planner = [t for t in tareas if t.role == "planner"][0]
        self.assertEqual(planner.files_owned, [])
        prompt = inv.prompt_of(self.root, planner)
        self.assertIn("Planner de Quod en sandbox", prompt)
        self.assertIn("No escribas en `src/`", prompt)
        self.assertIn("art-24.1", prompt)

    def test_prompt_imposible_se_reporta_sin_tumbar_el_lote(self) -> None:
        """El prompt real del auditor necesita la rama entregada: si no existe, no se lanza."""
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        auditor = [t for t in tareas if t.role == "auditor"][0]
        auditor.state = "READY"
        registro = inv.despachar(self.root, [auditor], run=inv.ejecutor_falso())
        self.assertFalse(registro[0]["lanzada"])
        self.assertTrue(registro[0]["motivos"])

    def test_thinking_of_resuelve_el_ticket(self) -> None:
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        coder = [t for t in tareas if t.role == "coder"][0]
        with inv.tickets_resueltos(self.root):
            elegido = scheduler.thinking_of(self.root, coder, rq.DEFAULT_THINKING_POLICY)
        self.assertIn(elegido, ("high", "low"))

    def test_metadata_vacia_no_finge_la_spec(self) -> None:
        evento = spec_event(metadata_sha="0" * 64)
        inv.run(self.root, [unidad(), evento], apply=True)
        ticket, _ = inv.find_ticket(self.root, self.ticket)
        self.assertEqual(ticket["catala_metadata"], "")


class DespachoSimulado(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_hasta_el_comando_de_t3_con_ejecutor_falso(self) -> None:
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        planner = [t for t in tareas if t.role == "planner"][0]
        comandos: list[dict] = []
        registro = inv.despachar(self.root, [planner], run=inv.ejecutor_falso(comandos))
        self.assertEqual(len(registro), 1)
        self.assertTrue(registro[0]["lanzada"])
        self.assertEqual(registro[0]["hilo"], "inv19-fake-1")
        argv = registro[0]["comando"]
        self.assertEqual(argv[:3], ["t3", "thread", "start"])
        self.assertEqual(argv[3], str(self.root))
        self.assertIn("--title", argv)
        self.assertIn("--provider", argv)
        self.assertIn("--model", argv)
        self.assertIn("thinking=high", argv)
        self.assertEqual(argv[-1], "--json")
        self.assertEqual(comandos[-1]["argv"], argv)
        self.assertNotIn("--wait", argv)

    def test_tarea_bloqueada_no_se_lanza(self) -> None:
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        coder = [t for t in tareas if t.role == "coder"][0]
        self.assertEqual(coder.state, "BLOCKED")
        registro = inv.despachar(self.root, [coder], run=inv.ejecutor_falso())
        self.assertFalse(registro[0]["lanzada"])
        self.assertIn("estado_no_lanzable", " ".join(registro[0]["motivos"]))

    def test_coder_lanzable_emite_prompt_real_y_comando(self) -> None:
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        tareas = inv.read_queue(self.root / inv.QUEUE_REL)
        coder = [t for t in tareas if t.role == "coder"][0]
        coder.state = "READY"
        comandos: list[dict] = []
        registro = inv.despachar(self.root, [coder], run=inv.ejecutor_falso(comandos))
        self.assertTrue(registro[0]["lanzada"])
        comandos_t3 = [item for item in comandos if item["argv"][:2] == ["t3", "thread"]]
        self.assertEqual(len(comandos_t3), 1)
        self.assertGreater(registro[0]["prompt"]["bytes"], 1000)

    def test_simular_no_escribe_nada(self) -> None:
        informe = inv.simular(self.root, [unidad(), spec_event()])
        self.assertEqual(informe["schema"], inv.SIMULACION_SCHEMA)
        self.assertEqual(informe["objetivo"], "ejecutor_falso")
        self.assertEqual(informe["resumen"]["lanzadas"], 1)
        self.assertEqual(informe["resumen"]["comandos"], 1)
        self.assertFalse((self.root / inv.WORK_DIR_REL).exists())
        self.assertFalse((self.root / "_target" / "wave_state_dev.json").exists())
        self.assertFalse((self.root / "_target" / "lg_inv_scheduler" / "cola.json").exists())

    def test_simular_respeta_el_limite(self) -> None:
        informe = inv.simular(self.root, [unidad(), spec_event()], limit=1)
        self.assertEqual(informe["resumen"]["comandos"], 1)
        self.assertEqual(len(informe["despacho"]), 1)


class EscrituraPropia(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_apply_escribe_solo_lo_propio(self) -> None:
        antes = {p for p in self.root.rglob("*")}
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        despues = {p for p in self.root.rglob("*")}
        nuevos = {p.relative_to(self.root).as_posix() for p in despues - antes}
        self.assertIn("_target/lg_inv_scheduler/cola.json", nuevos)
        self.assertIn("_target/lg_inv_scheduler/tickets.json", nuevos)
        self.assertFalse(any(path.startswith(("src/", "sources/", "docs/")) for path in nuevos))

    def test_simulacion_no_escribe(self) -> None:
        antes = {p for p in self.root.rglob("*")}
        inv.run(self.root, [unidad(), spec_event()])
        self.assertEqual({p for p in self.root.rglob("*")}, antes)

    def test_cola_viva_rechazada(self) -> None:
        for ruta in (
            "_target/wave_state_dev.json",
            "_target/wave_2c_dev.json",
            "_target/wave_state_status.json",
        ):
            with self.assertRaises(ValueError):
                inv.run(self.root, [unidad()], queue_path=Path(ruta))
        with self.assertRaises(ValueError):
            inv.run(self.root, [unidad()], queue_path=Path("/tmp/otra/cola.json"))

    def test_status_de_la_cola_propia(self) -> None:
        inv.run(self.root, [unidad(), spec_event()], apply=True)
        payload = inv.status_payload(self.root, None, None)
        self.assertEqual(payload["schema"], inv.STATUS_SCHEMA)
        self.assertTrue(payload["cola"]["existe"])
        self.assertEqual(payload["cola"]["por_estado"], {"BLOCKED": 3, "READY": 1})
        self.assertTrue(payload["tickets"]["registrados"])


class LineaDeComandos(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = build_root(Path(self.tmp.name))
        self.eventos = Path(self.tmp.name) / "eventos.json"
        self.eventos.write_text(
            json.dumps([unidad(), spec_event()], ensure_ascii=False), encoding="utf-8"
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _cli(self, *argv: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            cwd=self.root,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_run_json(self) -> None:
        result = self._cli("run", "--root", str(self.root), "--events", str(self.eventos))
        self.assertEqual(result.returncode, 0, result.stderr)
        salidas = json.loads(result.stdout)
        self.assertTrue(salidas)
        self.assertEqual(salidas[0]["kind"], "inv_scheduler")

    def test_run_text(self) -> None:
        result = self._cli(
            "run", "--root", str(self.root), "--events", str(self.eventos), "--format", "text"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("[tarea]", result.stdout)

    def test_run_bloqueo_sale_1(self) -> None:
        bloqueado = unidad(evidence=[])
        self.eventos.write_text(json.dumps([bloqueado]), encoding="utf-8")
        result = self._cli("run", "--root", str(self.root), "--events", str(self.eventos))
        self.assertEqual(result.returncode, 1)
        self.assertIn("bloqueo", result.stdout)

    def test_simular_texto(self) -> None:
        result = self._cli(
            "simular", "--root", str(self.root), "--events", str(self.eventos), "--format", "text"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("t3 thread start", result.stdout)

    def test_apply_y_status(self) -> None:
        self._cli("run", "--root", str(self.root), "--events", str(self.eventos), "--apply")
        result = self._cli("status", "--root", str(self.root), "--format", "text")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("cola:", result.stdout)
        self.assertIn("tickets:", result.stdout)

    def test_raiz_inexistente_sale_2(self) -> None:
        result = self._cli("run", "--root", str(self.root / "no-existe"))
        self.assertEqual(result.returncode, 2)

    def test_json_ilegible_sale_2(self) -> None:
        self.eventos.write_text("{no es json", encoding="utf-8")
        result = self._cli("run", "--root", str(self.root), "--events", str(self.eventos))
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
