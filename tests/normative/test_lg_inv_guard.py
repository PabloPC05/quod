"""Tests de `scripts/lg_inv_guard.py`: medida del árbol, guardia externa y validación.

La guardia no es un componente de la línea, así que estos tests no construyen el flujo: fijan las
decisiones que la guardia toma **antes** de mirar un informe y las que toma con uno delante.

1. **La medida es del árbol, no del proceso raíz**: `parse_ps` tolera líneas rotas, `descendants`
   sigue los `ppid` y `tree_rss_mb` suma solo los descendientes del hijo, no el resto de la máquina.
2. **La guardia corta de verdad**: un hijo que pasa del tope muere con `SIGKILL` y la ejecución sale
   `4`, no con el código del hijo. Un hijo que cabe conserva su código. Una guardia que no puede
   medir tampoco da verde (`medicion_rota`).
3. **Las precondiciones bloquean, no suponen**: presión alta, memoria insuficiente, swap en uso o
   plataforma que no publica la presión dejan la validación en `bloqueado`.
4. **Un eje no hereda el verde de otro**: cada promesa (contratos, cobertura, `source_id`,
   `fichero:línea`, idempotencia, planificador, recortes) se mide por su cuenta, y un informe que
   falta deja su eje `pendiente`.
5. **Un recorte no se llama corpus**: un piloto con `alcance: "subconjunto"` nunca sale
   `acreditado`, diga lo que diga el resto del informe.
6. **La validación va en secuencia y de una en una**: los tres pasos se ejecutan en orden bajo la
   guardia y un `flock` ya tomado bloquea el arranque en vez de esperar.
"""

from __future__ import annotations

import fcntl
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_inv_guard as guard  # noqa: E402

#: Integrador de mentira: escribe el informe que le manda `plan.json`, apunta la llamada y sale con
#: el código que `plan.json` diga. Así se fija la orquestación de la guardia, no el contenido de los
#: once componentes reales.
STUB = '''\
"""Integrador de mentira para los tests de la guardia."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
plan = json.loads((HERE / "plan.json").read_text(encoding="utf-8"))
argv = sys.argv[1:]
command = next(item for item in argv if item in ("contract", "pilot", "simulate"))
(HERE / "llamadas.log").open("a", encoding="utf-8").write(" ".join(argv) + "\\n")
payload = plan.get(command) or {}
out = argv[argv.index("--out") + 1] if "--out" in argv else None
text = json.dumps(payload, ensure_ascii=False)
if out:
    Path(out).write_text(text, encoding="utf-8")
else:
    sys.stdout.write(text)
sys.exit(int(plan.get("codes", {}).get(command, 0)))
'''


def good_pilot(**overrides: object) -> dict:
    """Un informe de piloto con los siete ejes en verde; cada test rompe el que le toca."""

    report = {
        "estado": "completo",
        "ok": True,
        "alcance": "corpus",
        "resumen": {
            "normas": 44,
            "preceptos": 120,
            "apartados": 340,
            "eventos": 900,
            "sin_atribucion": 0,
            "identificadores_irresolubles": 0,
            "evidencia": {"fijada": 800, "manifest": 90, "estructurada": 10, "prosa": 0},
        },
        "inventario": {"filas": 340, "nuevas_en_segunda": 0, "duplicados": 0},
        "doble_pasada": {
            "estable": True,
            "determinista": True,
            "eventos_pasada_1": 900,
            "eventos_pasada_2": 900,
        },
        "planner": {"tareas": 340},
        "t3": {"tareas": 340, "enviadas": 0},
        "bloqueos": [],
    }
    report.update(overrides)
    return report


def good_contract() -> dict:
    return {"kinds": [{"kind": "xml", "ok": True}], "pendientes": [], "incumplen": []}


def good_recorte() -> dict:
    return {"alcance": "subconjunto", "limite_eventos": 20}


