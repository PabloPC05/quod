"""Tests independientes de la revisión y la integración de la segunda ronda LG19.

Estos tests **no** son de ninguno de los siete agentes de la ronda: son del revisor que integra
`origin/feat/lg19-r2-{contrato,flujo,cola,auditoria,cobertura,ci,simplifica}`. Su trabajo es
comprobar, sobre el repo mínimo de juguete de siempre, tres cosas que ningún módulo puede
certificar de sí mismo:

1. **Lo que la línea promete de extremo a extremo.** Una reforma que el `monitor` identifica por sí
   misma —un candidato descargado en su estado derivado, sin inyectar el evento a mano— tiene que
   producir impacto en `grafo` y tareas en `cola`. El repo de juguete tiene una ley, un módulo que
   cita su art. 24 y un test que cubre ese scope; nada más.
2. **Lo que no puede prometer.** Un precepto que ningún fichero menciona no genera ticket, y un
   artículo que el monitor no ha detectado como cambiado no genera tarea. Las dos cosas se prueban
   con su control inverso (`--include-uncited`, el artículo vecino) para que el test no sea vacío.
3. **La disciplina del contrato común.** Los seis módulos exponen `run(root, events)`, devuelven
   eventos de ocho campos, son deterministas, no escriben fuera de su estado derivado y no mutan la
   historia del flujo (salvo `auditoria`, que lo declara y el integrador recorta).

**Sin red, sin Catala y sin tocar `sources/`, `src/` ni ninguna cola viva.** Cada test construye su
repo en un `TemporaryDirectory` y pasa las rutas reales de `scripts/` como `scripts_dir`, así que
ejercita los seis módulos de verdad sobre un corpus de mentira.

Estos tests están escritos para la línea **ya cerrada**: en el commit base
`ef1140a1` (punta de `origin/feat/lg19-integracion`) los de la clase `ReformaAImpactoTestCase`
fallan, porque el `monitor` publica `payload.change` y el precepto suelto (`art-24`) mientras que
`lg_grafo` exige `payload.cambio` y la clave del registro (`LEY_A#art-24`). Esa es precisamente la
prueba «sin cambios / con cambios»: el mismo fichero, ejecutado sobre el base y sobre la rama
integrada, tiene que pasar de rojo a verde. El detalle está en `docs/lg_revision_r2.md`.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_auditoria  # noqa: E402
import lg_backlog  # noqa: E402
import lg_cola  # noqa: E402
import lg_grafo  # noqa: E402
import lg_integracion  # noqa: E402
import lg_monitor  # noqa: E402
import lg_temporal  # noqa: E402
import normative_impact  # noqa: E402
import wave2c_scheduler  # noqa: E402

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"

COMMIT_A = "a" * 40
COMMIT_B = "b" * 40
BOE_ID = "BOE-A-2020-0001"
SOURCE_REL = "sources/ley_a.md"
MODULE_REL = "src/lirpf/base_liquidable.catala_en.md"
TEST_REL = "src/lirpf/tests/test_base_liquidable.catala_en.md"

EVENT_KEYS = {
    "kind",
    "boe_id",
    "article",
    "tax_year",
    "source_commit",
    "evidence",
    "review_required",
    "payload",
}

#: La ley fijada. El art. 24 tiene dos apartados; el 25 remite al 24.
LEY_A = r"""---
title: "Ley 1/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0001"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
---

# Ley 1/2020, de 1 de enero, de prueba

###### Artículo 24. Base liquidable.

1\. La base liquidable se obtiene aplicando las reducciones aprobadas por la Comunidad.

2\. En las adquisiciones por título de donación, la base liquidable coincidirá con la imponible.

###### Artículo 25. Tipo aplicable.

El tipo aplicable se fija en el artículo 24 de esta Ley.
"""

#: La misma ley con el art. 24.1 reformado y el art. 25 intacto. Es lo que "publica" el BOE.
LEY_A_REFORMADA = LEY_A.replace(
    "1\\. La base liquidable se obtiene aplicando las reducciones aprobadas por la Comunidad.",
    "1\\. La base liquidable se obtiene aplicando las reducciones aprobadas por la Comunidad y el\n"
    "límite del 10 por ciento del valor catastral.",
)

#: El módulo copia el art. 24 y lo modela en un scope: la cita llega al `rule` y al `module`.
MODULE = r"""> Module Base_liquidable

# Copiado de la ley

Texto copiado de `sources/ley_a.md` con su commit.

## Artículo 24. Base liquidable.

El art. 24 fija la base liquidable del impuesto.

```catala-metadata
declaration scope Base_liquidable:
  # Art. 24.
  output base content money
```

```catala
scope Base_liquidable:
  definition base equals 0
```
"""

#: El test del módulo: `cubre` el scope para que el impacto llegue también al test.
MODULE_TEST = r"""> Module Test_base_liquidable

# Test del módulo

```catala-metadata
declaration scope Test_base_liquidable:
  output passed content boolean
```

```catala
scope Test_base_liquidable:
  definition passed equals
    Base_liquidable.base = 0
```
"""

COVERAGE = """# Matriz de cobertura normativa

