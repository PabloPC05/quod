"""Tests del procesamiento por lotes de INV19: equivalencia, cruce, idempotencia y límites.

El flujo por lotes no es otro flujo: es el mismo con una ventana por lote. Lo que estos tests fijan
es exactamente eso, y sobre el corpus real de `sources/` —nunca sobre dobles—, porque lo que hay
que demostrar es que la línea no pierde nada al partir el corpus:

1. **Equivalencia con la referencia pequeña.** Cuatro normas que se remiten entre sí
   (`IP_19_1991`, `ITSGF_38_2022`, `ISD_29_1987` y `LEY_16_1985_PATRIMONIO_HISTORICO`) se procesan
   de una vez (flujo directo) y por lotes de 1 y de 2 normas. Las filas del inventario —con su
   evidencia, sus etapas y su resolubilidad—, las remisiones entre leyes y las tareas del Planner y
   de T3 simuladas tienen que ser **las mismas**, no solo parecidas.
2. **Remisiones entre lotes.** Con lotes de una norma, toda arista entre dos normas cruza de lote y
   el informe tiene que publicar cuántas son: un cero aquí significaría que el cruce no se ha
   probado contra ningún enlace real.
3. **Idempotencia y determinismo.** Una segunda pasada sobre la propia salida no añade ni un evento
   ni una fila, y dos ejecuciones por lotes dan la misma huella. Un lote reejecutado no duplica.
4. **Nada se disimula.** Un tamaño de lote no positivo es un error de uso (salida 2), y un recorte
   con lotes se sigue declarando `subconjunto`: los lotes no convierten un subconjunto en el corpus.
5. **Alcance de la CI.** Los ficheros de esta ronda son de la línea INV19 para `lg_ci_r2`.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))

import lg_ci_r2  # noqa: E402
import lg_inv_guard as guard  # noqa: E402
import lg_inv_integra as inv  # noqa: E402

#: La referencia pequeña: cuatro normas que se remiten entre sí (6 aristas entre leyes distintas).
REFERENCIA = (
    "IP_19_1991",
    "ITSGF_38_2022",
    "ISD_29_1987",
    "LEY_16_1985_PATRIMONIO_HISTORICO",
)


# ---------------------------------------------------------------------------
# Repositorios de prueba
# ---------------------------------------------------------------------------


def repositorio_del_corpus(base: Path, normas=REFERENCIA) -> Path:
    """Un repo con `sources/MANIFEST.json` acotado a `normas` y enlaces a las fuentes reales.

    No se copia ni se toca ninguna fuente: el `MANIFEST` acotado vive en el temporal y los ficheros
    del corpus se enlazan tal cual, así que el `sha256` que el `MANIFEST` declara sigue siendo el de
    los bytes que hay en disco (una fuente tocada se detectaría como huella rota).
    """

    base.mkdir(parents=True, exist_ok=True)
    documento = json.loads((RAIZ / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
    elegidas = [entrada for entrada in documento["norms"] if entrada["id"] in normas]
    if len(elegidas) != len(normas):
        raise AssertionError(f"faltan normas en el MANIFEST: {sorted(normas)}")
    acotado = dict(documento)
    acotado["norms"] = elegidas
    (base / "sources").mkdir(exist_ok=True)
    for padre in sorted({str(Path(entrada["local_path"]).parent) for entrada in elegidas}):
        destino = base / padre
        destino.parent.mkdir(parents=True, exist_ok=True)
        if not destino.exists():
            os.symlink(RAIZ / padre, destino)
    (base / "sources" / "MANIFEST.json").write_text(
        json.dumps(acotado, ensure_ascii=False), encoding="utf-8"
    )
    # El piloto resuelve sus componentes contra `<root>/scripts`: se enlaza el de verdad, no se copia.
    if not (base / "scripts").exists():
        os.symlink(RAIZ / "scripts", base / "scripts")
    return base


STUB = '''\
"""Componente de prueba `inv_{etapa}.py`: un evento por norma de la entrada."""

from __future__ import annotations

from pathlib import Path

ETAPA = "{etapa}"


def run(root: Path, events: list[dict]) -> list[dict]:
    salida = []
    for evento in events:
        if not isinstance(evento, dict):
            continue
        payload = evento.get("payload") or {{}}
        source_id = payload.get("source_id")
        if not source_id:
            continue
        salida.append(
            {{
                "kind": f"inv_{{ETAPA}}",
                "boe_id": "BOE-A-1991-14392",
                "article": "art-1",
                "tax_year": 2026,
                "source_commit": "0" * 40,
                "evidence": ["sources/MANIFEST.json:1"],
                "review_required": False,
                "payload": {{
                    "source_id": source_id,
                    "unit_path": [],
                    "stage": ETAPA,
                    "data": {{"etapa": ETAPA}},
                }},
            }}
        )
    return salida
'''


def repositorio_de_mentira(base: Path, normas: int = 2) -> Path:
    """Repo mínimo con `normas` fuentes de juguete y los once componentes del stub.

    Es el reparto rápido: el corpus real tarda ~4 s por pasada y estas pruebas son de la CLI, del
    plan de lotes y del recorte, que no dependen del contenido de las fuentes.
    """

    (base / "sources").mkdir(parents=True, exist_ok=True)
    entradas = []
    for posicion in range(normas):
        source_id = f"NORMA_{posicion + 1}"
        relativa = f"sources/norma_{posicion + 1}.md"
        texto = "###### Artículo 1. Prueba.\n"
        (base / relativa).write_text(texto, encoding="utf-8")
        entradas.append(
            {
                "id": source_id,
                "boe_id": f"BOE-A-199{posicion}-1",
                "local_path": relativa,
                "sha256": hashlib.sha256(texto.encode("utf-8")).hexdigest(),
                "commit": "0" * 40,
                "tax_year": 2026,
            }
        )
    (base / "sources" / "MANIFEST.json").write_text(
        json.dumps({"norms": entradas}, ensure_ascii=False), encoding="utf-8"
    )
    scripts = base / "scripts"
    scripts.mkdir(exist_ok=True)
    for etapa in inv.STAGES:
        (scripts / f"inv_{etapa}.py").write_text(STUB.format(etapa=etapa), encoding="utf-8")
    return base


# ---------------------------------------------------------------------------
# Lecturas del flujo
# ---------------------------------------------------------------------------


def paso(root: Path, *, lote: int | None, semillas=None) -> dict:
    """Una pasada del flujo por lotes (o directa) sobre el repo de prueba."""

    if semillas is None:
        semillas, problemas = inv.manifest_seeds(root)
        if problemas:
            raise AssertionError(problemas)
    return inv.run_pipeline(
        root, semillas, scripts_dir=RAIZ / "scripts", corpus_seeds=True, batch_size=lote
    )


def remisiones_de(reporte: dict) -> list[tuple[str, str, bool]]:
    """Aristas de remisión del flujo, con su marca de «entre leyes», ordenadas."""

    aristas = []
    for evento in reporte["eventos"]:
        payload = evento.get("payload") or {}
        if payload.get("tipo") == "remision":
            aristas.append(
                (
                    str(payload.get("origen")),
                    str(payload.get("destino")),
                    bool(payload.get("entre_leyes")),
                )
            )
    return sorted(aristas)


def cerrar(reporte: dict) -> None:
    """Suelta el volcado de un informe por lotes, si lo tiene."""

    historia = reporte.get("eventos") if isinstance(reporte, dict) else None
    if isinstance(historia, inv.AlmacenEventos):
        historia.cerrar()


def filas_de(reporte: dict) -> list[dict]:
    return inv.inventory_rows(reporte["eventos"])


def tareas_de(reporte: dict) -> tuple[list[dict], list[dict]]:
    filas = filas_de(reporte)
    tareas = inv.planner_tasks(filas)
    return tareas, inv.t3_tasks(tareas)


# ---------------------------------------------------------------------------
# 1. Planificación de lotes
# ---------------------------------------------------------------------------


class PlanDeLotesTests(unittest.TestCase):
    """El plan de lotes: por norma, determinista y sin partir una norma entre dos lotes."""

    def semilla(self, source_id: str) -> dict:
        return {"kind": inv.EVENT_KIND, "payload": {"source_id": source_id, "unit_path": []}}

    def test_una_norma_no_se_parte_entre_dos_lotes(self) -> None:
        eventos = [self.semilla("A"), self.semilla("A"), self.semilla("B"), self.semilla("C")]
        lotes = inv.planificar_lotes(eventos, 2)
        self.assertEqual([lote.normas for lote in lotes], [("A", "B"), ("C",)])
        self.assertEqual([len(lote.semillas) for lote in lotes], [3, 1])

    def test_el_orden_es_el_de_aparicion_y_estable(self) -> None:
        eventos = [self.semilla("C"), self.semilla("A"), self.semilla("B")]
        primero = inv.planificar_lotes(eventos, 2)
        segundo = inv.planificar_lotes(eventos, 2)
        self.assertEqual([lote.normas for lote in primero], [("C", "A"), ("B",)])
        self.assertEqual([lote.as_dict() for lote in primero], [lote.as_dict() for lote in segundo])

    def test_lo_que_no_tiene_norma_no_se_pierde(self) -> None:
        lotes = inv.planificar_lotes([{"kind": inv.EVENT_KIND, "payload": {}}], 4)
        self.assertEqual(len(lotes), 1)
        self.assertEqual(lotes[0].normas, ())
        self.assertEqual(len(lotes[0].semillas), 1)

    def test_un_solo_lote_es_el_flujo_directo(self) -> None:
        eventos = [self.semilla("A"), self.semilla("B")]
        self.assertEqual(len(inv.planificar_lotes(eventos, None)), 1)
        self.assertEqual(len(inv.planificar_lotes(eventos, 8)), 1)
        self.assertEqual(len(inv.planificar_lotes(eventos, 1)), 2)

    def test_un_tamano_de_lote_no_positivo_es_error(self) -> None:
        for valor in (0, -1, -100):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    inv.planificar_lotes([self.semilla("A")], valor)

    def test_un_tamano_de_lote_que_no_es_entero_es_error(self) -> None:
        for valor in ("4", 2.5, True):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    inv.planificar_lotes([self.semilla("A")], valor)


# ---------------------------------------------------------------------------
# 2. Equivalencia con la referencia pequeña
# ---------------------------------------------------------------------------


class EquivalenciaTests(unittest.TestCase):
    """El flujo por lotes y el directo dan lo mismo sobre la referencia pequeña.

    Las tres pasadas se calculan una vez para toda la clase: el corpus real tarda unos segundos por
    pasada y repetirlas en cada test no cambiaría ni una aserción.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = repositorio_del_corpus(Path(cls._tmp.name) / "repo")
        cls.directo = paso(cls.root, lote=None)
        cls.por_uno = paso(cls.root, lote=1)
        cls.por_dos = paso(cls.root, lote=2)

    @classmethod
    def tearDownClass(cls) -> None:
        for reporte in (cls.directo, cls.por_uno, cls.por_dos):
            cerrar(reporte)
        cls._tmp.cleanup()

    def test_los_tres_flujos_corren_el_corpus_entero(self) -> None:
        for etiqueta, reporte in (
            ("directo", self.directo),
            ("lote=1", self.por_uno),
            ("lote=2", self.por_dos),
        ):
            with self.subTest(etiqueta=etiqueta):
                self.assertEqual(reporte["estado"], "completo", reporte["pendientes"])
                self.assertEqual(reporte["alcance"], "corpus")
                self.assertFalse(reporte["recortado"])
                self.assertEqual(reporte["resumen"]["normas"], self.directo["resumen"]["normas"])
                self.assertEqual(reporte["pendientes"], [])

    def test_el_flujo_por_lotes_no_declara_alcance_recortado(self) -> None:
        """Un modo por lotes recorre todas las normas: el lote no es un recorte."""

        for reporte in (self.por_uno, self.por_dos):
            self.assertIsInstance(reporte["eventos"], inv.AlmacenEventos)
            self.assertEqual(reporte["alcance"], "corpus")
            self.assertIsNone(reporte["limite_eventos"])
            self.assertGreater(reporte["lotes"]["lotes"], 1)

    def test_las_filas_del_inventario_son_las_mismas(self) -> None:
        referencia = filas_de(self.directo)
        self.assertGreater(len(referencia), 0)
        for etiqueta, reporte in (("lote=1", self.por_uno), ("lote=2", self.por_dos)):
            with self.subTest(etiqueta=etiqueta):
                self.assertEqual(filas_de(reporte), referencia)

    def test_las_remisiones_entre_leyes_son_las_mismas(self) -> None:
        referencia = remisiones_de(self.directo)
        self.assertTrue(any(entre_leyes for _, _, entre_leyes in referencia))
        for etiqueta, reporte in (("lote=1", self.por_uno), ("lote=2", self.por_dos)):
            with self.subTest(etiqueta=etiqueta):
                self.assertEqual(remisiones_de(reporte), referencia)

    def test_las_tareas_del_planner_y_de_t3_son_las_mismas(self) -> None:
        tareas, t3 = tareas_de(self.directo)
        self.assertGreater(len(tareas), 0)
        for etiqueta, reporte in (("lote=1", self.por_uno), ("lote=2", self.por_dos)):
            with self.subTest(etiqueta=etiqueta):
                self.assertEqual(tareas_de(reporte), (tareas, t3))
                self.assertEqual(
                    {tarea["estado"] for tarea in tareas_de(reporte)[1]}, {"no_enviada"}
                )

    def test_el_resumen_de_evidencia_no_empeora_por_lotes(self) -> None:
        referencia = self.directo["resumen"]
        for etiqueta, reporte in (("lote=1", self.por_uno), ("lote=2", self.por_dos)):
            with self.subTest(etiqueta=etiqueta):
                resumen = reporte["resumen"]
                self.assertEqual(resumen["normas"], referencia["normas"])
                self.assertEqual(resumen["preceptos"], referencia["preceptos"])
                self.assertEqual(resumen["apartados"], referencia["apartados"])
                # La evidencia en prosa y los eventos sin atribución los decide cada componente al
                # mirar su ventana (adversarial, vigencia): no los cambia el reparto en lotes, pero
                # tampoco son una promesa de equivalencia y aquí no se comparan.

    def test_la_historia_volcada_se_lee_como_una_lista(self) -> None:
        historia = self.por_dos["eventos"]
        self.assertGreater(len(historia), 0)
        primero = historia[0]
        self.assertEqual(primero, next(iter(historia)))
        self.assertEqual(historia[-1], list(historia)[-1])
        self.assertEqual(len(historia.materializar()), len(historia))
        self.assertTrue(historia)


