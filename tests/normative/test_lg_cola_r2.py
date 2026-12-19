"""Tests de la segunda ronda de `scripts/lg_cola.py` (cola de impacto normativo LG19).

Se ejecutan sin red, sin Catala, sin agentes y sin procesos: el repo de juguete se construye en un
directorio temporal y la cola que se escribe es siempre la propia (`_target/lg_cola/…`) de ese
temporal. La cola viva del scheduler no se lee ni se escribe en ningún test.

Lo que fijan, y que la primera ronda no fijaba (ver `docs/lg_cola_r2.md`):

1. **Versionado por norma**: dos normas distintas con el mismo commit fijado y el mismo número de
   artículo ya no comparten versión, así que el registro no se pisa entre claves y la cascada no
   salta la versión de la otra norma.
2. **Filtros**: sin destino ejecutable no hay corrección ni regresión; el evento se escala a
   revisión jurídica y el motivo queda en `payload.filtros`.
3. **Impacto declarado por el evento**: un evento que ya trae su arista (`payload.destino`,
   `src/**` en la evidencia) da destino aunque no haya instantánea del registro.
4. **Evidencia en el encargo**: el encargo va en `brief` (no en `feedback`), cita la fuente y los
   ficheros y recorta la lista de pruebas diciendo cuántas quedan.
5. **Dependencias**: `payload.depends_on` se traduce a ids de tareas de la cola cuando existen, no
   se inventan ids colgantes y el guardián de ciclos rompe la arista que cierra el ciclo.
6. **Prioridades**: la corrección de un módulo es `PRIORITY_FIX`; la de solo documentación,
   `PRIORITY_BACKFILL`.
7. **Auditoría de calidad**: recuentos por causa, duplicados, tareas sin evidencia, trabajo
   irrelevante y muestreo estratificado reproducible (misma cola → misma muestra, sin azar).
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

COMMIT = "a" * 40
OTHER_COMMIT = "b" * 40
LIRPF = "LIRPF"
LIS = "LIS"

SOURCE_LIRPF = """---
title: "Ley 35/2006, del IRPF"
identifier: "BOE-A-2006-20764"
---

###### Artículo 24. Rendimiento en caso de parentesco.

El rendimiento neto total no podrá ser inferior al 10 por ciento del valor catastral.

###### Artículo 30. Reglas generales.

Texto del artículo 30.
"""

SOURCE_LIS = """---
title: "Ley 27/2014, del Impuesto sobre Sociedades"
identifier: "BOE-A-2014-12328"
---

###### Artículo 24. Imputación temporal.

Texto del artículo 24 de la LIS.
"""

MODULE = """> Module Mod_a

# art. 24

Texto literal copiado de la fuente fijada.

```catala-metadata
declaration scope Mod_a:
  input limit content money
```
"""

TEST_MODULE = """> Using Mod_a

# Tests — `Mod_a` (art. 24)
"""

ADR = """# ADR 001 — art. 24