class ParsePsTest(unittest.TestCase):
    def test_parse_ps_descarta_lo_que_no_es_una_fila(self) -> None:
        table = guard.parse_ps("  100     1  2048\nbasura\n  101   100\n 102 100 4096\n")
        self.assertEqual(table, {100: (1, 2048), 102: (100, 4096)})

    def test_descendants_sigue_los_ppid(self) -> None:
        table = {100: (1, 10), 101: (100, 10), 102: (101, 10), 200: (1, 10)}
        self.assertEqual(guard.descendants(table, 100), {100, 101, 102})

    def test_tree_rss_suma_solo_el_arbol(self) -> None:
        table = {100: (1, 10_240), 101: (100, 20_480), 102: (101, 5_120), 200: (1, 999_999)}
        mb, count = guard.tree_rss_mb(100, table=table)
        self.assertEqual(count, 3)
        self.assertAlmostEqual(mb, 35_840 / 1024, places=3)

    def test_tree_rss_de_un_pid_que_ya_no_esta(self) -> None:
        mb, count = guard.tree_rss_mb(424_242, table={1: (0, 10)})
        self.assertEqual((mb, count), (0.0, 1))


class MemoryTest(unittest.TestCase):
    def test_parse_memory_pressure(self) -> None:
        text = (
            "The system has 25769803776 (1572864 pages with a page size of 16384).\n"
            "System-wide memory free percentage: 44%\n"
        )
        parsed = guard.parse_memory_pressure(text)
        self.assertEqual(parsed["total_mb"], 24576.0)
        self.assertEqual(parsed["libre_porcentaje"], 44)

    def test_parse_swapusage(self) -> None:
        self.assertEqual(
            guard.parse_swapusage("total = 0.00M  used = 12.50M  free = 0.00M  (encrypted)"), 12.5
        )
        self.assertEqual(
            guard.parse_swapusage("total = 2.00G  used = 1.25G  free = 0.75G  (encrypted)"), 1280.0
        )
        self.assertIsNone(guard.parse_swapusage("no hay cifras"))

    def _memoria(self, **overrides: object) -> dict:
        memoria = {
            "total_mb": 24576.0,
            "libre_porcentaje": 45,
            "disponible_mb": 11059.2,
            "swap_usado_mb": 0.0,
            "presion_conocida": True,
        }
        memoria.update(overrides)
        return memoria

    def test_precondiciones_verdes(self) -> None:
        pre = guard.evaluar_precondiciones(self._memoria(), limite_mb=2048)
        self.assertTrue(pre["ok"])
        self.assertEqual(pre["bloqueos"], [])
        self.assertEqual(pre["limites"]["disponible_minimo_mb"], 4096.0)

    def test_presion_alta_bloquea(self) -> None:
        pre = guard.evaluar_precondiciones(self._memoria(libre_porcentaje=12), limite_mb=2048)
        self.assertFalse(pre["ok"])
        self.assertIn("presión de memoria alta", " ".join(pre["bloqueos"]))

    def test_memoria_insuficiente_bloquea(self) -> None:
        pre = guard.evaluar_precondiciones(
            self._memoria(disponible_mb=1000.0), limite_mb=2048
        )
        self.assertFalse(pre["ok"])
        self.assertIn("memoria disponible insuficiente", " ".join(pre["bloqueos"]))

    def test_swap_en_uso_bloquea(self) -> None:
        pre = guard.evaluar_precondiciones(self._memoria(swap_usado_mb=64.0), limite_mb=2048)
        self.assertFalse(pre["ok"])
        self.assertIn("swap en uso", " ".join(pre["bloqueos"]))

    def test_plataforma_sin_presion_no_supone(self) -> None:
        """En una plataforma sin `memory_pressure` no se puede afirmar que la presión sea normal."""

        pre = guard.evaluar_precondiciones(
            self._memoria(presion_conocida=False, libre_porcentaje=None), limite_mb=2048
        )
        self.assertFalse(pre["ok"])
        self.assertIn("no publica la presión", " ".join(pre["bloqueos"]))