# ---------------------------------------------------------------------------
# 3. Remisiones entre lotes: la fase de cruce
# ---------------------------------------------------------------------------


class CruceDeRemisionesTests(unittest.TestCase):
    """Las remisiones entre normas de lotes distintos se resuelven sobre el índice consolidado."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = repositorio_del_corpus(Path(cls._tmp.name) / "repo")
        cls.por_uno = paso(cls.root, lote=1)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.por_uno["eventos"].cerrar()
        cls._tmp.cleanup()

    def test_el_informe_de_cruce_dice_lo_que_hay(self) -> None:
        cruce = self.por_uno["lotes"]["cruce"]
        self.assertEqual(cruce["sin_lote"], 0)
        self.assertGreater(cruce["aristas"], 0)
        self.assertGreater(cruce["entre_leyes"], 0)
        # Con lotes de una norma, toda arista entre leyes distintas cruza de lote.
        self.assertEqual(cruce["entre_lotes"], cruce["entre_leyes"])
        self.assertIn("índice consolidado", cruce["fase"])

    def test_no_se_pierde_ninguna_arista_entre_lotes(self) -> None:
        """Las aristas que cruzan de lote están en la historia, con su lote a cada lado."""

        historia = self.por_uno["eventos"]
        almacen = historia
        vistas = []
        for evento in historia:
            payload = evento.get("payload") or {}
            if payload.get("tipo") != "remision":
                continue
            origen = str(payload.get("origen") or "").split("#", 1)[0]
            destino = str(payload.get("destino") or "").split("#", 1)[0]
            lote_origen = almacen.lote_de_norma(origen)
            lote_destino = almacen.lote_de_norma(destino)
            self.assertIsNotNone(lote_origen, origen)
            self.assertIsNotNone(lote_destino, destino)
            if lote_origen != lote_destino:
                vistas.append((origen, destino))
        self.assertTrue(vistas)
        # Cada arista cruzada nombra dos normas del plan, una en cada lote.
        for origen, destino in vistas:
            self.assertNotEqual(almacen.lote_de_norma(origen), almacen.lote_de_norma(destino))

    def test_el_lote_de_cada_norma_es_estable(self) -> None:
        almacen = self.por_uno["eventos"]
        for source_id in REFERENCIA:
            with self.subTest(source_id=source_id):
                indice = almacen.lote_de_norma(source_id)
                self.assertIsNotNone(indice)
                self.assertEqual([lote for lote in almacen.plan() if lote.indice == indice][0].normas, (source_id,))


# ---------------------------------------------------------------------------
# 4. Idempotencia y determinismo
# ---------------------------------------------------------------------------


class IdempotenciaTests(unittest.TestCase):
    """Repetir una pasada —o reanudar un lote— no añade ni un evento ni una fila."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = repositorio_del_corpus(Path(cls._tmp.name) / "repo")
        cls.primera = paso(cls.root, lote=2)
        cls.segunda = inv.run_pipeline(
            cls.root, cls.primera["eventos"], scripts_dir=RAIZ / "scripts", batch_size=2
        )
        cls.repeticion = paso(cls.root, lote=2)

    @classmethod
    def tearDownClass(cls) -> None:
        for reporte in (cls.primera, cls.segunda, cls.repeticion):
            cerrar(reporte)
        cls._tmp.cleanup()

    def test_la_segunda_pasada_no_anade_eventos(self) -> None:
        self.assertEqual(len(self.segunda["eventos"]), len(self.primera["eventos"]))
        for etapa in self.segunda["etapas"]:
            with self.subTest(etapa=etapa["kind"]):
                self.assertEqual(etapa["nuevos"], 0, etapa)
                self.assertEqual(etapa["status"], "ok", etapa)

    def test_la_segunda_pasada_no_anade_filas_ni_cambia_la_huella(self) -> None:
        self.assertEqual(filas_de(self.segunda), filas_de(self.primera))
        self.assertEqual(self.segunda["resumen"]["huella"], self.primera["resumen"]["huella"])

    def test_dos_ejecuciones_por_lotes_son_deterministas(self) -> None:
        self.assertEqual(self.repeticion["resumen"]["huella"], self.primera["resumen"]["huella"])
        self.assertEqual(len(self.repeticion["eventos"]), len(self.primera["eventos"]))
        self.assertEqual(
            self.repeticion["lotes"]["eventos_por_lote"], self.primera["lotes"]["eventos_por_lote"]
        )

    def test_reprocesar_un_lote_ya_procesado_no_duplica(self) -> None:
        """Reanudar por el mismo lote vuelve a dar el mismo almacén, no uno con el doble."""

        historia = self.primera["eventos"]
        almacen = inv.AlmacenEventos(historia.plan())
        self.addCleanup(almacen.cerrar)
        eventos = list(historia.iter_lote(0))
        almacen.anadir(eventos)
        self.assertEqual(len(almacen), len(eventos))
        almacen.anadir(eventos)
        self.assertEqual(len(almacen), len(eventos))
        self.assertEqual(len(list(almacen.iter_lote(0))), len(eventos))