| Norma | Artículo | Descripción | Módulo Catala | Estado | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Ley 1/2020` | art. 24 | Base liquidable | `src/lirpf/base_liquidable.catala_en.md` | pendiente | — |
"""


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree_digests(root: Path, *relative: str) -> dict[str, str]:
    """Huella de cada fichero versionado de las rutas indicadas, para comparar antes/después."""
    out: dict[str, str] = {}
    for rel in relative:
        base = root / rel
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_file():
                out[path.relative_to(root).as_posix()] = digest(path)
    return out


class ToyRepo:
    """Repo mínimo de la línea: una ley, un módulo que la cita y su test.

    Nada de `sources/` ni `src/` reales: todo vive en el `TemporaryDirectory` del test.
    """

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "src" / "lirpf" / "tests").mkdir(parents=True)
        (root / "docs").mkdir(parents=True)
        (root / SOURCE_REL).write_text(LEY_A, encoding="utf-8")
        (root / MODULE_REL).write_text(MODULE, encoding="utf-8")
        (root / TEST_REL).write_text(MODULE_TEST, encoding="utf-8")
        (root / "docs" / "COVERAGE.md").write_text(COVERAGE, encoding="utf-8")
        self.manifest = {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [
                {
                    "id": "LEY_A",
                    "boe_id": BOE_ID,
                    "title": "Ley 1/2020, de 1 de enero, de prueba",
                    "tax_year": 2026,
                    "local_path": SOURCE_REL,
                    "commit": COMMIT_A,
                    "sha256": digest(root / SOURCE_REL),
                    "bytes": (root / SOURCE_REL).stat().st_size,
                }
            ],
        }
        self.write_manifest()

    def write_manifest(self) -> None:
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(self.manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def paths(self, state: str = "_target/lg_monitor") -> lg_monitor.Paths:
        return lg_monitor.resolve_paths(self.root, state)

    def publish_reform(self, state: str = "_target/lg_monitor") -> None:
        """Deja en el estado derivado un candidato reformado, como lo dejaría `download`.

        El monitor lo lee como cualquier otra descarga: el evento de reforma lo produce él, no el
        test. Es la diferencia entre probar el flujo y probar una inyección de eventos.
        """
        paths = self.paths(state)
        paths.candidates.mkdir(parents=True, exist_ok=True)
        candidate = paths.candidates / f"{BOE_ID}.md"
        candidate.write_text(LEY_A_REFORMADA, encoding="utf-8")
        normative_impact.write_json(
            paths.candidates_index,
            {
                "schema": lg_monitor.SCHEMA,
                "entries": {
                    BOE_ID: {
                        "boe_id": BOE_ID,
                        "path": f"candidates/{BOE_ID}.md",
                        "sha256": hashlib.sha256(LEY_A_REFORMADA.encode("utf-8")).hexdigest(),
                        "commit": COMMIT_B,
                        "fetched_at": "2026-12-01T00:00:00Z",
                        "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2020-0001",
                    }
                },
            },
        )

    def monitor(self, events: list[dict] | None = None, state: str = "_target/lg_monitor") -> list[dict]:
        return lg_monitor.run(self.root, events or [], state_dir=self.paths(state).state)


def reform_events(repo: ToyRepo) -> list[dict]:
    """Los eventos de reforma que el monitor emite por sí mismo, sin tocarlos."""
    return [
        event
        for event in repo.monitor()
        if (event.get("payload") or {}).get("code") == "cambio_articulo"
    ]


def impact_events(events: list[dict]) -> list[dict]:
    return [event for event in events if (event.get("payload") or {}).get("tipo") == "impacto"]


def tasks(events: list[dict]) -> list[dict]:
    return [
        event["payload"]["tarea"]
        for event in events
        if (event.get("payload") or {}).get("accion") == "tarea"
    ]


class RevisionTestCase(unittest.TestCase):
    """Base de los tests: un repo de juguete limpio por test."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = ToyRepo(self.root)

    def assertContractEvent(self, event: dict) -> None:
        self.assertIsInstance(event, dict)
        self.assertTrue(
            EVENT_KEYS <= set(event),
            f"faltan claves del contrato: {sorted(EVENT_KEYS - set(event))}",
        )
        self.assertIsInstance(event["kind"], str)
        self.assertTrue(event["kind"])
        self.assertIsInstance(event["evidence"], list)
        for item in event["evidence"]:
            self.assertIsInstance(item, str)
        # `review_required` es una decisión, no un dato que falte: nunca `null`.
        self.assertIsInstance(event["review_required"], bool)
        self.assertIsInstance(event["payload"], dict)
        if event["tax_year"] is not None:
            self.assertIsInstance(event["tax_year"], int)
            self.assertNotIsInstance(event["tax_year"], bool)


# --------------------------------------------------------------------------- contrato común


class ContratoComunTestCase(RevisionTestCase):
    """Lo que tiene que valer antes y después de la ronda: el contrato de los seis módulos."""

    def test_los_seis_modulos_existen_y_exponen_run(self) -> None:
        for kind in lg_integracion.KINDS:
            with self.subTest(kind=kind):
                path = SCRIPTS / f"lg_{kind}.py"
                self.assertTrue(path.is_file(), f"falta {path.name}")
                module, _, error = lg_integracion.load_module(SCRIPTS, kind)
                self.assertIsNone(error, error)
                self.assertIsNotNone(module)
                self.assertTrue(callable(getattr(module, "run", None)))

    def test_la_firma_run_acepta_root_y_events(self) -> None:
        for kind in lg_integracion.KINDS:
            with self.subTest(kind=kind):
                module, _, error = lg_integracion.load_module(SCRIPTS, kind)
                self.assertIsNone(error, error)
                errors, _warnings = lg_integracion.check_signature(module.run)
                self.assertEqual(errors, [], f"`lg_{kind}.run` incumple la firma")

    def test_los_eventos_de_cada_modulo_cumplen_los_ocho_campos(self) -> None:
        self.repo.publish_reform()
        monitor_events = self.repo.monitor()
        self.assertTrue(monitor_events, "el monitor no emitió nada sobre el candidato")

        produced = {
            "monitor": monitor_events,
            "temporal": lg_temporal.run(self.root, monitor_events),
            "grafo": lg_grafo.run(self.root, monitor_events, cache=False),
            "auditoria": lg_auditoria.run(self.root, []),
            "backlog": lg_backlog.run(self.root, monitor_events),
            "cola": lg_cola.run(self.root, monitor_events),
        }
        for kind, events in produced.items():
            with self.subTest(kind=kind):
                self.assertIsInstance(events, list)
                for event in events:
                    self.assertContractEvent(event)

    def test_el_integrador_no_encuentra_errores_de_contrato_en_la_historia(self) -> None:
        self.repo.publish_reform()
        monitor_events = self.repo.monitor()
        history = (
            monitor_events
            + lg_temporal.run(self.root, monitor_events)
            + lg_grafo.run(self.root, monitor_events, cache=False)
            + lg_backlog.run(self.root, monitor_events)
            + lg_cola.run(self.root, monitor_events)
        )
        issues = lg_integracion.validate_events(history, allowed=lg_integracion.ALL_EVENT_KINDS)
        errors, _warnings = lg_integracion.split_issues(issues)
        self.assertEqual([issue.render() for issue in errors], [])

    def test_la_etapa_cola_no_escribe_fuera_de_su_directorio(self) -> None:
        """La cola adapta y simula; con `apply` solo escribe en `_target/lg_cola/`.

        `/` no se toca, ninguna cola viva se abre y `sources/`/`src/` quedan byte a byte iguales.
        """
        self.repo.publish_reform()
        events = reform_events(self.repo)
        before = tree_digests(self.root, "sources", "src", "docs")

        lg_cola.run(self.root, events, apply=True)

        after = tree_digests(self.root, "sources", "src", "docs")
        self.assertEqual(before, after, "la cola escribió en sources/, src/ o docs/")

    def test_la_cola_se_niega_a_escribir_en_una_cola_viva(self) -> None:
        """Una ruta dentro de `sources/` o `src/` es un error de uso, no una cola."""
        (self.root / "sources" / "viva").mkdir(parents=True, exist_ok=True)
        with self.assertRaises(ValueError):
            lg_cola.run(
                self.root,
                [],
                apply=True,
                queue_path=self.root / "sources" / "viva" / "queue.json",
            )


# ------------------------------------------------------------------- reforma → impacto → tarea


class ReformaAImpactoTestCase(RevisionTestCase):
    """La promesa de la línea: una reforma del monitor llega a impacto y a tarea.

    Estas pruebas son el motivo de la ronda: en el base fallan, porque la interfaz
    `monitor → grafo` no estaba cerrada (clave `change` frente a `cambio`, y precepto suelto
    frente a clave del registro). No inyectan ningún evento: el candidato lo pone el test y el
    evento lo emite `lg_monitor.run`.
    """

    def test_la_reforma_del_monitor_produce_impacto_en_el_grafo(self) -> None:
        self.repo.publish_reform()
        events = reform_events(self.repo)

        self.assertEqual(len(events), 1, "el monitor debería detectar un único artículo cambiado")
        self.assertEqual(events[0]["article"], "art-24")

        grafo = lg_grafo.run(self.root, events, cache=False)
        impactos = impact_events(grafo)

        self.assertTrue(
            impactos,
            "la reforma que identifica el monitor no produjo ni un evento de impacto en `grafo`; "
            "la interfaz monitor → grafo sigue abierta",
        )
        nodos = {event["payload"]["nodo"] for event in impactos}
        self.assertIn("module:Base_liquidable", nodos)
        for event in impactos:
            self.assertIn("art-24", event["article"])
            self.assertContractEvent(event)

    def test_el_impacto_es_transitivo_y_no_solo_la_cita_directa(self) -> None:
        """El impacto baja del módulo a sus reglas, no se queda en la arista de la cita.

        En el corpus real la cadena llega más lejos: `LIRPF_35_2006#art-24` alcanza 419 nodos, 82 de
        ellos tests (`test:src/lirpf/tests/test_*.catala_en.md`) y con `profundidad` 1 y 2. Aquí se
        fija la parte que el repo de juguete puede demostrar sin arrastrar 34 s de corpus real: que
        el precepto se cualifica con su fuente y que el impacto desciende a las reglas del módulo,
        no solo a su nombre.
        """
        self.repo.publish_reform()
        grafo = lg_grafo.run(self.root, reform_events(self.repo), cache=False)
        impactos = impact_events(grafo)

        self.assertTrue(impactos)
        tipos = {event["payload"]["tipo_nodo"] for event in impactos}
        self.assertIn("modulo", tipos, "el impacto no alcanza el módulo que cita el precepto")
        self.assertIn("regla", tipos, "el impacto no desciende del módulo a sus reglas")
        for event in impactos:
            # La clave del registro, no el precepto suelto del monitor.
            self.assertEqual(event["article"], "LEY_A#art-24")
            self.assertTrue(event["evidence"], "un impacto sin evidencia no se puede auditar")

    def test_la_reforma_produce_la_tarea_correcta_en_la_cola(self) -> None:
        """La reforma entra en la cola con su ticket, y sin destino no se inventa ejecución.

        El repo de juguete no tiene instantánea del registro normativo, así que la cola no puede
        saber qué ficheros corregir. La ronda 2 lo trata como lo que es —una revisión pendiente— en
        vez de crear una corrección y una regresión sin ficheros: `planner` y `auditor` sí, `coder`
        y `fuzz` no, y el motivo queda escrito.
        """
        self.repo.publish_reform()
        events = reform_events(self.repo)

        cola = lg_cola.run(self.root, events, apply=True)
        creadas = tasks(cola)

        self.assertTrue(creadas, f"la reforma no dejó tareas en la cola: {cola}")
        for tarea in creadas:
            self.assertEqual(tarea["ticket"], "LG19-LEY_A-art-24-2026")
            self.assertTrue(tarea["id"].startswith("LG19-LEY_A-art-24-2026:"))
            if tarea["kind"] == "agent":
                self.assertTrue(
                    tarea["branch"].startswith("lg19/LG19-LEY_A-art-24-2026/"),
                    f"{tarea['id']} no declara rama propia",
                )
            # El Planner entra listo; el resto espera a su dependencia anterior.
            esperado = "READY" if tarea["role"] == "planner" else "BLOCKED"
            self.assertEqual(tarea["state"], esperado, tarea["id"])
            if tarea["role"] == "planner":
                self.assertEqual(tarea["depends_on"], [])
            else:
                self.assertTrue(tarea["depends_on"], f"{tarea['id']} no declara dependencia")

        self.assertEqual({tarea["role"] for tarea in creadas}, {"planner", "auditor"})
        self.assertNotIn(
            "coder", {tarea["role"] for tarea in creadas}, "se encoló una corrección sin destino"
        )
        filtros = {filtro for event in cola for filtro in event["payload"].get("filtros") or []}
        self.assertIn("correccion_sin_destino", filtros)

    def test_con_destino_declarado_la_correccion_si_se_encola(self) -> None:
        """Control inverso del filtro: si el evento dice qué ficheros tocar, la corrección existe.

        El evento declara el módulo que cita el precepto (`targets`) y el test que lo cubre
        (`tests`), que es exactamente lo que el grafo de impacto sabe y la cola no puede adivinar
        sin instantánea. Sin esta mitad, el test anterior pasaría también con una cola que no
        encola nada nunca.
        """
        self.repo.publish_reform()
        evento = reform_events(self.repo)[0]
        con_destino = dict(
            evento,
            payload=dict(evento["payload"], targets=[MODULE_REL], tests=[TEST_REL]),
        )

        cola = lg_cola.run(self.root, [con_destino], apply=True)
        roles = {tarea["role"] for tarea in tasks(cola)}

        self.assertEqual(roles, {"planner", "auditor", "coder", "fuzz"})
        coder = next(tarea for tarea in tasks(cola) if tarea["role"] == "coder")
        self.assertEqual(coder["files_owned"], [MODULE_REL])
        fuzz = next(tarea for tarea in tasks(cola) if tarea["role"] == "fuzz")
        self.assertEqual(fuzz["files_owned"], [TEST_REL])

    def test_el_articulo_vecino_no_genera_tarea(self) -> None:
        """Control de falsos positivos: el monitor solo cambió el art. 24, no el 25."""
        self.repo.publish_reform()
        cola = lg_cola.run(self.root, reform_events(self.repo), apply=True)
        for tarea in tasks(cola):
            self.assertNotIn(
                "art-25", tarea["id"], "se encoló un artículo que el monitor no declaró cambiado"
            )

    def test_el_integrador_lee_las_dos_formas_de_retorno(self) -> None:
        """Unos módulos devuelven lo suyo y otros la historia acumulada. Las dos valen.

        La tercera lectura —devolver la historia sin añadir nada, que es lo que hace `auditoria`
        cuando no encuentra hallazgos— **no** puede contar como «todo es nuevo»: duplicaría la
        historia del flujo y las cifras del informe mentirían.
        """
        historia = [{"kind": "monitor", "n": 1}, {"kind": "temporal", "n": 2}]
        nuevo = {"kind": "grafo", "n": 3}

        self.assertEqual(lg_integracion.new_events([nuevo], historia, len(historia)), [nuevo])
        self.assertEqual(
            lg_integracion.new_events(historia + [nuevo], historia, len(historia)), [nuevo]
        )
        self.assertEqual(
            lg_integracion.new_events(list(historia), historia, len(historia)),
            [],
            "una etapa acumuladora que no añade nada duplica la historia del flujo",
        )

    def test_una_auditoria_acumuladora_no_duplica_la_historia(self) -> None:
        """`auditoria` extiende la lista en el sitio: el integrador solo puede contar lo añadido."""
        self.repo.publish_reform()
        seed = reform_events(self.repo)
        antes = [dict(event) for event in seed]

        producido = lg_auditoria.run(self.root, list(seed))
        añadido = lg_integracion.new_events(producido, seed, len(seed))

        self.assertEqual(
            [event["kind"] for event in añadido],
            ["auditoria"] * len(añadido),
            "el integrador se atribuyó eventos de la historia que no eran de la etapa",
        )
        self.assertEqual(
            len(producido),
            len(seed) + len(añadido),
            "lo añadido no cuadra con lo devuelto",
        )
        # Y la historia que se le entregó al módulo no se toca por detrás: el integrador compara
        # antes/después sobre su propia copia.
        self.assertEqual(antes, [dict(event) for event in seed])

    def test_el_flujo_encadena_las_seis_etapas_y_no_finge_una_traza(self) -> None:
        """Las seis etapas corren, y el flujo **no** se llama completo si la traza no llega.

        El repo de juguete traza reforma → impacto → tareas, pero su inventario no produce ticket
        (la mención del módulo no se atribuye a la norma), así que la cadena no se cierra hasta la
        tarea por su ticket. La ronda 2 lo dice con `sin_trazabilidad` en vez de `completo`: un
        flujo que no puede enseñar la traza entera no es un éxito. El `completo` de verdad se
        comprueba sobre el corpus real con `lg_integracion.py simulate` (ver `docs/lg_revision_r2.md`).
        """
        self.repo.publish_reform()
        seed = reform_events(self.repo)
        report = lg_integracion.run_pipeline(
            self.root, seed, scripts_dir=SCRIPTS, synthetic=False
        )

        for etapa in report["etapas"]:
            with self.subTest(etapa=etapa["kind"]):
                self.assertEqual(etapa["status"], "ejecutada", etapa["errors"])
                self.assertEqual(etapa["errors"], [])
        self.assertEqual(report["pendientes"], [])

        traza = report["trazabilidad"]
        self.assertEqual(traza["reformas"], 1)
        fila = traza["filas"][0]
        self.assertGreater(fila["impacto"], 0, "la reforma no llegó al impacto")
        self.assertTrue(fila["en_cola"], "la reforma no llegó a una tarea en la cola")
        self.assertEqual(fila["tickets"], [], "el inventario del juguete no debe producir ticket")

        self.assertEqual(
            report["estado"],
            "sin_trazabilidad",
            "el flujo se declara completo sin cerrar la traza hasta la tarea por su ticket",
        )
        self.assertNotEqual(report["estado"], "completo")


# ------------------------------------------------------------------------ inventario

class InventarioTestCase(RevisionTestCase):
    """El inventario no inventa trabajo: un precepto que nadie cita no es un ticket."""

    def test_un_precepto_sin_citar_no_genera_ticket(self) -> None:
        inventario = lg_backlog.inventory(self.root, [])
        self.assertEqual(
            inventario["tickets"],
            [],
            "el inventario generó tickets para preceptos que ningún fichero menciona",
        )
        self.assertEqual(inventario["counts"]["preceptos"], 2)
        self.assertEqual(inventario["counts"]["sin_citar"], 2)

    def test_el_control_inverso_si_los_incluye(self) -> None:
        """Sin este control, el test anterior pasaría también con un inventario vacío."""
        con_todos = lg_backlog.inventory(self.root, [], include_uncited=True)
        self.assertEqual(len(con_todos["tickets"]), 2)
        self.assertEqual(lg_backlog.inventory(self.root, [])["tickets"], [])

    def test_los_tickets_no_se_duplican(self) -> None:
        inventario = lg_backlog.inventory(self.root, [], include_uncited=True)
        claves = [
            ((ticket.get("norm") or {}).get("id"), (ticket.get("precepto") or {}).get("id"))
            for ticket in inventario["tickets"]
        ]
        self.assertEqual(len(claves), len(set(claves)), "hay tickets repetidos")
        for norm_id, precepto_id in claves:
            self.assertIsNotNone(norm_id)
            self.assertIsNotNone(precepto_id)

    def test_el_inventario_declara_sus_limites(self) -> None:
        inventario = lg_backlog.inventory(self.root, [])
        self.assertTrue(inventario["limits"], "el inventario no declara ningún límite")
        self.assertTrue(
            any("no genera ticket" in limite for limite in inventario["limits"]),
            "no se documenta que un precepto sin citar no genera ticket",
        )


# ------------------------------------------------------------------- determinismo e idempotencia


class DeterminismoTestCase(RevisionTestCase):
    """La misma entrada da la misma salida, y repetir no duplica tareas."""

    def test_los_modulos_son_deterministas(self) -> None:
        self.repo.publish_reform()
        events = reform_events(self.repo)

        def once() -> str:
            grafo = lg_grafo.run(self.root, events, cache=False)
            cola = lg_cola.run(self.root, events)
            backlog = lg_backlog.run(self.root, events)
            return json.dumps([grafo, cola, backlog], ensure_ascii=False, sort_keys=True)

        self.assertEqual(once(), once(), "dos pasadas con la misma entrada dan resultados distintos")

    def test_reenviar_la_misma_reforma_no_duplica_tareas(self) -> None:
        self.repo.publish_reform()
        events = reform_events(self.repo)

        primera = lg_cola.run(self.root, events, apply=True)
        segunda = lg_cola.run(self.root, events, apply=True)

        self.assertTrue(tasks(primera))
        self.assertEqual(
            [event["payload"]["accion"] for event in segunda],
            ["sin_cambios"] * len(segunda),
            "el reenvío creó tareas nuevas en lugar de deduplicar",
        )
        cola = json.loads((self.root / "_target" / "lg_cola" / "queue.json").read_text("utf-8"))
        ids = [tarea["id"] for tarea in cola["tasks"]]
        self.assertEqual(len(ids), len(set(ids)), "la cola tiene identificadores repetidos")
        self.assertEqual(len(ids), len(tasks(primera)), "la cola tiene tareas de más")

    def test_dos_commits_para_la_misma_clave_es_una_duda_no_una_carrera(self) -> None:
        """Dos huellas fijadas distintas para la misma clave: se bloquean los dos."""
        self.repo.publish_reform()
        original = reform_events(self.repo)[0]
        sha256 = self.repo.manifest["norms"][0]["sha256"]
        otro = dict(original, source_commit=sha256)

        cola = lg_cola.run(self.root, [original, otro])
        acciones = [event["payload"]["accion"] for event in cola]
        self.assertEqual(acciones, ["bloqueo", "bloqueo"])
        for event in cola:
            self.assertTrue(event["payload"]["motivos"])
        self.assertEqual(tasks(cola), [])

    def test_un_commit_no_fijado_bloquea_su_evento_y_solo_ese(self) -> None:
        self.repo.publish_reform()
        bueno = reform_events(self.repo)[0]
        malo = dict(bueno, source_commit="f" * 40)

        cola = lg_cola.run(self.root, [bueno, malo])
        acciones = [event["payload"]["accion"] for event in cola]
        self.assertEqual(acciones.count("bloqueo"), 1)
        bloqueado = next(e for e in cola if e["payload"]["accion"] == "bloqueo")
        self.assertTrue(
            any("commit_no_fijado" in motivo for motivo in bloqueado["payload"]["motivos"])
        )
        self.assertTrue(tasks(cola), "el evento válido no dejó ninguna tarea")


# ------------------------------------------------------------------- la puerta de la CI


class PuertaCiTestCase(RevisionTestCase):
    """La puerta de la CI tiene que conocer los estados que publica el flujo.

    `feat/lg19-r2-flujo` añade `sin_reforma` y `sin_trazabilidad` al informe;
    `feat/lg19-r2-ci` juzgaba cualquier estado distinto de `completo` como «desconocido» y lo
    convertía en fallo. Las dos ramas son correctas por separado y juntas dejaban la puerta en rojo
    por un estado que sí está clasificado. Este test fija el reparto: los dos estados nuevos valen
    lo mismo que `incompleto` —aviso fuera del contexto estricto, fallo dentro— y un estado que
    nadie publica sigue siendo un error siempre.
    """

    def _informe(self, estado: str) -> dict:
        return {
            "schema": "quod.lg19.integracion/1",
            "estado": estado,
            "etapas": [],
            "resumen": {},
            "cola_artefactos": [{"kind": "cola", "ruta": "queue.json", "existe": True, "tareas": 1}],
            "pendientes": [],
            "evidencia": {
                "modo": "estructural",
                "totales": {},
                "findings": [],
                "eventos_sin_evidencia": [],
            },
        }

    def test_los_estados_del_flujo_no_cierra_son_aviso_sin_contexto_estricto(self) -> None:
        import lg_ci_r2

        for estado in ("sin_reforma", "sin_trazabilidad"):
            with self.subTest(estado=estado):
                errors, warnings = lg_ci_r2.flow_problems(self._informe(estado), strict=False)
                self.assertEqual(errors, [], errors)
                self.assertTrue(
                    any("traza" in line or "reforma" in line for line in warnings), warnings
                )

    def test_los_estados_del_flujo_no_cierra_son_fallo_en_contexto_estricto(self) -> None:
        import lg_ci_r2

        for estado in ("sin_reforma", "sin_trazabilidad"):
            with self.subTest(estado=estado):
                errors, _warnings = lg_ci_r2.flow_problems(self._informe(estado), strict=True)
                self.assertTrue(errors, f"{estado} pasó la puerta estricta")

    def test_un_estado_que_nadie_publica_sigue_siendo_error(self) -> None:
        import lg_ci_r2

        for estado in ("casi", "completo_pero_no"):
            with self.subTest(estado=estado):
                errors, _warnings = lg_ci_r2.flow_problems(self._informe(estado), strict=False)
                self.assertTrue(any("desconocido" in line for line in errors), errors)

    def test_un_flujo_completo_sin_tareas_sigue_siendo_error(self) -> None:
        import lg_ci_r2

        informe = self._informe("completo")
        informe["cola_artefactos"] = []
        errors, _warnings = lg_ci_r2.flow_problems(informe, strict=False)
        self.assertTrue(any("ni una tarea" in line for line in errors), errors)


# ----------------------------------------------------------------------------- evidencias


class EvidenciaTestCase(RevisionTestCase):
    """La evidencia se clasifica con su gramática: no se adorna ni se da por verificada."""

    def setUp(self) -> None:
        super().setUp()
        self.repo.publish_reform()
        eventos = reform_events(self.repo)
        self.assertTrue(eventos)
        self.evento = eventos[0]

    def test_una_ruta_del_repo_verifica_por_forma(self) -> None:
        evento = dict(self.evento, evidence=[SOURCE_REL, f"{MODULE_REL}:3 sección «Texto legal»"])
        validacion = lg_integracion.validate_evidence(
            self.root, [evento], mode="estructural"
        )
        self.assertTrue(validacion["ok"], validacion["findings"])
        self.assertEqual(validacion["totales"]["forma_ok"], 2)

    def test_en_modo_fijado_la_fuente_del_manifest_verifica_de_verdad(self) -> None:
        evento = dict(self.evento, evidence=[SOURCE_REL])
        validacion = lg_integracion.validate_evidence(self.root, [evento], mode="fijada")
        self.assertTrue(validacion["manifest"])
        self.assertEqual(validacion["totales"]["ok"], 1)

    def test_una_ruta_inexistente_solo_se_ve_en_modo_fijado(self) -> None:
        """`estructural` comprueba la forma; `fijada`, que el fichero exista y esté fijado.

        Documentarlo con un test importa: la simulación corre en `estructural`, así que su
        `evidencia_ok` **no** dice que el fichero exista. Es un límite declarado, no un fallo.
        """
        evento = dict(self.evento, evidence=[SOURCE_REL, "sources/no_existe.md"])

        estructural = lg_integracion.validate_evidence(
            self.root, [evento], mode="estructural"
        )
        self.assertEqual(estructural["totales"]["ruta_ausente"], 0)
        self.assertEqual(estructural["totales"]["forma_ok"], 2)

        fijada = lg_integracion.validate_evidence(self.root, [evento], mode="fijada")
        self.assertEqual(fijada["totales"]["ruta_ausente"], 1)
        self.assertFalse(fijada["ok"])

    def test_una_evidencia_de_prosa_no_verifica(self) -> None:
        evento = dict(self.evento, evidence=["me lo dijo un compañero"])
        validacion = lg_integracion.validate_evidence(
            self.root, [evento], mode="estructural"
        )
        self.assertEqual(validacion["totales"]["sin_esquema"], 1)
        self.assertFalse(validacion["ok"])

    def test_la_evidencia_del_monitor_es_prosa_no_verificable(self) -> None:
        """`lg_monitor` escribe «fuente fijada: sources/…»; la gramática toma el primer token.

        El primer token es `fuente`, no la ruta, así que la evidencia del monitor no se puede
        verificar y su evento queda pendiente de revisión. Es un desajuste de contrato entre los
        dos módulos, no un fallo del verificador: se reporta, no se maquilla.
        """
        validacion = lg_integracion.validate_evidence(
            self.root, [self.evento], mode="estructural"
        )
        self.assertGreater(validacion["totales"]["sin_esquema"], 0)
        self.assertFalse(validacion["ok"])
        self.assertTrue(
            any(
                finding["evidence"].startswith("fuente fijada: sources/")
                for finding in validacion["findings"]
            ),
            "no se ha clasificado la evidencia de prosa del monitor",
        )

    def test_el_modo_estructural_no_finge_haber_leido_el_manifest(self) -> None:
        estructural = lg_integracion.validate_evidence(
            self.root, [self.evento], mode="estructural"
        )
        self.assertFalse(estructural["manifest"])
        self.assertEqual(estructural["modo"], "estructural")


def sin_revision(repo: ToyRepo, **payload: object) -> dict:
    """La reforma del monitor con `review_required` apagado, como la emite el `monitor`.

    El `monitor` publica `review_required=False` para un cambio de artículo: la revisión no la pide
    él. Que el cambio toque o no código fiscal lo sabe la cola, mirando los destinos.
    """
    repo.publish_reform()
    evento = reform_events(repo)[0]
    return dict(
        evento,
        review_required=False,
        payload=dict(evento["payload"], **payload),
    )


def por_rol(cola: list[dict]) -> dict[str, dict]:
    return {tarea["role"]: tarea for tarea in tasks(cola)}


class CodigoFiscalTestCase(RevisionTestCase):
    """Un cambio normativo sobre `src/` no se ejecuta hasta que la revisión es efectiva.

    La cola aislada de la ronda encolaba 190 correcciones sobre `src/` cuyo evento no pedía
    revisión: la corrección nacía `BLOCKED` esperando solo al Planner y se ejecutaba sin auditoría.
    La regla que se prueba aquí es la que lo cierra, con su control inverso para que no sea una
    regla que bloquea todo.
    """

    def test_una_reforma_sobre_codigo_fiscal_obliga_a_revision(self) -> None:
        evento = sin_revision(self.repo, targets=[MODULE_REL], tests=[TEST_REL])
        cola = lg_cola.run(self.root, [evento], apply=True)

        tareas = por_rol(cola)
        self.assertEqual(set(tareas), {"planner", "auditor", "coder", "fuzz"})
        auditor = tareas["auditor"]
        coder = tareas["coder"]
        self.assertEqual(auditor["state"], "BLOCKED")
        self.assertEqual(coder["state"], "BLOCKED")
        self.assertIn(auditor["id"], coder["depends_on"])
        self.assertIn(MODULE_REL, coder["files_owned"])

        payload = cola[0]["payload"]
        self.assertEqual(payload["motivo_revision"], lg_cola.FILTRO_CODIGO_SIN_REVISION)
        self.assertIn(lg_cola.FILTRO_CODIGO_SIN_REVISION, payload["filtros"])

    def test_el_control_inverso_un_destino_fuera_de_src_no_obliga(self) -> None:
        """Sin `src/` no hay escala: la regla mira el destino, no el módulo que la ejecuta."""
        evento = sin_revision(
            self.repo, targets=["docs/glossary_proposals/LG19-art24.md"], tests=[]
        )
        cola = lg_cola.run(self.root, [evento], apply=True)

        tareas = por_rol(cola)
        self.assertEqual(set(tareas), {"planner", "coder"})
        self.assertEqual(tareas["coder"]["depends_on"], [tareas["planner"]["id"]])
        self.assertEqual(
            tareas["coder"]["files_owned"], ["docs/glossary_proposals/LG19-art24.md"]
        )
        self.assertEqual(cola[0]["payload"]["filtros"], ["regresion_sin_destino"])
        self.assertIsNone(cola[0]["payload"]["motivo_revision"])

    def test_el_sobre_no_cambia_lo_que_el_evento_declaro(self) -> None:
        """`review_required` sigue contando lo que dijo el evento; la escala va en `payload`."""
        evento = sin_revision(self.repo, targets=[MODULE_REL], tests=[TEST_REL])
        cola = lg_cola.run(self.root, [evento], apply=True)

        self.assertIs(cola[0]["review_required"], False)
        for tarea in tasks(cola):
            self.assertEqual(tarea["ticket"], "LG19-LEY_A-art-24-2026")

    def test_la_revision_pendiente_mantiene_la_correccion_bloqueada(self) -> None:
        """`unblock()` es la otra mitad: con el auditor sin fusionar, la corrección no se libera.

        Se llama a la puerta real del *scheduler* (`wave2c_scheduler…unblock`) sobre las tareas
        leídas de la cola; lo único que se sustituye es su `note`, que solo escribe trazas.
        """
        evento = sin_revision(self.repo, targets=[MODULE_REL], tests=[TEST_REL])
        lg_cola.run(self.root, [evento], apply=True)
        tareas = lg_cola.read_queue(self.root / lg_cola.QUEUE_REL)

        apuntes: list[str] = []

        class _Traza:
            def note(self, task, message: str) -> None:
                apuntes.append(f"{task.id}: {message}")

        for tarea in tareas:
            if tarea.role == "planner":
                tarea.state = "MERGED"
        wave2c_scheduler.Scheduler.unblock(_Traza(), tareas)
        estados = {tarea.role: tarea.state for tarea in tareas}
        # El auditor sí queda listo con su Planner fusionado; la corrección no, porque espera la
        # revisión y la revisión no está fusionada.
        self.assertEqual(estados["auditor"], "READY")
        self.assertEqual(estados["coder"], "BLOCKED", "la corrección se liberó sin revisión efectiva")
        self.assertEqual(estados["fuzz"], "BLOCKED")

        for tarea in tareas:
            if tarea.role in ("planner", "auditor"):
                tarea.state = "MERGED"
        wave2c_scheduler.Scheduler.unblock(_Traza(), tareas)
        estados = {tarea.role: tarea.state for tarea in tareas}
        self.assertEqual(estados["coder"], "READY", "la corrección no se liberó con la revisión hecha")
        self.assertEqual(estados["fuzz"], "BLOCKED", "la regresión se liberó sin su corrección")
        self.assertTrue(any("coder" in apunte for apunte in apuntes))


class LanzabilidadTestCase(RevisionTestCase):
    """La cola se mide, se encola y se audita; arrancarla es otra cosa y se prueba aparte."""

    def _tareas_de_una_reforma(self, **payload: object) -> list:
        evento = sin_revision(self.repo, targets=[MODULE_REL], tests=[TEST_REL], **payload)
        lg_cola.run(self.root, [evento], apply=True)
        return lg_cola.read_queue(self.root / lg_cola.QUEUE_REL)

    def test_el_scheduler_no_localiza_un_ticket_lg19(self) -> None:
        """La prueba del bloqueo, hecha con la función real y sin arrancar nada."""
        with self.assertRaises(RuntimeError) as caja:
            wave2c_scheduler.find_ticket(self.root, "LG19-LEY_A-art-24-2026")
        self.assertIn("no está en docs/wave*_backlog/*.json", str(caja.exception))

    def test_la_cola_no_se_declara_ejecutable_sin_ticket_en_los_fragmentos(self) -> None:
        informe = lg_cola.launchability(self.root, self._tareas_de_una_reforma())

        self.assertEqual(informe["veredicto"], "no")
        self.assertEqual(informe["ticket_probado"], "LG19-LEY_A-art-24-2026")
        self.assertEqual(informe["ejecutables"], 0)
        self.assertIn("no está en docs/wave*_backlog/*.json", informe["motivo"])
        self.assertEqual(informe["prueba"], "wave2c_scheduler.find_ticket")

    def test_sin_raiz_el_informe_no_finge_haber_probado(self) -> None:
        informe = lg_cola.launchability(None, self._tareas_de_una_reforma())

        self.assertEqual(informe["veredicto"], "sin_comprobar")
        self.assertIn("sin `root`", informe["motivo"])
        self.assertIsNone(informe["ejecutables"])

    def test_el_informe_de_auditoria_publica_el_veredicto(self) -> None:
        tareas = self._tareas_de_una_reforma()
        registro = json.loads((self.root / lg_cola.REGISTRY_REL).read_text(encoding="utf-8"))

        audit = lg_cola.audit_queue(tareas, registro, sample=1, root=self.root)
        self.assertEqual(audit["lanzable"]["veredicto"], "no")
        self.assertEqual(audit["separacion"]["ejecucion_toca_src_sin_revision"], 0)
        self.assertEqual(audit["por_rol"]["auditor"], 1)

        sin_raiz = lg_cola.audit_queue(tareas, registro, sample=0)
        self.assertEqual(sin_raiz["lanzable"]["veredicto"], "sin_comprobar")

        # El resumen de texto lo dice con la misma claridad que el JSON: nadie tiene que leer el
        # informe crudo para enterarse de que esta cola no se arranca.
        resumen = lg_cola.format_audit(audit)
        self.assertIn("lanzable: no", resumen)
        self.assertIn("no está en docs/wave*_backlog/*.json", resumen)

    def test_la_prueba_no_arranca_agentes_ni_escribe(self) -> None:
        tareas = self._tareas_de_una_reforma()
        antes = sorted(
            ruta.relative_to(self.root).as_posix()
            for ruta in self.root.rglob("*")
            if ruta.is_file()
        )
        huellas = tree_digests(self.root, "_target/lg_cola", "sources", "src", "docs")
        pid = os.getpid()

        lg_cola.launchability(self.root, tareas)

        despues = sorted(
            ruta.relative_to(self.root).as_posix()
            for ruta in self.root.rglob("*")
            if ruta.is_file()
        )
        self.assertEqual(antes, despues, "la prueba de lanzabilidad ha escrito en el repo de juguete")
        self.assertEqual(huellas, tree_digests(self.root, "_target/lg_cola", "sources", "src", "docs"))
        self.assertEqual(os.getpid(), pid)
        self.assertFalse((self.root / "_target" / "wave_state_dev.json").exists())

    def test_la_regresion_hereda_la_puerta_a_traves_de_la_correccion(self) -> None:
        """El `fuzz` no espera al auditor directamente: espera a la corrección, que sí lo espera.

        La revisión no se salta por la puerta de atrás: si el `coder` no está fusionado, la
        regresión tampoco se libera.
        """
        evento = sin_revision(self.repo, targets=[MODULE_REL], tests=[TEST_REL])
        cola = lg_cola.run(self.root, [evento], apply=True)

        tareas = por_rol(cola)
        self.assertEqual(tareas["fuzz"]["depends_on"], [tareas["coder"]["id"]])
        self.assertIn(tareas["auditor"]["id"], tareas["coder"]["depends_on"])
        self.assertEqual(tareas["coder"]["state"], "BLOCKED")
        self.assertEqual(tareas["fuzz"]["state"], "BLOCKED")


class EventosSinEvidenciaTestCase(RevisionTestCase):
    """Los diagnósticos sin evidencia se cuentan aparte y no son evidencia de nada.

    El flujo de la ronda deja ocho eventos con `evidence: []`: tres diagnósticos de `temporal`
    (redacción, fases, retroactividad), una agregación de `auditoria` por severidad y cuatro
    bloqueos de `cola`. Ninguno de los ocho cita una fuente ni un commit, así que ninguno puede
    abrir una corrección. Se prueba con la forma de esos eventos, no con su texto.
    """

    def diagnostico(self, kind: str, **payload: object) -> dict:
        return {
            "kind": kind,
            "boe_id": None,
            "article": None,
            "tax_year": None,
            "source_commit": None,
            "evidence": [],
            "review_required": True,
            "payload": dict(payload),
        }

    def test_ningun_diagnostico_sin_evidencia_abre_ejecucion(self) -> None:
        eventos = [
            self.diagnostico("temporal", redaccion={"estado": "sin revisar"}, fases=[], lagunas=[]),
            self.diagnostico("temporal", retroactividad={"disponible": False}, consulta=None),
            self.diagnostico("auditoria", por_severidad={"alta": 0}, por_clase={}, concepto=""),
            self.diagnostico("cola", accion="bloqueo", motivos=["sin destino"]),
        ]
        cola = lg_cola.run(self.root, eventos, apply=True)

        self.assertTrue(cola)
        self.assertEqual(
            {evento["payload"]["accion"] for evento in cola}, {"bloqueo"}, "un diagnóstico abrió trabajo"
        )
        for evento in cola:
            self.assertIn("sin_evidencia", " ".join(evento["payload"]["motivos"]))
            self.assertIn("commit_invalido", " ".join(evento["payload"]["motivos"]))
        self.assertEqual(tasks(cola), [])
        self.assertFalse((self.root / lg_cola.QUEUE_REL).exists(), "se escribió una cola desde un diagnóstico")

    def test_la_misma_reforma_sin_evidencia_no_abre_trabajo(self) -> None:
        """El control del anterior: lo que bloquea es la falta de evidencia, no la forma del evento."""
        self.repo.publish_reform()
        evento = reform_events(self.repo)[0]
        self.assertTrue(tasks(lg_cola.run(self.root, [evento])), "la reforma del monitor no abre trabajo")

        mutilado = dict(evento, evidence=[], source_commit=None)
        cola = lg_cola.run(self.root, [mutilado], apply=True)

        self.assertEqual(tasks(cola), [])
        motivos = " ".join(cola[0]["payload"]["motivos"])
        self.assertIn("sin_evidencia", motivos)
        self.assertIn("commit_invalido", motivos)


if __name__ == "__main__":
    unittest.main()
