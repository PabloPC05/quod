"""Tests de `scripts/lg_cola.py` (cola de impacto normativo LG19).

Se ejecutan sin red, sin Catala y sin lanzar agentes: el repo de juguete (`sources/` con su
`MANIFEST.json`, un módulo, un test y un ADR que citan el art. 24) se construye en un directorio
temporal, su instantánea se genera con `normative_impact.build_snapshot` y la cola que se escribe
es siempre la propia (`_target/lg_cola/queue.json`) o una temporal. La cola viva del scheduler no
se lee ni se escribe en ningún test.

Lo que estos tests fijan:

1. **El contrato de la línea**: `run(root, events) -> list[dict]` offline y CLI JSON, con el sobre
   de ocho claves y `null` donde falta el dato.
2. **Simulación por defecto**: ni cola ni registro se escriben; `apply=True` usa la interfaz real
   del scheduler (`TaskStore`, `Task`, `task_problems`) y deja tareas que su lector reconstruye.
3. **Registro de evidencias por versión y dependencias**: una versión nueva invalida la anterior y,
   en cascada, lo que dependía de ella; nada se borra.
4. **Deduplicación**: el mismo evento dos veces no duplica tareas; un commit nuevo sí crea trabajo
   nuevo.
5. **Bloqueo ante incertidumbre**: fuente no fijada, commit que no es el del `MANIFEST`, sin
   evidencia, artículo no indexado, URL no oficial, `tax_year` divergente y dos commits distintos
   para la misma clave en el mismo lote.
6. **La cola viva no se toca**: cualquier ruta de escritura que apunte a ella se rechaza.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

import lg_cola  # noqa: E402
import normative_impact  # noqa: E402
import wave2c_scheduler as scheduler  # noqa: E402

BOE = "BOE-A-2006-20764"
SOURCE = "LIRPF_35_2006"
FORAL = "CCAA_BIZKAIA"
COMMIT_A = "a" * 40
COMMIT_B = "b" * 40
COMMIT_C = "e" * 40
ORIGINAL_FORAL = "d" * 40

SOURCE_LIRPF = """---
title: "Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas"
identifier: "BOE-A-2006-20764"
publication_date: "2006-11-29"
last_updated: "2026-11-25"
status: "in_force"
---

# Ley 35/2006

###### Artículo 24. Rendimiento en caso de parentesco.

El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.

###### Artículo 29. Reglas generales.

Texto del artículo 29, sin notas de consolidación.
"""

SOURCE_LIRPF_REFRESH = SOURCE_LIRPF.replace(
    "10 por ciento", "5 por ciento"
).replace(
    "Texto del artículo 29", "Texto revisado del artículo 29"
)

SOURCE_LIRPF_PRE2027 = SOURCE_LIRPF.replace("10 por ciento", "5 por ciento")

SOURCE_FORAL = """Norma Foral 13/2013, de 5 de diciembre, del Impuesto sobre la Renta de las Personas Físicas.

Texto consolidado de la Diputación Foral de Bizkaia. La extracción del PDF no conserva encabezados.
"""

MODULE = """> Module Real_estate_income

# Ley 35/2006 — art. 24

Texto literal copiado de `sources/lirpf/BOE-A-2006-20764.md`.

```catala-metadata
declaration scope Real_estate_income:
  # Art. 24 Ley 35/2006: límite del rendimiento neto.
  input limit content money
```

```catala
scope Real_estate_income:
  definition result equals limit
```
"""

TEST_MODULE = """> Using Real_estate_income

# Tests — `Real_estate_income` (art. 24 Ley 35/2006)

El caso de frontera del art. 24 se calcula a mano desde el BOE.

```catala
#[test]
declaration scope Test_Limit:
  output money scope Real_estate_income.result
```
"""

# Cita sin ruta explícita: el grafo la resuelve por alias y, para el art. 24 de 2026, por el
# `use_for` de la instantánea `pre2027`. Es el caso real de la LIRPF en este repositorio.
MODULE_USING_SNAPSHOT = """> Module Joint_filing

# Ley 35/2006 — art. 24