class EjesTest(unittest.TestCase):
    def test_todos_verdes(self) -> None:
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=good_pilot(),
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual({name: eje["estado"] for name, eje in ejes.items()}, {
            "contratos": "ok",
            "cobertura": "ok",
            "source_id": "ok",
            "fichero_linea": "ok",
            "idempotencia": "ok",
            "planificador": "ok",
            "recortes": "ok",
        })

    def test_informe_ausente_deja_pendiente(self) -> None:
        ejes = guard.evaluar_ejes(
            contrato=None, piloto=None, recorte=None, codigos={}, normas_esperadas=44
        )
        self.assertEqual({eje["estado"] for eje in ejes.values()}, {"pendiente"})

    def test_cobertura_incompleta_falla(self) -> None:
        piloto = good_pilot()
        piloto["resumen"]["normas"] = 40
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=piloto,
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["cobertura"]["estado"], "fallo")
        self.assertIn("40", ejes["cobertura"]["detalle"])

    def test_evento_sin_source_id_falla(self) -> None:
        piloto = good_pilot()
        piloto["resumen"]["sin_atribucion"] = 4
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=piloto,
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["source_id"]["estado"], "fallo")

    def test_evidencia_en_prosa_falla(self) -> None:
        piloto = good_pilot()
        piloto["resumen"]["evidencia"]["prosa"] = 7
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=piloto,
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["fichero_linea"]["estado"], "fallo")
        self.assertIn("7", ejes["fichero_linea"]["detalle"])

    def test_doble_pasada_inestable_falla(self) -> None:
        piloto = good_pilot()
        piloto["doble_pasada"]["estable"] = False
        piloto["inventario"]["nuevas_en_segunda"] = 3
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=piloto,
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["idempotencia"]["estado"], "fallo")
        self.assertIn("3 fila", ejes["idempotencia"]["detalle"])

    def test_tarea_de_t3_enviada_falla(self) -> None:
        piloto = good_pilot()
        piloto["t3"]["enviadas"] = 1
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=piloto,
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["planificador"]["estado"], "fallo")
        self.assertIn("T3 real", ejes["planificador"]["detalle"])

    def test_sin_proyeccion_falla(self) -> None:
        piloto = good_pilot()
        piloto["planner"]["tareas"] = 0
        piloto["t3"]["tareas"] = 0
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=piloto,
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["planificador"]["estado"], "fallo")

    def test_contrato_incompleto_falla(self) -> None:
        contrato = {"kinds": [], "pendientes": ["scheduler"], "incumplen": []}
        ejes = guard.evaluar_ejes(
            contrato=contrato,
            piloto=good_pilot(),
            recorte=good_recorte(),
            codigos={"contrato": 3, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["contratos"]["estado"], "fallo")

    def test_recorte_que_cierra_como_corpus_falla(self) -> None:
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=good_pilot(),
            recorte=good_recorte(),
            codigos={"contrato": 0, "piloto": 0, "recorte": 0},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["recortes"]["estado"], "fallo")
        self.assertIn("no acredita", ejes["recortes"]["detalle"])

    def test_recorte_que_no_se_declara_subconjunto_falla(self) -> None:
        ejes = guard.evaluar_ejes(
            contrato=good_contract(),
            piloto=good_pilot(),
            recorte={"alcance": "corpus", "limite_eventos": 20},
            codigos={"contrato": 0, "piloto": 0, "recorte": 3},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["recortes"]["estado"], "fallo")