Decisión sobre el art. 24.
"""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Repo:
    """Repo mínimo con dos normas fijadas al **mismo** commit y el mismo número de artículo."""

    def __init__(self, root: Path) -> None:
        self.root = root
        for path in ("sources/lirpf", "sources/lis", "src/lirpf/tests", "docs/ADR"):
            (root / path).mkdir(parents=True, exist_ok=True)
        (root / "sources/lirpf/BOE-A-2006-20764.md").write_text(SOURCE_LIRPF, encoding="utf-8")
        (root / "sources/lis/BOE-A-2014-12328.md").write_text(SOURCE_LIS, encoding="utf-8")
        (root / "src/lirpf/mod_a.catala_en.md").write_text(MODULE, encoding="utf-8")
        (root / "src/lirpf/tests/test_mod_a.catala_en.md").write_text(TEST_MODULE, encoding="utf-8")
        (root / "docs/ADR/001-art24.md").write_text(ADR, encoding="utf-8")
        self.write_manifest()

    def manifest(self) -> dict:
        return {
            "source_repo": "https://example.invalid/legalize-es",
            "norms": [
                {
                    "id": LIRPF,
                    "boe_id": "BOE-A-2006-20764",
                    "tax_year": 2026,
                    "local_path": "sources/lirpf/BOE-A-2006-20764.md",
                    "commit": COMMIT,
                    "sha256": digest(self.root / "sources/lirpf/BOE-A-2006-20764.md"),
                },
                {
                    "id": LIS,
                    "boe_id": "BOE-A-2014-12328",
                    "tax_year": 2026,
                    "local_path": "sources/lis/BOE-A-2014-12328.md",
                    "commit": COMMIT,
                    "sha256": digest(self.root / "sources/lis/BOE-A-2014-12328.md"),
                },
            ],
        }

    def write_manifest(self) -> None:
        (self.root / "sources/MANIFEST.json").write_text(
            json.dumps(self.manifest()), encoding="utf-8"
        )

    def build_snapshot(self, label: str = "base") -> dict:
        registry = normative_impact.Registry(self.root / "_target" / "normative_registry")
        snapshot = normative_impact.build_snapshot(self.root, label, registry)
        normative_impact.write_json(registry.snapshot_path(label), snapshot)
        return snapshot

    def event(self, **overrides) -> dict:
        base = {
            "kind": "grafo",
            "boe_id": "BOE-A-2006-20764",
            "article": "24",
            "tax_year": 2026,
            "source_commit": COMMIT,
            "evidence": ["sources/lirpf/BOE-A-2006-20764.md:9 art. 24"],
            "review_required": False,
            "payload": {},
        }
        base.update(overrides)
        return base

    def event_lis(self, **overrides) -> dict:
        base = self.event(
            boe_id="BOE-A-2014-12328",
            evidence=["sources/lis/BOE-A-2014-12328.md:9 art. 24"],
        )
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


def roles_of(outputs) -> list[str]:
    return [task["role"] for task in tasks_of(outputs)]


class R2TestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = Repo(self.root)
        self.queue = self.root / lg_cola.QUEUE_REL
        self.registry = self.root / lg_cola.REGISTRY_REL

    # -- versionado ---------------------------------------------------------------------------

    def test_version_incluye_la_norma(self) -> None:
        """El commit fijado es del fichero: sin la norma en la versión, dos normas colisionan."""
        lirpf = lg_cola.version_of(LIRPF, COMMIT, "art-24", 2026)
        lis = lg_cola.version_of(LIS, COMMIT, "art-24", 2026)
        self.assertNotEqual(lirpf, lis)
        self.assertEqual(lirpf, lg_cola.version_of(LIRPF, COMMIT, "art-24", 2026))
        self.assertNotEqual(lirpf, lg_cola.version_of(LIRPF, COMMIT, "art-24", 2027))

    def test_dos_normas_con_el_mismo_commit_no_comparten_registro_ni_tareas(self) -> None:
        outputs = lg_cola.run(
            self.root, [self.repo.event(), self.repo.event_lis()], apply=True
        )
        self.assertEqual(actions(outputs).count("bloqueo"), 0)
        registry = json.loads(self.registry.read_text(encoding="utf-8"))
        claves = sorted(registry["evidencias"])
        self.assertEqual(claves, [f"{LIRPF}#art-24", f"{LIS}#art-24"])
        for clave, entry in sorted(registry["evidencias"].items()):
            self.assertEqual(len(entry["versions"]), 1, clave)
            version = entry["versions"][0]
            self.assertEqual(version["estado"], "vigente")
            self.assertTrue(version["tareas"], clave)
            # Cada versión apunta solo a las tareas de su norma: ni una de la otra.
            self.assertTrue(all(f"LG19-{clave.split('#')[0]}-" in t for t in version["tareas"]))

    def test_apply_dos_veces_es_idempotente(self) -> None:
        first = lg_cola.run(self.root, [self.repo.event()], apply=True)
        queue_before = self.queue.read_text(encoding="utf-8")
        registry_before = self.registry.read_text(encoding="utf-8")
        second = lg_cola.run(self.root, [self.repo.event()], apply=True)
        self.assertTrue(actions(first))
        self.assertEqual(set(actions(second)), {"sin_cambios"})
        self.assertEqual(self.queue.read_text(encoding="utf-8"), queue_before)
        self.assertEqual(self.registry.read_text(encoding="utf-8"), registry_before)

    # -- filtros y separación revisión / ejecución --------------------------------------------

    def test_sin_destino_no_crea_ejecucion_y_escala_a_revision(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event()])
        self.assertEqual(roles_of(outputs), ["planner", "auditor"])
        payload = outputs[0]["payload"]
        self.assertEqual(
            payload["filtros"], ["correccion_sin_destino", "revision_por_defecto"]
        )
        self.assertEqual(payload["motivo_revision"], "sin_destino_ejecutable")
        # El sobre conserva la decisión de la entrada: la escala se informa, no se reescribe.
        self.assertIs(outputs[0]["review_required"], False)
        auditor = tasks_of(outputs)[1]
        self.assertEqual(auditor["files_owned"], [f"docs/ticket_reports/{auditor['ticket']}__auditor.json"])
        self.assertEqual(auditor["depends_on"], [tasks_of(outputs)[0]["id"]])

    def test_sin_destino_y_revision_pedida_no_duplica_la_revision(self) -> None:
        outputs = lg_cola.run(self.root, [self.repo.event(review_required=True)])
        self.assertEqual(roles_of(outputs), ["planner", "auditor"])
        payload = outputs[0]["payload"]
        self.assertEqual(payload["filtros"], ["correccion_sin_destino"])
        self.assertEqual(payload["motivo_revision"], "revision_pedida")
        self.assertIs(outputs[0]["review_required"], True)

    def test_impacto_declarado_por_el_evento_da_destino(self) -> None:
        """Sin instantánea del registro, la arista del propio evento nombra el módulo y el fichero."""
        event = self.repo.event(
            evidence=[
                "sources/lirpf/BOE-A-2006-20764.md:9 art. 24",
                "src/lirpf/mod_a.catala_en.md:42 cita «art. 24» (ambito_del_modulo)",
            ],
            payload={"destino": "module:Mod_a", "tipo": "cita"},
        )
        outputs = lg_cola.run(self.root, [event])
        payload = outputs[0]["payload"]
        self.assertTrue(payload["impacto"]["disponible"])
        self.assertIsNone(payload["impacto"]["instantanea"])
        self.assertEqual(payload["impacto"]["motivo"], "impacto_declarado_en_evento")
        coder = next(task for task in tasks_of(outputs) if task["role"] == "coder")
        self.assertEqual(coder["files_owned"], ["src/lirpf/mod_a.catala_en.md"])
        self.assertTrue(any("modulo:src/lirpf/mod_a.catala_en.md" in item for item in outputs[0]["evidence"]))

    def test_destino_de_un_modulo_desconocido_no_inventa_fichero(self) -> None:
        event = self.repo.event(payload={"destino": "module:No_existe"})
        outputs = lg_cola.run(self.root, [event])
        self.assertEqual(roles_of(outputs), ["planner", "auditor"])
        self.assertEqual(outputs[0]["payload"]["filtros"], ["correccion_sin_destino", "revision_por_defecto"])

    def test_la_instantanea_manda_sobre_lo_que_declara_el_evento(self) -> None:
        self.repo.build_snapshot("base")
        event = self.repo.event(
            evidence=["sources/lirpf/BOE-A-2006-20764.md:9 art. 24"],
            payload={"destino": "module:Mod_a"},
        )
        outputs = lg_cola.run(self.root, [event])
        payload = outputs[0]["payload"]
        self.assertEqual(payload["impacto"]["instantanea"], "base")
        self.assertIsNone(payload["impacto"]["motivo"])
        self.assertIn("Mod_a", payload["impacto"]["modules"])

    def test_regresion_solo_con_tests_citados_y_correccion_previa(self) -> None:
        con_tests = lg_cola.run(
            self.root,
            [self.repo.event(evidence=[
                "sources/lirpf/BOE-A-2006-20764.md:9 art. 24",
                "src/lirpf/mod_a.catala_en.md:42 cita «art. 24»",
                "src/lirpf/tests/test_mod_a.catala_en.md:3 cita «art. 24»",
            ])],
        )
        # Los destinos son código fiscal (`src/…`): además del auditor que ya pedía el test, la
        # cola escala a revisión aunque el evento no la pida.
        self.assertEqual(roles_of(con_tests), ["planner", "auditor", "coder", "fuzz"])
        fuzz = tasks_of(con_tests)[-1]
        coder = next(task for task in tasks_of(con_tests) if task["role"] == "coder")
        self.assertEqual(fuzz["files_owned"], ["src/lirpf/tests/test_mod_a.catala_en.md"])
        self.assertEqual(fuzz["depends_on"], [coder["id"]])

        sin_tests = lg_cola.run(
            self.root, [self.repo.event(payload={"targets": ["src/lirpf/mod_a.catala_en.md"]})]
        )
        self.assertEqual(roles_of(sin_tests), ["planner", "auditor", "coder"])
        self.assertEqual(
            sin_tests[0]["payload"]["filtros"],
            ["regresion_sin_destino", lg_cola.FILTRO_CODIGO_SIN_REVISION],
        )

    def test_prioridad_de_la_correccion_depende_del_impacto(self) -> None:
        modulo = lg_cola.run(
            self.root, [self.repo.event(payload={"targets": ["src/lirpf/mod_a.catala_en.md"]})]
        )
        coder = next(task for task in tasks_of(modulo) if task["role"] == "coder")
        self.assertEqual(coder["priority"], scheduler.PRIORITY_FIX)

        documento = lg_cola.run(
            self.root,
            [self.repo.event(payload={"targets": ["docs/glossary_proposals/LG19-art24.md"]})],
        )
        coder = next(task for task in tasks_of(documento) if task["role"] == "coder")
        self.assertEqual(coder["priority"], scheduler.PRIORITY_BACKFILL)
        self.assertEqual(coder["files_owned"], ["docs/glossary_proposals/LG19-art24.md"])

    # -- encargo (brief) ----------------------------------------------------------------------

    def test_el_encargo_va_en_brief_y_cita_la_fuente(self) -> None:
        outputs = lg_cola.run(
            self.root,
            [self.repo.event(payload={"targets": ["src/lirpf/mod_a.catala_en.md"]})],
        )
        for task in tasks_of(outputs):
            self.assertTrue(task["brief"].strip())
            self.assertEqual(task["feedback"], "")
            self.assertIn("sources/lirpf/BOE-A-2006-20764.md", task["brief"])
        by_role = {task["role"]: task for task in tasks_of(outputs)}
        self.assertEqual(set(by_role), {"planner", "auditor", "coder"})
        self.assertIn("src/lirpf/mod_a.catala_en.md", by_role["coder"]["brief"])
        self.assertIn("Planner", by_role["planner"]["brief"])

    def test_el_encargo_recorta_la_evidencia_y_dice_cuantas_quedan(self) -> None:
        evidence = [f"sources/lirpf/BOE-A-2006-20764.md:{line} art. 24" for line in range(1, 15)]
        outputs = lg_cola.run(self.root, [self.repo.event(evidence=evidence)])
        brief = tasks_of(outputs)[0]["brief"]
        self.assertIn("evidencia (14)", brief)
        self.assertIn("… y 6 más", brief)

    # -- dependencias -------------------------------------------------------------------------

    def test_dependencia_entre_evidencias_se_enlaza_si_la_tarea_existe(self) -> None:
        primero = lg_cola.run(
            self.root,
            [self.repo.event_lis(evidence=[
                "sources/lis/BOE-A-2014-12328.md:9 art. 24",
                "src/lirpf/mod_a.catala_en.md:42 cita «art. 24»",
            ])],
            apply=True,
        )
        coder_lis = next(task for task in tasks_of(primero) if task["role"] == "coder")
        segundo = lg_cola.run(
            self.root,
            [self.repo.event(
                payload={
                    "targets": ["src/lirpf/mod_a.catala_en.md"],
                    "depends_on": [f"{LIS}#art-24"],
                }
            )],
            apply=True,
        )
        payload = segundo[0]["payload"]
        self.assertEqual(payload["dependencias_sin_tarea"], [])
        coder = next(task for task in tasks_of(segundo) if task["role"] == "coder")
        self.assertIn(coder_lis["id"], coder["depends_on"])

    def test_dependencia_sin_tarea_se_informa_y_no_deja_id_colgante(self) -> None:
        outputs = lg_cola.run(
            self.root,
            [self.repo.event(
                payload={
                    "targets": ["src/lirpf/mod_a.catala_en.md"],
                    "depends_on": [f"{LIS}#art-24"],
                }
            )],
        )
        payload = outputs[0]["payload"]
        self.assertEqual(payload["dependencias_sin_tarea"], [f"{LIS}#art-24"])
        by_role = {task["role"]: task for task in tasks_of(outputs)}
        # La corrección espera al Planner y, por ser código fiscal, también al auditor.
        self.assertEqual(
            by_role["coder"]["depends_on"],
            [by_role["planner"]["id"], by_role["auditor"]["id"]],
        )

    def test_el_guardian_rompe_el_ciclo_y_lo_dice(self) -> None:
        uno = scheduler.Task(id="t1:coder:v1", role="coder", ticket="t1", phase="P4")
        dos = scheduler.Task(id="t2:coder:v1", role="coder", ticket="t2", phase="P4")
        uno.depends_on = [dos.id]
        dos.depends_on = [uno.id]
        specs = [({"id": "t1", "filtros": []}, [uno]), ({"id": "t2", "filtros": []}, [dos])]
        removed = lg_cola.break_cycles(specs)
        self.assertEqual(len(removed), 1)
        self.assertFalse(uno.depends_on and dos.depends_on)
        self.assertTrue(
            any(lg_cola.FILTRO_DEPENDENCIA_CICLICA in spec["filtros"] for spec, _ in specs)
        )


class AuditTestCase(unittest.TestCase):
    """La auditoría de calidad: recuentos, duplicados, evidencia y muestreo reproducible."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = Repo(self.root)

    def registry(self, tasks) -> dict:
        """Registro mínimo que declara la causa (`kind`) de cada tarea."""
        return {
            "schema": lg_cola.REGISTRY_SCHEMA,
            "evidencias": {
                "LIRPF#art-24": {
                    "versions": [
                        {
                            "version": "vabc",
                            "kind": "grafo",
                            "estado": "vigente",
                            "tareas": [task.id for task in tasks],
                        }
                    ]
                }
            },
        }

    def test_recuentos_por_causa_y_por_rol(self) -> None:
        lg_cola.run(
            self.root,
            [self.repo.event(payload={"targets": ["src/lirpf/mod_a.catala_en.md"]})],
            apply=True,
        )
        tasks = lg_cola.read_queue(self.root / lg_cola.QUEUE_REL)
        registry = json.loads((self.root / lg_cola.REGISTRY_REL).read_text(encoding="utf-8"))
        audit = lg_cola.audit_queue(tasks, registry)
        self.assertEqual(audit["total"], 3)
        self.assertEqual(audit["por_rol"], {"auditor": 1, "coder": 1, "planner": 1})
        self.assertEqual(audit["por_causa"]["origen"], {"grafo": 3})
        self.assertEqual(audit["por_causa"]["sin_registro"], 0)
        self.assertEqual(
            audit["por_causa"]["origen_por_rol"]["grafo"],
            {"auditor": 1, "coder": 1, "planner": 1},
        )
        self.assertEqual(audit["por_causa"]["estado_evidencia"], {"vigente": 3})

    def test_detecta_duplicados_ejecucion_sin_destino_y_revision_sobre_codigo(self) -> None:
        duplicada = scheduler.Task(
            id="LG19-LIRPF-art-24-2026:coder:v1", role="coder", ticket="LG19-LIRPF-art-24-2026",
            phase="P4", priority=scheduler.PRIORITY_FIX, files_owned=[],
        )
        gemela = scheduler.Task(
            id="LG19-LIRPF-art-24-2026:coder:v1", role="coder", ticket="LG19-LIRPF-art-24-2026",
            phase="P4", priority=scheduler.PRIORITY_FIX, files_owned=[],
        )
        regresion = scheduler.Task(
            id="LG19-LIRPF-art-30-2026:fuzz:v1", kind="mechanical", role="fuzz",
            ticket="LG19-LIRPF-art-30-2026", phase="F3", files_owned=[],
        )
        auditor = scheduler.Task(
            id="LG19-LIRPF-art-24-2026:auditor:v1", role="auditor",
            ticket="LG19-LIRPF-art-24-2026", phase="F2",
            files_owned=["src/lirpf/mod_a.catala_en.md"],
        )
        tasks = [duplicada, gemela, regresion, auditor]
        audit = lg_cola.audit_queue(tasks, {"evidencias": {}})
        self.assertEqual(audit["duplicados"]["ids_repetidos"], 1)
        self.assertEqual(audit["irrelevantes"]["ejecucion_sin_destino"], {"coder": 2, "fuzz": 1})
        self.assertEqual(audit["irrelevantes"]["regresion_sin_tests"], 1)
        self.assertEqual(len(audit["separacion"]["revision_toca_codigo"]), 1)
        self.assertEqual(audit["sin_evidencia"]["total"], 4)
        self.assertEqual(audit["por_causa"]["sin_registro"], 4)

    def test_muestreo_estratificado_reproducible_e_insensible_al_orden(self) -> None:
        tasks = [
            scheduler.Task(
                id=f"LG19-LIRPF-art-{n}-2026:coder:v1", role="coder",
                ticket=f"LG19-LIRPF-art-{n}-2026", phase="P4",
            )
            for n in range(1, 26)
        ]
        primero = lg_cola.audit_queue(tasks, {"evidencias": {}}, sample=3)
        segundo = lg_cola.audit_queue(list(reversed(tasks)), {"evidencias": {}}, sample=3)
        self.assertEqual(primero["muestreo"], segundo["muestreo"])
        self.assertEqual(primero["muestreo"]["estratos"], {"coder|sin_registro": 25})
        muestra = primero["muestreo"]["muestra"]["coder|sin_registro"]
        self.assertEqual(len(muestra), 3)
        esperado = sorted(
            (task.id for task in tasks), key=lambda task_id: normative_impact.sha256_text(task_id)
        )[:3]
        self.assertEqual([item["id"] for item in muestra], esperado)
        sin_muestra = lg_cola.audit_queue(tasks, {"evidencias": {}}, sample=0)
        self.assertEqual(sin_muestra["muestreo"]["muestra"]["coder|sin_registro"], [])

    def test_audit_por_cli(self) -> None:
        lg_cola.run(
            self.root,
            [self.repo.event(payload={"targets": ["src/lirpf/mod_a.catala_en.md"]})],
            apply=True,
        )
        command = [sys.executable, str(REPO / "scripts/lg_cola.py"), "audit", "--root", str(self.root)]
        result = subprocess.run(command, capture_output=True, text=True, timeout=120)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["schema"], "quod.lg.cola.audit/1")
        self.assertEqual(payload["total"], 3)
        text = subprocess.run(
            [*command, "--format", "text"], capture_output=True, text=True, timeout=120
        )
        self.assertEqual(text.returncode, 0, text.stderr)
        self.assertIn("cola LG19 auditada: 3 tarea(s)", text.stdout)


if __name__ == "__main__":
    unittest.main()