El art. 24 de la Ley 35/2006 fija el límite del rendimiento neto.

```catala-metadata
declaration scope Joint_filing:
  input limit content money
```
"""

ADR = """# ADR 001 — Límite del rendimiento neto

Decisión sobre el art. 24 de la LIRPF: el límite se aplica al rendimiento neto total.
"""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Repo:
    """Repo mínimo con una norma estatal fijada, una foral sin encabezados y su instantánea."""

    def __init__(self, root: Path, *, commit: str = COMMIT_A) -> None:
        self.root = root
        (root / "sources" / "lirpf").mkdir(parents=True)
        (root / "sources" / "ccaa" / "bizkaia").mkdir(parents=True)
        (root / "src" / "lirpf" / "2026").mkdir(parents=True)
        (root / "src" / "lirpf" / "tests").mkdir(parents=True)
        (root / "docs" / "ADR").mkdir(parents=True)
        (root / "sources" / "lirpf" / "BOE-A-2006-20764.md").write_text(SOURCE_LIRPF, encoding="utf-8")
        (root / "sources" / "lirpf" / "BOE-A-2006-20764_pre2027.md").write_text(
            SOURCE_LIRPF_PRE2027, encoding="utf-8"
        )
        (root / "sources" / "ccaa" / "bizkaia" / "NF-13-2013.md").write_text(SOURCE_FORAL, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "real_estate_income.catala_en.md").write_text(MODULE, encoding="utf-8")
        (root / "src" / "lirpf" / "2026" / "joint_filing.catala_en.md").write_text(
            MODULE_USING_SNAPSHOT, encoding="utf-8"
        )
        (root / "src" / "lirpf" / "tests" / "test_real_estate_income.catala_en.md").write_text(
            TEST_MODULE, encoding="utf-8"
        )
        (root / "docs" / "ADR" / "001-limite.md").write_text(ADR, encoding="utf-8")
        self.write_manifest(commit=commit)

    # -- manifest ---------------------------------------------------------------------------

    def lirpf_entry(self, commit: str) -> dict:
        path = self.root / "sources" / "lirpf" / "BOE-A-2006-20764.md"
        return {
            "id": SOURCE,
            "boe_id": BOE,
            "title": "Ley 35/2006, de 28 de noviembre, del IRPF",
            "tax_year": 2026,
            "local_path": "sources/lirpf/BOE-A-2006-20764.md",
            "commit": commit,
            "sha256": digest(path),
            "bytes": path.stat().st_size,
            "source_updated_at": "2026-11-25T11:55:41Z",
            "source_effective_date": "2027-01-01",
        }

    def pre2027_entry(self) -> dict:
        path = self.root / "sources" / "lirpf" / "BOE-A-2006-20764_pre2027.md"
        return {
            "id": SOURCE + "_PRE2027",
            "boe_id": BOE,
            "title": "Ley 35/2006, de 28 de noviembre, del IRPF",
            "tax_year": 2026,
            "local_path": "sources/lirpf/BOE-A-2006-20764_pre2027.md",
            "commit": COMMIT_C,
            "sha256": digest(path),
            "bytes": path.stat().st_size,
            "snapshot_of": SOURCE,
            "use_for": ["Ley 35/2006 art. 24"],
        }

    def foral_entry(self) -> dict:
        path = self.root / "sources" / "ccaa" / "bizkaia" / "NF-13-2013.md"
        return {
            "id": FORAL,
            "ccaa": "bizkaia",
            "tax_year": 2026,
            "title": "Norma Foral 13/2013, de 5 de diciembre, del IRPF",
            "source_kind": "foral_official_pdf",
            "publisher": "Diputación Foral de Bizkaia",
            "official_journal": "Boletín Oficial de Bizkaia (BOB)",
            "source_url": "https://www.bizkaia.eus/documents/880307",
            "retrieved_at": "2026-12-12",
            "original_sha256": ORIGINAL_FORAL,
            "local_path": "sources/ccaa/bizkaia/NF-13-2013.md",
            "commit": None,
            "sha256": digest(path),
            "bytes": path.stat().st_size,
        }

    def manifest(self, commit: str = COMMIT_A) -> dict:
        return {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [self.lirpf_entry(commit), self.pre2027_entry(), self.foral_entry()],
        }

    def write_manifest(self, *, commit: str = COMMIT_A, manifest: dict | None = None) -> None:
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(manifest or self.manifest(commit)), encoding="utf-8"
        )

    # -- corpus e instantánea ---------------------------------------------------------------

    def refresh_source(self, *, commit: str) -> None:
        """Simula el refresco del corpus: texto nuevo y su `MANIFEST` con el commit nuevo."""
        (self.root / "sources" / "lirpf" / "BOE-A-2006-20764.md").write_text(
            SOURCE_LIRPF_REFRESH, encoding="utf-8"
        )
        self.write_manifest(commit=commit)

    def build_snapshot(self, label: str = "base") -> dict:
        registry = normative_impact.Registry(self.root / "_target" / "normative_registry")
        snapshot = normative_impact.build_snapshot(self.root, label, registry)
        normative_impact.write_json(registry.snapshot_path(label), snapshot)
        return snapshot

    # -- eventos ----------------------------------------------------------------------------

    def event(self, **overrides) -> dict:
        base = {
            "kind": "grafo",
            "boe_id": BOE,
            "article": "24",
            "tax_year": 2026,
            "source_commit": COMMIT_A,
            "evidence": ["sources/lirpf/BOE-A-2006-20764.md:12 art. 24"],
            "review_required": False,
            "payload": {"urls": ["https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764"]},
        }
        base.update(overrides)
        return base


def actions(outputs) -> list[str]:
    return [(event.get("payload") or {}).get("accion") for event in outputs]


def tasks_of(outputs) -> list[dict]:
    return [
        (event.get("payload") or {}).get("tarea")
        for event in outputs
        if (event.get("payload") or {}).get("accion") == "tarea"
    ]


def motivos_of(outputs) -> list[str]:
    return [
        motivo
        for event in outputs
        if (event.get("payload") or {}).get("accion") == "bloqueo"
        for motivo in (event.get("payload") or {}).get("motivos") or []
    ]


class LgColaTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = Repo(self.root)
        self.snapshot = self.repo.build_snapshot("base")
        self.queue = self.root / lg_cola.QUEUE_REL
        self.registry = self.root / lg_cola.REGISTRY_REL

    # -- contrato y simulación ---------------------------------------------------------------

    def test_simulacion_no_escribe_ni_cola_ni_registro(self) -> None:
        before = sorted(p for p in self.root.rglob("*") if p.is_file())
        outputs = lg_cola.run(self.root, [self.repo.event()])
        after = sorted(p for p in self.root.rglob("*") if p.is_file())
        self.assertEqual(before, after)
        self.assertFalse(self.queue.exists())
        self.assertFalse(self.registry.exists())
        self.assertTrue(all((event["payload"] or {}).get("simulado") is True for event in outputs))
        self.assertEqual(set(outputs[0]), {
            "kind", "boe_id", "article", "tax_year", "source_commit",
            "evidence", "review_required", "payload",
        })
        self.assertEqual(outputs[0]["kind"], "cola")
        self.assertEqual(outputs[0]["boe_id"], BOE)
        self.assertEqual(outputs[0]["article"], "art-24")
        self.assertEqual(outputs[0]["tax_year"], 2026)
        self.assertIs(outputs[0]["review_required"], False)

    def test_evento_valido_crea_planner_correccion_y_regresion(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event()])
        # El evento no pide revisión, pero sus destinos son código fiscal (`src/…`): la cola escala a
        # revisión (`codigo_fiscal_sin_revision`) y añade el auditor. Sin él la corrección se
        # ejecutaría sobre `src/` sin revisión efectiva.
        self.assertEqual(actions(outputs), ["tarea"] * 4)
        roles = [task["role"] for task in tasks_of(outputs)]
        self.assertEqual(roles, ["planner", "auditor", "coder", "fuzz"])
        planner, auditor, coder, fuzz = tasks_of(outputs)
        self.assertEqual((planner["phase"], planner["state"]), ("F0", "READY"))
        self.assertEqual((auditor["phase"], auditor["state"]), ("F2", "BLOCKED"))
        self.assertEqual((coder["phase"], coder["state"]), ("P4", "BLOCKED"))
        self.assertEqual((fuzz["phase"], fuzz["state"]), ("F3", "BLOCKED"))
        self.assertEqual(fuzz["kind"], "mechanical")
        self.assertEqual(coder["depends_on"], [planner["id"], auditor["id"]])
        self.assertEqual(fuzz["depends_on"], [coder["id"]])
        # La escalera es explícita en el sobre, y el evento sigue diciendo lo que dijo.
        payload = outputs[0]["payload"]
        self.assertIn(lg_cola.FILTRO_CODIGO_SIN_REVISION, payload["filtros"])
        self.assertEqual(payload["motivo_revision"], lg_cola.FILTRO_CODIGO_SIN_REVISION)
        self.assertIs(outputs[0]["review_required"], False)
        self.assertEqual(fuzz["priority"], scheduler.PRIORITY_AUDIT)
        # El grafo de `normative_impact` da el módulo y el test que citan el art. 24.
        self.assertEqual(
            coder["files_owned"],
            [
                "src/lirpf/2026/joint_filing.catala_en.md",
                "src/lirpf/2026/real_estate_income.catala_en.md",
            ],
        )
        self.assertEqual(fuzz["files_owned"], ["src/lirpf/tests/test_real_estate_income.catala_en.md"])
        for task in tasks_of(outputs):
            self.assertEqual(scheduler.task_problems(scheduler.Task.from_dict(task), ()), [])
            if task["kind"] == "agent":
                self.assertTrue(task["branch"].startswith(f"lg19/{task['ticket']}/"))

    def test_dos_modulos_con_la_misma_version_no_duplican_tareas(self) -> None:
        first = lg_cola.run(self.root, [self.repo.event()])
        second = lg_cola.run(self.root, [self.repo.event()], apply=True)
        third = lg_cola.run(
            self.root,
            [self.repo.event(kind="monitor", evidence=["otra prueba del art. 24"])],
            apply=True,
        )
        self.assertEqual(actions(second), ["tarea"] * 4)
        self.assertEqual(actions(third), ["sin_cambios"] * 4)
        self.assertEqual([task["id"] for task in tasks_of(first)], [task["id"] for task in tasks_of(second)])
        self.assertEqual(len(scheduler.TaskStore(self.queue).load()), 4)

    def test_revision_juridica_bloquea_correccion_y_regresion(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event(review_required=True)])
        self.assertEqual(actions(outputs), ["tarea"] * 4)
        by_role = {task["role"]: task for task in tasks_of(outputs)}
        self.assertEqual(set(by_role), {"planner", "auditor", "coder", "fuzz"})
        self.assertEqual((by_role["auditor"]["phase"], by_role["auditor"]["state"]), ("F2", "BLOCKED"))
        self.assertIn(by_role["auditor"]["id"], by_role["coder"]["depends_on"])
        self.assertEqual(by_role["coder"]["state"], "BLOCKED")
        self.assertTrue(outputs[0]["review_required"])

    def test_resuelve_la_instantanea_de_use_for_del_registro(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event()])
        payload = outputs[0]["payload"]
        self.assertTrue(payload["impacto"]["disponible"])
        self.assertEqual(payload["impacto"]["instantanea"], "base")
        self.assertIn("Joint_filing", payload["impacto"]["modules"])
        self.assertIn("Real_estate_income", payload["impacto"]["modules"])
        self.assertIn(
            "src/lirpf/tests/test_real_estate_income.catala_en.md", payload["impacto"]["tests"]
        )
        self.assertTrue(
            any("modulo:src/lirpf/2026/joint_filing.catala_en.md" in item for item in outputs[0]["evidence"])
        )

    def test_el_commit_de_la_instantanea_tambien_esta_fijado(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event(source_commit=COMMIT_C)])
        self.assertNotEqual(actions(outputs), ["bloqueo"])
        self.assertEqual(outputs[0]["source_commit"], COMMIT_C)

    # -- apply: interfaz real del scheduler ---------------------------------------------------

    def test_apply_escribe_en_la_cola_propia_con_la_interfaz_del_scheduler(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event()], apply=True)
        self.assertEqual(actions(outputs), ["tarea"] * 4)
        self.assertTrue(self.queue.is_file())
        self.assertTrue(self.registry.is_file())
        stored = scheduler.TaskStore(self.queue).load()
        self.assertEqual(len(stored), 4)
        self.assertEqual(stored[0].id, tasks_of(outputs)[0]["id"])
        self.assertEqual(stored[0].target_branch, scheduler.rq.BASE_BRANCH)
        registry = json.loads(self.registry.read_text(encoding="utf-8"))
        self.assertEqual(registry["schema"], lg_cola.REGISTRY_SCHEMA)
        versions = registry["evidencias"][f"{SOURCE}#art-24"]["versions"]
        self.assertEqual(len(versions), 1)
        self.assertEqual(versions[0]["estado"], "vigente")
        self.assertEqual(len(versions[0]["tareas"]), 4)
        self.assertEqual(versions[0]["source_commit"], COMMIT_A)

    def test_apply_es_idempotente(self) -> None:
        lg_cola.run(self.root, [self.repo.event()], apply=True)
        before = self.queue.read_text(encoding="utf-8")
        outputs = lg_cola.run(self.root, [self.repo.event()], apply=True)
        self.assertEqual(actions(outputs), ["sin_cambios"] * 4)
        self.assertEqual(self.queue.read_text(encoding="utf-8"), before)
        self.assertEqual(len(scheduler.TaskStore(self.queue).load()), 4)

    # -- registro de evidencias --------------------------------------------------------------

    def test_commit_nuevo_invalida_la_version_anterior_y_crea_trabajo_nuevo(self) -> None:
        lg_cola.run(self.root, [self.repo.event()], apply=True)
        old_ids = {task["id"] for task in tasks_of(lg_cola.run(self.root, [self.repo.event()]))}
        self.repo.refresh_source(commit=COMMIT_B)
        outputs = lg_cola.run(self.root, [self.repo.event(source_commit=COMMIT_B)], apply=True)
        self.assertIn("invalidacion", actions(outputs))
        invalidations = [
            event for event in outputs if (event.get("payload") or {}).get("accion") == "invalidacion"
        ]
        self.assertEqual(len(invalidations), 1)
        self.assertEqual(invalidations[0]["payload"]["motivo"], "sustituida")
        self.assertEqual(invalidations[0]["payload"]["clave"], f"{SOURCE}#art-24")
        new_ids = {task["id"] for task in tasks_of(outputs)}
        self.assertTrue(new_ids)
        self.assertFalse(new_ids & old_ids)
        registry = json.loads(self.registry.read_text(encoding="utf-8"))
        versions = registry["evidencias"][f"{SOURCE}#art-24"]["versions"]
        self.assertEqual([version["estado"] for version in versions], ["invalidada", "vigente"])
        self.assertEqual(versions[0]["motivo_invalidacion"], "sustituida")
        self.assertEqual(versions[0]["invalidada_por"]["source_commit"], COMMIT_B)
        self.assertEqual(versions[1]["evidencia"], ["sources/lirpf/BOE-A-2006-20764.md:12 art. 24"])
        self.assertEqual(len(scheduler.TaskStore(self.queue).load()), 8)

    def test_dependencia_invalidada_en_cascada(self) -> None:
        lg_cola.run(self.root, [self.repo.event()], apply=True)
        dep_event = self.repo.event(
            article="29",
            evidence=["sources/lirpf/BOE-A-2006-20764.md:16 art. 29"],
            payload={"depends_on": [f"{SOURCE}#art-24"]},
        )
        lg_cola.run(self.root, [dep_event], apply=True)
        registry = json.loads(self.registry.read_text(encoding="utf-8"))
        self.assertEqual(
            registry["evidencias"][f"{SOURCE}#art-29"]["versions"][0]["depende_de"],
            [f"{SOURCE}#art-24"],
        )
        self.repo.refresh_source(commit=COMMIT_B)
        outputs = lg_cola.run(self.root, [self.repo.event(source_commit=COMMIT_B)], apply=True)
        cascade = [
            event["payload"]
            for event in outputs
            if (event.get("payload") or {}).get("accion") == "invalidacion"
            and (event.get("payload") or {}).get("clave") == f"{SOURCE}#art-29"
        ]
        self.assertEqual(len(cascade), 1)
        self.assertEqual(cascade[0]["motivo"], "dependencia_invalidada")
        registry = json.loads(self.registry.read_text(encoding="utf-8"))
        self.assertEqual(
            registry["evidencias"][f"{SOURCE}#art-29"]["versions"][0]["estado"], "invalidada"
        )
        invalidated = registry["evidencias"][f"{SOURCE}#art-29"]["versions"][0]
        self.assertEqual(invalidated["motivo_invalidacion"], "dependencia_invalidada")
        self.assertEqual(invalidated["invalidada_por"]["clave"], f"{SOURCE}#art-24")
        self.assertNotIn("via", invalidated)

    def test_version_nueva_de_otro_articulo_no_toca_al_primero(self) -> None:
        lg_cola.run(self.root, [self.repo.event()], apply=True)
        other = self.repo.event(
            article="29",
            evidence=["sources/lirpf/BOE-A-2006-20764.md:16 art. 29"],
        )
        lg_cola.run(self.root, [other], apply=True)
        registry = json.loads(self.registry.read_text(encoding="utf-8"))
        self.assertEqual(
            registry["evidencias"][f"{SOURCE}#art-24"]["versions"][0]["estado"], "vigente"
        )

    # -- bloqueo ante incertidumbre ----------------------------------------------------------

    def assert_blocked(self, event: dict, motivo: str) -> list[str]:
        before = sorted(p for p in self.root.rglob("*") if p.is_file())
        outputs = lg_cola.run(self.root, [event], apply=True)
        self.assertEqual(actions(outputs), ["bloqueo"])
        motivos = motivos_of(outputs)
        self.assertTrue(any(item.startswith(motivo) for item in motivos), motivos)
        self.assertFalse(self.queue.exists())
        self.assertFalse(self.registry.exists())
        self.assertEqual(before, sorted(p for p in self.root.rglob("*") if p.is_file()))
        return motivos

    def test_bloquea_sin_boe_id(self) -> None:
        self.assert_blocked(self.repo.event(boe_id=None), "fuente_sin_identificar")

    def test_bloquea_fuente_no_fijada(self) -> None:
        self.assert_blocked(self.repo.event(boe_id="BOE-A-1999-99999"), "fuente_no_fijada")

    def test_bloquea_commit_que_no_es_el_del_manifest(self) -> None:
        self.assert_blocked(self.repo.event(source_commit="f" * 40), "commit_no_fijado")

    def test_bloquea_sin_evidencia(self) -> None:
        self.assert_blocked(self.repo.event(evidence=[]), "sin_evidencia")

    def test_bloquea_articulo_no_indexado(self) -> None:
        self.assert_blocked(self.repo.event(article="99"), "precepto_no_indexado")

    def test_bloquea_url_no_oficial(self) -> None:
        self.assert_blocked(
            self.repo.event(payload={"urls": ["https://blog-de-terceros.example/art-24"]}),
            "fuente_no_oficial",
        )

    def test_bloquea_tax_year_divergente(self) -> None:
        self.assert_blocked(self.repo.event(tax_year=2025), "tax_year_divergente")

    def test_bloquea_sin_ejercicio_declarado(self) -> None:
        manifest = self.repo.manifest()
        manifest["norms"][0].pop("tax_year")
        self.repo.write_manifest(manifest=manifest)
        self.assert_blocked(self.repo.event(tax_year=None), "tax_year_desconocido")

    def test_bloquea_dos_commits_distintos_para_la_misma_clave(self) -> None:
        outputs = lg_cola.run(
            self.root,
            [
                self.repo.event(),
                self.repo.event(
                    source_commit=self.repo.lirpf_entry(COMMIT_A)["sha256"],
                    evidence=["huella fijada del mismo artículo"],
                ),
            ],
            apply=True,
        )
        self.assertEqual(actions(outputs), ["bloqueo", "bloqueo"])
        self.assertTrue(all("eventos_en_conflicto" in motivo for motivo in motivos_of(outputs)))
        self.assertFalse(self.queue.exists())

    def test_bloquea_sobre_invalido(self) -> None:
        self.assert_blocked(self.repo.event(kind="grafo!"), "kind_invalido")
        self.assert_blocked(self.repo.event(payload=["no es un objeto"]), "payload_invalido")

    def test_bloquea_targets_fuera_del_repositorio(self) -> None:
        self.assert_blocked(
            self.repo.event(payload={"targets": ["/etc/passwd"]}), "ruta_no_valida"
        )
        self.assert_blocked(
            self.repo.event(payload={"targets": ["clerk.toml"]}), "ruta_no_valida"
        )

    # -- fuentes forales ---------------------------------------------------------------------

    def test_foral_acepta_su_huella_original_y_no_inventa_indice(self) -> None:
        event = self.repo.event(
            boe_id=FORAL,
            article="13",
            source_commit=ORIGINAL_FORAL,
            evidence=["NF-13-2013.md:3 art. 13 (PDF oficial de la Diputación)"],
            payload={"urls": ["https://www.bizkaia.eus/documents/880307"]},
        )
        outputs = lg_cola.run(self.root, [event])
        # Sin índice ni módulo que cite el art. 13 no hay destino ejecutable: la segunda ronda
        # (docs/lg_cola_r2.md) deja el Planner y escala a revisión en vez de inventar una
        # corrección y una regresión sin ficheros.
        self.assertEqual(actions(outputs), ["tarea", "tarea"])
        self.assertEqual([task["role"] for task in tasks_of(outputs)], ["planner", "auditor"])
        payload = outputs[0]["payload"]
        self.assertEqual(payload["fuente"]["source_id"], FORAL)
        self.assertIsNone(payload["impacto"]["motivo"])
        self.assertEqual(payload["impacto"]["modules"], [])
        self.assertEqual(payload["filtros"], ["correccion_sin_destino", "revision_por_defecto"])

    # -- cola viva ---------------------------------------------------------------------------

    def test_no_toca_la_cola_viva(self) -> None:
        live = self.root / "_target" / "wave_state_dev.json"
        live.parent.mkdir(parents=True, exist_ok=True)
        live.write_text(json.dumps({"version": 1, "seq": 0, "tasks": []}), encoding="utf-8")
        before = live.read_text(encoding="utf-8")
        with self.assertRaises(ValueError) as caught:
            lg_cola.run(self.root, [self.repo.event()], apply=True, queue_path=live)
        self.assertIn("cola viva", str(caught.exception))
        self.assertEqual(live.read_text(encoding="utf-8"), before)
        with self.assertRaises(ValueError):
            lg_cola.run(self.root, [self.repo.event()], apply=True, queue_path=Path("/tmp/fuera.json"))
        with self.assertRaises(ValueError):
            lg_cola.run(
                self.root, [self.repo.event()], apply=True,
                registry_path=self.root / "_target" / "wave_2c_dev.json",
            )
        self.assertFalse(self.queue.exists())

    # -- CLI ---------------------------------------------------------------------------------

    def cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(REPO / "scripts" / "lg_cola.py"), *args],
            capture_output=True,
            text=True,
            timeout=120,
        )

    def test_cli_json_simula_por_defecto(self) -> None:
        events = self.root / "eventos.json"
        events.write_text(json.dumps([self.repo.event()]), encoding="utf-8")
        result = self.cli("run", "--root", str(self.root), "--events", str(events))
        self.assertEqual(result.returncode, 0, result.stderr)
        outputs = json.loads(result.stdout)
        self.assertEqual(actions(outputs), ["tarea"] * 4)
        self.assertFalse(self.queue.exists())

    def test_cli_apply_y_status(self) -> None:
        events = self.root / "eventos.json"
        events.write_text(json.dumps([self.repo.event()]), encoding="utf-8")
        result = self.cli("run", "--root", str(self.root), "--events", str(events), "--apply")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.queue.is_file())
        status = self.cli("status", "--root", str(self.root))
        self.assertEqual(status.returncode, 0, status.stderr)
        payload = json.loads(status.stdout)
        self.assertEqual(payload["cola"]["tareas"], 4)
        self.assertEqual(payload["cola"]["estados"], {"BLOCKED": 3, "READY": 1})
        self.assertEqual(payload["registro"]["evidencias"], 1)
        text = self.cli("status", "--root", str(self.root), "--format", "text")
        self.assertEqual(text.returncode, 0, text.stderr)
        self.assertIn("cola LG19: 4 tarea(s)", text.stdout)

    def test_cli_sale_1_si_hay_bloqueo(self) -> None:
        events = self.root / "eventos.json"
        events.write_text(json.dumps([self.repo.event(boe_id="BOE-A-1999-99999")]), encoding="utf-8")
        result = self.cli("run", "--root", str(self.root), "--events", str(events))
        self.assertEqual(result.returncode, 1)
        self.assertIn("fuente_no_fijada", result.stdout)

    def test_cli_rechaza_la_cola_viva(self) -> None:
        events = self.root / "eventos.json"
        events.write_text(json.dumps([self.repo.event()]), encoding="utf-8")
        result = self.cli(
            "run", "--root", str(self.root), "--events", str(events), "--apply",
            "--queue", "_target/wave_state_dev.json",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("cola viva", result.stderr)

    def test_cli_lee_jsonl(self) -> None:
        events = self.root / "eventos.jsonl"
        events.write_text(
            "\n".join(json.dumps(item) for item in [self.repo.event(), self.repo.event(article="29")]),
            encoding="utf-8",
        )
        result = self.cli("run", "--root", str(self.root), "--events", str(events))
        self.assertEqual(result.returncode, 0, result.stderr)
        # art. 24 tiene módulo y test que lo citan (4 tareas: el código fiscal `src/` obliga a
        # auditor); el art. 29 no tiene destino ejecutable y se queda en Planner + revisión (2), la
        # separación de la segunda ronda.
        self.assertEqual(len(json.loads(result.stdout)), 6)


class NormalisationTestCase(unittest.TestCase):
    def test_articulos(self) -> None:
        self.assertEqual(lg_cola.normalise_article("24"), "art-24")
        self.assertEqual(lg_cola.normalise_article("art. 24"), "art-24")
        self.assertEqual(lg_cola.normalise_article("Artículo 24.2"), "art-24")
        self.assertEqual(lg_cola.normalise_article("art-24"), "art-24")
        self.assertEqual(lg_cola.normalise_article("DA 61.ª"), "da-61")
        self.assertEqual(lg_cola.normalise_article("disposición adicional 61"), "da-61")
        self.assertEqual(lg_cola.normalise_article("DF única"), "df-unica")
        self.assertEqual(lg_cola.normalise_article("art. 24 bis"), "art-24-bis")
        self.assertEqual(lg_cola.normalise_article("Disposición adicional sexagésima primera"), "")

    def test_kind_quita_el_prefijo(self) -> None:
        self.assertEqual(lg_cola.normalise_kind("lg_grafo"), "grafo")
        self.assertEqual(lg_cola.normalise_kind("Monitor"), "monitor")
        self.assertEqual(lg_cola.normalise_kind("grafo!"), "")

    def test_fuentes_oficiales_por_sufijo(self) -> None:
        self.assertEqual(lg_cola.host_problems("https://www.boe.es/buscar/act.php?id=x"), [])
        self.assertEqual(lg_cola.host_problems("https://sede.agenciatributaria.gob.es/x"), [])
        self.assertTrue(lg_cola.host_problems("https://example.com/nota"))
        self.assertTrue(lg_cola.host_problems("https://boe.es.evil.example/x"))


if __name__ == "__main__":
    unittest.main()