class EstadoTest(unittest.TestCase):
    def _ejes(self, estado: str = "ok") -> dict:
        return {"x": {"estado": estado, "detalle": ""}}

    def test_todo_verde_y_corpus_acredita(self) -> None:
        estado, bloqueos = guard._estado_global(
            self._ejes(), guardia_rota=False, alcance_piloto="corpus", codigo_piloto=0
        )
        self.assertEqual((estado, bloqueos), ("acreditado", []))

    def test_la_guardia_manda(self) -> None:
        estado, _ = guard._estado_global(
            self._ejes(), guardia_rota=True, alcance_piloto="corpus", codigo_piloto=0
        )
        self.assertEqual(estado, "guardia_excedida")

    def test_un_recorte_nunca_acredita(self) -> None:
        estado, bloqueos = guard._estado_global(
            self._ejes(), guardia_rota=False, alcance_piloto="subconjunto", codigo_piloto=3
        )
        self.assertEqual(estado, "bloqueado")
        self.assertIn("no acredita", " ".join(bloqueos))

    def test_un_eje_pendiente_bloquea(self) -> None:
        estado, _ = guard._estado_global(
            self._ejes("pendiente"), guardia_rota=False, alcance_piloto="corpus", codigo_piloto=0
        )
        self.assertEqual(estado, "bloqueado")

    def test_un_eje_en_fallo_es_fallido(self) -> None:
        estado, _ = guard._estado_global(
            self._ejes("fallo"), guardia_rota=False, alcance_piloto="corpus", codigo_piloto=0
        )
        self.assertEqual(estado, "fallido")

    def test_piloto_que_revienta_sin_eje_es_fallido(self) -> None:
        estado, _ = guard._estado_global(
            self._ejes(), guardia_rota=False, alcance_piloto="corpus", codigo_piloto=1
        )
        self.assertEqual(estado, "fallido")

    def test_piloto_pendiente_sin_eje_es_bloqueado(self) -> None:
        estado, _ = guard._estado_global(
            self._ejes(), guardia_rota=False, alcance_piloto="corpus", codigo_piloto=3
        )
        self.assertEqual(estado, "bloqueado")


class GuardiaRealTest(unittest.TestCase):
    """La guardia con hijos de verdad: lo que se prueba aquí es el corte, no la simulación."""

    def test_propaga_el_codigo_del_hijo(self) -> None:
        run = guard.run_guarded(
            [sys.executable, "-c", "import sys; sys.exit(7)"], limite_mb=2048, intervalo=0.05
        )
        self.assertEqual(run["guardia"], "ok")
        self.assertEqual((run["code"], run["code_hijo"]), (7, 7))

    def test_reexpone_la_salida_del_hijo(self) -> None:
        run = guard.run_guarded(
            [sys.executable, "-c", "print('hola')"], limite_mb=2048, intervalo=0.05
        )
        self.assertEqual(run["stdout"].strip(), "hola")

    def test_corta_el_arbol_que_pasa_del_tope(self) -> None:
        child = "import time\nblob = bytearray(160*1024*1024)\nblob[::4096] = b'x'*len(range(0, len(blob), 4096))\ntime.sleep(10)\n"
        run = guard.run_guarded([sys.executable, "-c", child], limite_mb=32, intervalo=0.05)
        self.assertEqual(run["guardia"], "rss_excedido")
        self.assertEqual(run["code"], guard.EXIT_GUARDIA)
        self.assertGreater(run["rss_pico_mb"], 32)
        self.assertLess(run["segundos"], 30)

    def test_corta_por_tiempo(self) -> None:
        run = guard.run_guarded(
            [sys.executable, "-c", "import time; time.sleep(10)"],
            limite_mb=2048,
            intervalo=0.05,
            tiempo_max_s=0.3,
        )
        self.assertEqual(run["guardia"], "tiempo_excedido")
        self.assertEqual(run["code"], guard.EXIT_GUARDIA)
        self.assertLess(run["segundos"], 8)

    def test_tiempo_cero_no_acota(self) -> None:
        run = guard.run_guarded(
            [sys.executable, "-c", "import time; time.sleep(0.6); print('sigo')"],
            limite_mb=2048,
            intervalo=0.05,
            tiempo_max_s=0,
        )
        self.assertEqual(run["guardia"], "ok")
        self.assertEqual(run["code"], 0)

    def test_una_guardia_que_no_mide_no_da_verde(self) -> None:
        with mock.patch.object(guard, "tree_rss_mb", side_effect=guard.GuardError("ps roto")):
            run = guard.run_guarded(
                [sys.executable, "-c", "import time; time.sleep(5)"], limite_mb=2048, intervalo=0.05
            )
        self.assertTrue(run["guardia"].startswith("medicion_rota"))
        self.assertEqual(run["code"], guard.EXIT_GUARDIA)

    def test_cwd_del_hijo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run = guard.run_guarded(
                [sys.executable, "-c", "import os; print(os.getcwd())"],
                limite_mb=2048,
                intervalo=0.05,
                cwd=Path(tmp),
            )
        self.assertEqual(Path(run["stdout"].strip()).resolve(), Path(tmp).resolve())