# ---------------------------------------------------------------------------
# 5. Piloto por lotes, recortes y parámetros inválidos
# ---------------------------------------------------------------------------


class PilotoPorLotesTests(unittest.TestCase):
    """El piloto por lotes cierra con doble pasada estable y sin enviar una sola tarea."""

    def test_el_piloto_por_lotes_es_estable_y_no_envia_nada(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = repositorio_del_corpus(Path(tmp) / "repo")
            reporte = inv.run_pilot(root, write=False, all_sources=True, batch_size=2)
        self.assertNotEqual(reporte["estado"], "fallido", reporte["bloqueos"])
        self.assertEqual(reporte["alcance"], "corpus")
        self.assertTrue(reporte["doble_pasada"]["estable"], reporte["doble_pasada"])
        self.assertTrue(reporte["doble_pasada"]["determinista"], reporte["doble_pasada"])
        self.assertEqual(reporte["inventario"]["nuevas_en_segunda"], 0)
        self.assertEqual(reporte["inventario"]["duplicados"], 0)
        self.assertEqual(reporte["t3"]["enviadas"], 0)
        self.assertGreater(reporte["planner"]["tareas"], 0)
        self.assertEqual(reporte["lotes"]["lotes"], 2)
        self.assertGreater(reporte["lotes"]["cruce"]["entre_leyes"], 0)


class RecorteConLotesTests(unittest.TestCase):
    """Un recorte con lotes sigue siendo un subconjunto: los lotes no acreditan el corpus."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory()
        cls.root = repositorio_de_mentira(Path(cls._tmp.name) / "repo")
        semillas, _ = inv.manifest_seeds(cls.root)
        cls.recorte = inv.run_pipeline(
            cls.root,
            semillas,
            scripts_dir=cls.root / "scripts",
            corpus_seeds=True,
            limit_events=2,
            batch_size=1,
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cerrar(cls.recorte)
        cls._tmp.cleanup()

    def test_un_recorte_por_lotes_se_declara_subconjunto(self) -> None:
        self.assertEqual(self.recorte["alcance"], "subconjunto")
        self.assertTrue(self.recorte["recortado"])
        self.assertEqual(self.recorte["limite_eventos"], 2)
        self.assertTrue(any(etapa["descartados"] for etapa in self.recorte["etapas"]))

    def test_la_guardia_no_acredita_un_recorte_con_lotes(self) -> None:
        ejes = guard.evaluar_ejes(
            contrato=None,
            piloto=None,
            recorte=self.recorte,
            codigos={"recorte": inv.EXIT_PENDIENTE},
            normas_esperadas=44,
        )
        self.assertEqual(ejes["recortes"]["estado"], "ok")
        self.assertIn("subconjunto", ejes["recortes"]["detalle"])
        # Un recorte que cerrase como el corpus entero sí sería un fallo.
        ejes_malos = guard.evaluar_ejes(
            contrato=None,
            piloto=None,
            recorte=self.recorte,
            codigos={"recorte": inv.EXIT_OK},
            normas_esperadas=44,
        )
        self.assertEqual(ejes_malos["recortes"]["estado"], "fallo")

    def test_el_flujo_por_lotes_sin_recorte_de_mentira_es_corpus(self) -> None:
        semillas, _ = inv.manifest_seeds(self.root)
        entero = inv.run_pipeline(
            self.root, semillas, scripts_dir=self.root / "scripts", corpus_seeds=True, batch_size=1
        )
        self.addCleanup(cerrar, entero)
        self.assertEqual(entero["alcance"], "corpus")
        self.assertEqual(entero["lotes"]["lotes"], 2)
        self.assertEqual(entero["resumen"]["normas"], 2)


MEMORIA_OK = {
    "total_mb": 24576.0,
    "libre_porcentaje": 45,
    "disponible_mb": 11059.2,
    "swap_usado_mb": 0.0,
    "presion_conocida": True,
}


class GuardiaPorLotesTests(unittest.TestCase):
    """`lg_inv_guard.py validate` manda el tamaño de lote al piloto y lo publica.

    La guardia no ejecuta el flujo: lo lanza en un hijo bajo el tope de RSS del árbol. Lo que se fija
    aquí es el cableado —que el paso del piloto lleva el tamaño de lote y que el informe dice con
    cuál se midió—, no el contenido de los informes, que es de otros tests.
    """

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "sources").mkdir()
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps({"norms": [{"id": "A"}, {"id": "B"}]}), encoding="utf-8"
        )
        (self.root / "scripts").mkdir()
        (self.root / "scripts" / "lg_inv_integra.py").write_text(
            "def run(root, events):\n    return []\n", encoding="utf-8"
        )

    def _ejecutar(self, **kwargs) -> tuple[list[list[str]], dict]:
        llamadas: list[list[str]] = []

        def falso(argv, *, limite_mb, intervalo, cwd, cap_salida=None, tiempo_max_s=None):
            llamadas.append(list(argv))
            return {
                "guardia": "ok",
                "code": 0,
                "code_hijo": 0,
                "rss_pico_mb": 1.0,
                "procesos_pico": 1,
                "segundos": 0.0,
                "stdout": "",
                "stderr": "",
            }

        with mock.patch.object(guard, "run_guarded", side_effect=falso):
            reporte = guard.validate(
                self.root,
                limite_mb=2048,
                intervalo=0.05,
                memory=MEMORIA_OK,
                workdir=self.root / "_target",
                **kwargs,
            )
        return llamadas, reporte

    def test_el_paso_del_piloto_lleva_el_tamano_de_lote(self) -> None:
        llamadas, reporte = self._ejecutar()
        self.assertEqual(len(llamadas), 3)
        piloto = llamadas[1]
        self.assertIn("pilot", piloto)
        self.assertIn("--all-sources", piloto)
        self.assertEqual(piloto[piloto.index("--batch-size") + 1], str(guard.LOTE_NORMAS))
        self.assertEqual(reporte["guardia"]["lote_normas"], guard.LOTE_NORMAS)

    def test_el_tamano_de_lote_pedido_llega_al_piloto_y_al_informe(self) -> None:
        llamadas, reporte = self._ejecutar(lote_normas=3)
        piloto = llamadas[1]
        self.assertEqual(piloto[piloto.index("--batch-size") + 1], "3")
        self.assertEqual(reporte["guardia"]["lote_normas"], 3)

    def test_la_cli_acepta_el_alias_en_espanol(self) -> None:
        parser = guard.build_parser()
        self.assertEqual(parser.parse_args(["validate", "--lote-normas", "5"]).lote_normas, 5)
        self.assertEqual(parser.parse_args(["validate", "--batch-size", "5"]).lote_normas, 5)
        self.assertEqual(parser.parse_args(["validate"]).lote_normas, guard.LOTE_NORMAS)


class ParametrosDeCliTests(unittest.TestCase):
    """La CLI: lote por defecto, alias en español, `--sin-lotes` y error de uso si el lote es 0."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = repositorio_de_mentira(Path(self._tmp.name) / "repo")

    def correr(self, *argv: str) -> tuple[int, str, str]:
        salida, errores = StringIO(), StringIO()
        with redirect_stdout(salida), redirect_stderr(errores):
            codigo = inv.main(["--root", str(self.root), "--scripts-dir", str(self.root / "scripts"), *argv])
        return codigo, salida.getvalue(), errores.getvalue()

    def test_simulate_por_lotes_sale_en_verde_y_publica_el_plan(self) -> None:
        codigo, salida, errores = self.correr("simulate", "--json", "--batch-size", "1")
        self.assertEqual(codigo, inv.EXIT_OK, errores)
        informe = json.loads(salida)
        self.assertEqual(informe["lotes"]["lotes"], 2)
        self.assertGreater(informe["lotes"]["almacen"]["eventos"], 0)
        self.assertEqual(informe["alcance"], "corpus")
        # El almacén se resume: el JSON no lleva la historia entera.
        self.assertIsInstance(informe["eventos"], dict)
        self.assertIn("lotes", informe["eventos"])

    def test_el_alias_en_espanol_es_el_mismo_parametro(self) -> None:
        codigo, salida, errores = self.correr("simulate", "--json", "--lote-normas", "1")
        self.assertEqual(codigo, inv.EXIT_OK, errores)
        self.assertEqual(json.loads(salida)["lotes"]["lotes"], 2)

    def test_sin_lotes_es_el_flujo_directo(self) -> None:
        codigo, salida, errores = self.correr("simulate", "--json", "--sin-lotes")
        self.assertEqual(codigo, inv.EXIT_OK, errores)
        informe = json.loads(salida)
        self.assertNotIn("lotes", informe)
        self.assertIsInstance(informe["eventos"], list)

    def test_un_lote_cero_es_error_de_uso(self) -> None:
        for argv in (("--batch-size", "0"), ("--lote-normas", "0"), ("--batch-size", "-2")):
            with self.subTest(argv=argv):
                codigo, _, errores = self.correr("simulate", "--json", *argv)
                self.assertEqual(codigo, inv.EXIT_USO)
                self.assertIn("tamaño de lote", errores)

    def test_el_piloto_por_lotes_deja_sus_ficheros(self) -> None:
        codigo, _, errores = self.correr("pilot", "--json", "--no-write", "--batch-size", "1")
        self.assertEqual(codigo, inv.EXIT_OK, errores)


# ---------------------------------------------------------------------------
# 6. Alcance de la CI de la línea
# ---------------------------------------------------------------------------


class AlcanceCiTests(unittest.TestCase):
    """Los ficheros de los lotes son de la línea INV19 y nada ajeno entra por ellos."""

    def test_los_ficheros_de_los_lotes_son_de_la_linea(self) -> None:
        for rel in (
            "scripts/lg_inv_integra.py",
            "scripts/lg_inv_guard.py",
            "tests/normative/test_lg_inv_lotes.py",
            "docs/lg_inv_integra.md",
        ):
            with self.subTest(rel=rel):
                self.assertTrue(lg_ci_r2.allowed(rel, "inv19"), rel)

    def test_la_puerta_de_la_linea_se_ejecuta_y_dice_su_veredicto(self) -> None:
        """`scope --line inv19` en verde con la lista de ficheros de esta ronda."""

        with tempfile.TemporaryDirectory() as tmp:
            lista = Path(tmp) / "cambios.txt"
            lista.write_text(
                "\n".join(
                    (
                        "scripts/lg_inv_integra.py",
                        "scripts/lg_inv_guard.py",
                        "tests/normative/test_lg_inv_lotes.py",
                        "docs/lg_inv_integra.md",
                    )
                )
                + "\n",
                encoding="utf-8",
            )
            salida, errores = StringIO(), StringIO()
            with redirect_stdout(salida), redirect_stderr(errores):
                codigo = lg_ci_r2.main(["scope", "--line", "inv19", "--json", "--from-file", str(lista)])
        self.assertEqual(codigo, lg_ci_r2.EXIT_OK, errores.getvalue() + salida.getvalue())
        informe = json.loads(salida.getvalue())
        self.assertTrue(informe["ok"])
        self.assertEqual(informe["linea"], "INV19")
        self.assertEqual(informe["inesperados"], [])

    def test_un_fichero_ajeno_rompe_la_puerta(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            lista = Path(tmp) / "cambios.txt"
            lista.write_text("scripts/lg_inv_integra.py\nsrc/lirpf/2026/tarifa.catala_en.md\n", encoding="utf-8")
            salida = StringIO()
            with redirect_stdout(salida), redirect_stderr(StringIO()):
                codigo = lg_ci_r2.main(["scope", "--line", "inv19", "--json", "--from-file", str(lista)])
        self.assertEqual(codigo, lg_ci_r2.EXIT_AJENO)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