class ExpectedNormsTest(unittest.TestCase):
    def test_cuenta_las_normas_del_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir()
            (root / "sources" / "MANIFEST.json").write_text(
                json.dumps({"norms": [{"id": "A"}, {"id": "B"}]}), encoding="utf-8"
            )
            self.assertEqual(guard.expected_norms(root), 2)

    def test_sin_manifest_es_error_de_guardia(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(guard.GuardError):
                guard.expected_norms(Path(tmp))

    def test_manifest_sin_normas_es_error_de_guardia(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir()
            (root / "sources" / "MANIFEST.json").write_text(json.dumps({"norms": []}), encoding="utf-8")
            with self.assertRaises(guard.GuardError):
                guard.expected_norms(root)


MEMORIA_OK = {
    "total_mb": 24576.0,
    "libre_porcentaje": 45,
    "disponible_mb": 11059.2,
    "swap_usado_mb": 0.0,
    "presion_conocida": True,
}


class ValidateTest(unittest.TestCase):
    """La orquestación: en secuencia, de una en una y sin llamar corpus a un recorte."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "sources").mkdir()
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps({"norms": [{"id": "A"}, {"id": "B"}]}), encoding="utf-8"
        )
        self.scripts = self.root / "scripts"
        self.scripts.mkdir()
        (self.scripts / "lg_inv_integra.py").write_text(STUB, encoding="utf-8")
        self.target = self.root / "_target" / "inv19"

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _plan(self, *, codes: dict | None = None, **overrides: object) -> None:
        piloto = good_pilot()
        piloto["resumen"]["normas"] = 2
        piloto.update(overrides.pop("piloto", {}))
        plan = {
            "contract": good_contract(),
            "pilot": piloto,
            "simulate": good_recorte(),
            "codes": {"contract": 0, "pilot": 0, "simulate": 3},
        }
        plan.update(overrides)
        if codes is not None:
            plan["codes"] = codes
        (self.scripts / "plan.json").write_text(json.dumps(plan), encoding="utf-8")

    def _llamadas(self) -> list[str]:
        log = self.scripts / "llamadas.log"
        return log.read_text(encoding="utf-8").splitlines() if log.is_file() else []

    def test_acredita_con_las_dos_normas_del_manifest(self) -> None:
        self._plan()
        report = guard.validate(
            self.root, limite_mb=2048, intervalo=0.05, memory=MEMORIA_OK, workdir=self.target
        )
        self.assertEqual(report["estado"], "acreditado")
        self.assertEqual(report["cobertura"]["normas_esperadas"], 2)
        self.assertEqual(report["cobertura"]["normas_cubiertas"], 2)
        self.assertEqual({eje["estado"] for eje in report["ejes"].values()}, {"ok"})
        self.assertEqual(guard.exit_code(report["estado"]), guard.EXIT_OK)

    def test_los_pasos_van_en_secuencia_y_el_piloto_va_completo(self) -> None:
        self._plan()
        guard.validate(
            self.root, limite_mb=2048, intervalo=0.05, memory=MEMORIA_OK, workdir=self.target
        )
        llamadas = self._llamadas()
        self.assertEqual(len(llamadas), 3)
        self.assertIn("contract", llamadas[0])
        self.assertIn("pilot --all-sources", llamadas[1])
        self.assertIn("--max-rss-mb 2048", llamadas[1])
        self.assertIn("simulate --max-events 20", llamadas[2])

    def test_el_recorte_no_se_llama_corpus(self) -> None:
        self._plan(piloto={"alcance": "subconjunto"})
        report = guard.validate(
            self.root, limite_mb=2048, intervalo=0.05, memory=MEMORIA_OK, workdir=self.target
        )
        self.assertEqual(report["estado"], "bloqueado")
        self.assertEqual(guard.exit_code(report["estado"]), guard.EXIT_PENDIENTE)
        self.assertIn("no acredita", " ".join(report["bloqueos"]))

    def test_precondiciones_bloquean_sin_ejecutar_nada(self) -> None:
        self._plan()
        report = guard.validate(
            self.root,
            limite_mb=2048,
            intervalo=0.05,
            memory=dict(MEMORIA_OK, libre_porcentaje=3),
            workdir=self.target,
        )
        self.assertEqual(report["estado"], "bloqueado")
        self.assertEqual(report["pasos"], [])
        self.assertEqual(self._llamadas(), [])

    def test_la_guardia_cortada_no_acredita(self) -> None:
        plan = {
            "contract": good_contract(),
            "pilot": {"resumen": {"normas": 2}},
            "simulate": good_recorte(),
            "codes": {"contract": 0, "pilot": 0, "simulate": 3},
        }
        (self.scripts / "plan.json").write_text(json.dumps(plan), encoding="utf-8")
        hitos = []

        def fake(argv, *, limite_mb, intervalo, cwd, cap_salida=guard.LIMITE_SALIDA, tiempo_max_s=None):
            hitos.append(argv)
            if "pilot" in argv:
                return {
                    "argv": list(argv),
                    "code": guard.EXIT_GUARDIA,
                    "code_hijo": -9,
                    "guardia": "rss_excedido",
                    "limite_mb": limite_mb,
                    "rss_pico_mb": 2049.0,
                    "procesos_pico": 1,
                    "segundos": 0.1,
                    "stdout": "",
                    "stderr": "",
                }
            return {
                "argv": list(argv),
                "code": 0,
                "code_hijo": 0,
                "guardia": "ok",
                "limite_mb": limite_mb,
                "rss_pico_mb": 12.0,
                "procesos_pico": 1,
                "segundos": 0.1,
                "stdout": "",
                "stderr": "",
            }

        with mock.patch.object(guard, "run_guarded", side_effect=fake):
            report = guard.validate(
                self.root, limite_mb=2048, intervalo=0.05, memory=MEMORIA_OK, workdir=self.target
            )
        self.assertEqual(report["estado"], "guardia_excedida")
        self.assertEqual(guard.exit_code(report["estado"]), guard.EXIT_GUARDIA)
        # El recorte es otro hijo: se mide igual, porque su subconjunto también hay que declararlo.
        self.assertEqual(report["pasos"][1]["guardia"], "rss_excedido")
        self.assertEqual(report["pasos"][2]["guardia"], "ok")
        self.assertEqual(len(hitos), 3)

    def test_un_lock_tomado_bloquea_sin_esperar(self) -> None:
        self._plan()
        self.target.mkdir(parents=True)
        lock = self.target / "validacion.lock"
        handle = os.open(lock, os.O_CREAT | os.O_RDWR, 0o644)
        fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            out = self.target / "bloqueo.json"
            code = guard.main(
                [
                    "--root",
                    str(self.root),
                    "validate",
                    "--limite-mb",
                    "2048",
                    "--workdir",
                    str(self.target),
                    "--json",
                    "--out",
                    str(out),
                ]
            )
            self.assertEqual(code, guard.EXIT_PENDIENTE)
            report = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(report["estado"], "bloqueado")
            self.assertIn("ejecución pesada", " ".join(report["bloqueos"]))
            self.assertEqual(self._llamadas(), [])
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)
            os.close(handle)

    def test_el_informe_legible_nombra_los_ejes(self) -> None:
        self._plan()
        report = guard.validate(
            self.root, limite_mb=2048, intervalo=0.05, memory=MEMORIA_OK, workdir=self.target
        )
        text = guard.render_markdown(report)
        for needle in ("Validación de las 44 normas", "cobertura", "idempotencia", "planificador"):
            self.assertIn(needle, text)


class CliTest(unittest.TestCase):
    def test_estado_sale_cero_o_pendiente_y_deja_su_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "estado.json"
            code = guard.main(["estado", "--json", "--limite-mb", "2048", "--out", str(out)])
            self.assertIn(code, (guard.EXIT_OK, guard.EXIT_PENDIENTE))
            payload = json.loads(out.read_text(encoding="utf-8"))
            self.assertIn("memoria", payload)
            self.assertIn("bloqueos", payload)

    def test_guard_sin_comando_es_error_de_uso(self) -> None:
        with self.assertRaises(SystemExit):
            guard.main(["guard", "--limite-mb", "2048"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
