"""Tests de `scripts/lg_inv_faltantes.py` (unidades faltantes por ejercicio, INV19).

Se ejecutan sin red, sin Catala y sin tocar `sources/` ni `src/`: el repo de prueba se construye
en un directorio temporal con un `sources/MANIFEST.json` de la forma real, y los tres módulos de
la línea (`inventario`, `clasifica`, `scopes`) entran como eventos sintéticos con el sobre común.

Lo que fijan:

1. **El cruce no elige en silencio.** Una unidad cubierta por `scopes` y citada por `inventario`
   sale cubierta y con la discrepancia a la vista; una exclusión sin evidencia no excluye.
2. **El denominador por ejercicio cuadra**: cada unidad del universo cae en cubierta, excluida o
   faltante, y el ratio se calcula sobre `unidades - excluidas`.
3. **La prioridad es determinista y explicable**: alta, media y baja con sus motivos, sin depender
   del orden de entrada.
4. **Las dependencias ordenan el backlog** y un ciclo se marca, no se borra.
5. **Cambiar la entrada cambia el resultado** en la dirección esperada (una cobertura nueva quita
   un faltante; una unidad nueva lo añade).
6. **Idempotencia**: dos ejecuciones con la misma entrada devuelven lo mismo byte a byte y no
   escriben nada en la raíz.
7. **Contrato de la línea**: el sobre de los eventos, `kind`, `article`, `source_commit`,
   `evidence` y `depends_on` son los que acepta la cola de LG19.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_inv_faltantes  # noqa: E402

COMMIT = "a" * 40
COMMIT_SNAPSHOT = "b" * 40
COMMIT_OTRA = "c" * 40
BOE = "BOE-A-2006-20764"
BOE_OTRA = "BOE-A-2007-6820"
SOURCE = "LIRPF_35_2006"
SOURCE_OTRA = "RIRPF_439_2007"
LOCAL = "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md"
LINEA = f"{LOCAL}:974"
SCOPE_EVIDENCE = "src/lirpf/rendimientos.catala_en.md:12"


# --------------------------------------------------------------------------------------
# Piezas del repo de prueba
# --------------------------------------------------------------------------------------


def manifest(norms: list[dict] | None = None) -> dict:
    """`sources/MANIFEST.json` con la forma real, recortada a lo que este módulo lee."""
    return {
        "source_repo": "https://example.invalid/legalize-es",
        "pinned_commit": "0" * 40,
        "norms": norms
        if norms is not None
        else [
            {
                "id": SOURCE,
                "boe_id": BOE,
                "tax_year": 2026,
                "local_path": LOCAL,
                "sha256": "1" * 64,
                "commit": COMMIT,
            }
        ],
    }


class RepoDePrueba(unittest.TestCase):
    """Raíz temporal con `sources/MANIFEST.json` (y la fuente fijada, vacía)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.escribir_manifest()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def escribir_manifest(self, data: dict | None = None) -> None:
        (self.root / "sources").mkdir(parents=True, exist_ok=True)
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(data if data is not None else manifest(), ensure_ascii=False),
            encoding="utf-8",
        )

    def escribir_fuente(self, rel: str = LOCAL, texto: str = "###### Artículo 24.\n") -> Path:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(texto, encoding="utf-8")
        return path

    def eventos(self, *bloques: dict) -> list[dict]:
        return list(bloques)


def evento(
    kind: str,
    article: str,
    payload: dict | None = None,
    *,
    boe_id: str = BOE,
    tax_year: int | None = 2026,
    commit: str = COMMIT,
    evidence: list[str] | None = None,
    review_required: bool = False,
) -> dict:
    """Evento de entrada con el sobre común de la línea."""
    return {
        "kind": kind,
        "boe_id": boe_id,
        "article": article,
        "tax_year": tax_year,
        "source_commit": commit,
        "evidence": evidence if evidence is not None else [LINEA],
        "review_required": review_required,
        "payload": dict(payload or {}),
    }


def inventario(
    article: str,
    unidades: list | None = None,
    *,
    estado: str | None = None,
    source_id: str | None = SOURCE,
    exclusion: object | None = None,
    evidence: list[str] | None = None,
    **kwargs: object,
) -> dict:
    """Evento del módulo `inventario`: el universo de un precepto."""
    payload: dict = {}
    if source_id is not None:
        payload["source_id"] = source_id
    if estado is not None:
        payload["estado"] = estado
    if unidades is not None:
        payload["unidades"] = unidades
    if exclusion is not None:
        payload["exclusion"] = exclusion
    return evento("inventario", article, payload, evidence=evidence, **kwargs)  # type: ignore[arg-type]


def unidad(unit_path: list | str, estado: str | None = None, evidencia: list[str] | None = None) -> dict:
    """Una unidad del inventario."""
    item: dict = {"unit_path": unit_path}
    if estado is not None:
        item["status"] = estado
    if evidencia is not None:
        item["evidence"] = evidencia
    return item


def scopes(
    article: str,
    unit_path: list | None = None,
    *,
    scope: str = "rendimiento_parentesco",
    module: str = "src/lirpf/rendimientos.catala_en.md",
    source_id: str | None = SOURCE,
    evidence: list[str] | None = None,
    **kwargs: object,
) -> dict:
    """Evento del módulo `scopes`: una unidad implementada por un `scope`."""
    payload: dict = {"scope": scope, "module": module}
    if source_id is not None:
        payload["source_id"] = source_id
    if unit_path is not None:
        payload["unit_path"] = unit_path
    return evento(
        "scopes",
        article,
        payload,
        evidence=evidence if evidence is not None else [SCOPE_EVIDENCE],
        **kwargs,  # type: ignore[arg-type]
    )


def clasifica(
    article: str,
    unit_path: list | str | None = None,
    *,
    gaps: list | None = None,
    remisiones: list | None = None,
    exclusion: object | None = None,
    source_id: str | None = SOURCE,
    evidence: list[str] | None = None,
    **kwargs: object,
) -> dict:
    """Evento del módulo `clasifica`: los ejes de una unidad y sus remisiones."""
    payload: dict = {}
    if source_id is not None:
        payload["source_id"] = source_id
    if unit_path is not None:
        payload["unit_path"] = unit_path
    if gaps is not None:
        payload["gaps"] = gaps
    if remisiones is not None:
        payload["remisiones"] = remisiones
    if exclusion is not None:
        payload["exclusion"] = exclusion
    return evento("clasifica", article, payload, evidence=evidence, **kwargs)  # type: ignore[arg-type]


def ids(eventos: list[dict]) -> list[str]:
    return [evento["payload"]["id"] for evento in eventos]


def por_precepto(eventos: list[dict], article: str) -> list[dict]:
    return [evento for evento in eventos if evento["article"] == article]


# --------------------------------------------------------------------------------------
# 1. Contrato de la línea
# --------------------------------------------------------------------------------------


class TestContrato(RepoDePrueba):
    """El sobre de los eventos es el que la línea entiende, y `null` cuando falta el dato."""

    def test_sobre_comun_y_claves_obligatorias(self) -> None:
        self.escribir_fuente()
        eventos = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar")
            ),
        )
        self.assertEqual(len(eventos), 2)
        for event in eventos:
            self.assertEqual(
                list(event),
                [
                    "kind",
                    "boe_id",
                    "article",
                    "tax_year",
                    "source_commit",
                    "evidence",
                    "review_required",
                    "payload",
                ],
            )
            self.assertEqual(event["kind"], "inv_faltantes")
            self.assertRegex(event["kind"], r"^[a-z][a-z0-9_]*$")
            self.assertEqual(event["boe_id"], BOE)
            self.assertEqual(event["article"], "art-24")
            self.assertRegex(event["article"], r"^(art|da|dt|dd|df)-[a-z0-9]+(?:-[a-z]+)?$")
            self.assertEqual(event["tax_year"], 2026)
            self.assertEqual(event["source_commit"], COMMIT)
            self.assertTrue(event["evidence"])
            self.assertIsInstance(event["review_required"], bool)
            json.dumps(event, ensure_ascii=False)  # serializable sin ayuda

    def test_payload_lleva_source_id_unit_path_y_datos_especificos(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-24", [unidad(["3", "a"])], estado="sin_citar"))
        )
        payload = evento_salida["payload"]
        self.assertEqual(payload["source_id"], SOURCE)
        self.assertEqual(payload["unit_path"], ["3", "a"])
        self.assertEqual(payload["unit_label"], "art. 24.3.a)")
        self.assertEqual(payload["tipo"], "faltante")
        self.assertEqual(payload["destino"], "faltante")
        self.assertEqual(payload["local_path"], LOCAL)
        self.assertRegex(payload["priority"], r"^(alta|media|baja)$")
        for clave in (
            "estado",
            "priority_score",
            "priority_reasons",
            "order",
            "depends_on",
            "dependents",
            "remisiones",
            "gaps",
            "cobertura",
            "exclusion",
            "denominador",
            "motivos_revision",
            "fuentes",
        ):
            self.assertIn(clave, payload)

    def test_unit_path_vacio_es_el_precepto_entero(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("da-61", [unidad([])], estado="sin_citar"))
        )
        self.assertEqual(evento_salida["payload"]["unit_path"], [])
        self.assertEqual(evento_salida["payload"]["unit_label"], "DA 61")
        self.assertEqual(evento_salida["article"], "da-61")

    def test_article_se_normaliza_a_la_clave_del_registro(self) -> None:
        self.escribir_fuente()
        for crudo, esperado in (
            ("art. 24", "art-24"),
            ("24", "art-24"),
            ("art-24", "art-24"),
            ("DA 61.ª", "da-61"),
            ("disposición final única", "df-unica"),
        ):
            eventos = lg_inv_faltantes.run(
                self.root, self.eventos(inventario(crudo, [unidad([])], estado="sin_citar"))
            )
            self.assertTrue(eventos, crudo)
            self.assertEqual(eventos[0]["article"], esperado, crudo)

    def test_un_ordinal_en_palabras_no_se_interpreta(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root, self.eventos(inventario("disposición adicional sexagésima primera", [unidad([])]))
        )
        self.assertEqual(resumen["events"], [])
        self.assertTrue(resumen["problemas"]["inventario"])
        self.assertIn("articulo_no_interpretable", resumen["problemas"]["inventario"][0])

    def test_unidad_ilegible_no_se_cuenta_como_cubierta(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad("3 bis ¿?"), unidad(["1"])], estado="sin_citar")
            ),
        )
        self.assertEqual(len(resumen["no_interpretadas"]), 1)
        self.assertEqual(resumen["no_interpretadas"][0]["motivo"], "unidad_no_interpretable")
        self.assertEqual([evento["payload"]["unit_path"] for evento in resumen["events"]], [["1"]])

    def test_commit_ausente_queda_en_null_y_no_se_inventa(self) -> None:
        self.escribir_fuente()
        self.escribir_manifest(manifest([{"id": SOURCE, "boe_id": BOE, "tax_year": 2026, "local_path": LOCAL}]))
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar"))
        )
        self.assertIsNone(evento_salida["source_commit"])

    def test_sin_evidencia_de_linea_la_evidencia_es_el_fichero_y_pide_revision(self) -> None:
        self.escribir_fuente()
        crudo = inventario("art-24", [unidad(["1"])], estado="sin_citar", evidence=[])
        (evento_salida,) = lg_inv_faltantes.run(self.root, self.eventos(crudo))
        self.assertEqual(evento_salida["evidence"], [LOCAL])
        self.assertTrue(evento_salida["review_required"])
        self.assertIn("sin_evidencia_de_linea", evento_salida["payload"]["motivos_revision"])

    def test_un_commit_que_no_es_una_huella_pide_revision(self) -> None:
        self.escribir_fuente()
        self.escribir_manifest(
            manifest(
                [{"id": SOURCE, "boe_id": BOE, "tax_year": 2026, "local_path": LOCAL, "commit": "no-es-un-sha"}]
            )
        )
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar"))
        )
        self.assertEqual(evento_salida["source_commit"], "no-es-un-sha")
        self.assertTrue(evento_salida["review_required"])
        self.assertIn("commit_no_fijado", evento_salida["payload"]["motivos_revision"])

    def test_kind_de_otro_modulo_no_se_interpreta(self) -> None:
        resumen = lg_inv_faltantes.summary(
            self.root, self.eventos(evento("grafo", "art-24", {"source_id": SOURCE}))
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["otros"]["eventos"], 1)
        self.assertEqual(resumen["otros"]["kinds"], [{"kind": "grafo", "eventos": 1}])

    def test_depends_on_usa_la_clave_que_acepta_la_cola(self) -> None:
        self.escribir_fuente()
        eventos = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["2"])], estado="sin_citar"),
                inventario("art-85", [unidad([])], estado="sin_citar"),
                clasifica("art-24", ["2"], remisiones=[{"article": "85"}]),
            ),
        )
        dependiente = por_precepto(eventos, "art-24")[0]
        self.assertEqual(dependiente["payload"]["depends_on"], [f"{SOURCE}#art-85"])
        patron = re.compile(r"^[A-Za-z0-9_.-]+#(?:art|da|dt|dd|df)-[a-z0-9]+(?:-[a-z]+)?$")
        for clave in dependiente["payload"]["depends_on"]:
            self.assertRegex(clave, patron)


# --------------------------------------------------------------------------------------
# 2. Prioridad: alta, media y baja con motivos
# --------------------------------------------------------------------------------------


class TestPrioridad(RepoDePrueba):
    """La prioridad se explica sola: cada punto tiene su motivo y el orden no la cambia."""

    def test_precepto_entero_sin_evidencia_es_media(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-85", [unidad([])], estado="sin_citar"))
        )
        payload = evento_salida["payload"]
        # 25 sin_citar + 8 precepto sin cobertura + 8 precepto entero
        self.assertEqual(payload["priority_score"], 41)
        self.assertEqual(payload["priority"], "media")
        self.assertIn("estado_sin_citar: +25", payload["priority_reasons"])
        self.assertIn("precepto_sin_cobertura: +8", payload["priority_reasons"])
        self.assertIn("precepto_entero: +8", payload["priority_reasons"])

    def test_excepcion_y_remision_suben_una_unidad_alta(self) -> None:
        self.escribir_fuente()
        eventos = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                clasifica("art-24", ["1"], gaps=["excepcion", "remision"]),
            ),
        )
        payload = eventos[0]["payload"]
        # 32 cita + 18 excepción + 6 remisión (media, por peso decreciente) + 8 sin cobertura
        self.assertEqual(payload["priority_score"], 64)
        self.assertEqual(payload["priority"], "alta")
        self.assertEqual(payload["gaps"], ["excepcion", "remision"])
        self.assertIn("eje_remision: +6", payload["priority_reasons"])

    def test_la_prioridad_no_depende_del_orden_de_entrada(self) -> None:
        self.escribir_fuente()
        bloques = [
            inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
            inventario("art-85", [unidad([])], estado="sin_citar"),
            clasifica("art-24", ["2"], gaps=["ambiguedad"]),
            clasifica("art-24", ["1"], gaps=["excepcion"]),
        ]
        directo = lg_inv_faltantes.run(self.root, bloques)
        inverso = lg_inv_faltantes.run(self.root, list(reversed(bloques)))
        self.assertEqual(json.dumps(directo, sort_keys=True), json.dumps(inverso, sort_keys=True))

    def test_la_ambiguedad_pide_revision_y_no_crea_faltante_por_si_sola(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
                clasifica("art-24", ["1"], gaps=["ambiguedad"]),
                scopes("art-24", ["2"]),
            ),
        )
        faltante = por_precepto(resumen["events"], "art-24")[0]
        self.assertEqual(faltante["payload"]["unit_path"], ["1"])
        self.assertTrue(faltante["review_required"])
        self.assertIn("ambiguedad_declarada", faltante["payload"]["motivos_revision"])
        self.assertEqual(resumen["contadores"]["faltantes"], 1)

    def test_una_letra_en_un_precepto_parcialmente_cubierto_es_baja(self) -> None:
        self.escribir_fuente()
        eventos = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario(
                    "art-24",
                    [unidad(["1"]), unidad(["2"]), unidad(["2", "a"])],
                    estado="cita_sin_formalizar",
                ),
                scopes("art-24", ["1"]),
                inventario("art-85", [unidad([])], estado="cita_sin_formalizar"),
            ),
        )
        letra = [evento for evento in eventos if evento["payload"]["unit_path"] == ["2", "a"]][0]
        # 32 cita - 5 subdivisión profunda: el precepto sí tiene una unidad cubierta
        self.assertEqual(letra["payload"]["priority_score"], 27)
        self.assertEqual(letra["payload"]["priority"], "baja")
        self.assertIn("subdivision_profunda: -5", letra["payload"]["priority_reasons"])

    def test_el_precepto_cubierto_en_bloque_no_cubre_sus_apartados(self) -> None:
        self.escribir_fuente()
        eventos = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                scopes("art-24", []),
            ),
        )
        (evento_salida,) = eventos
        payload = evento_salida["payload"]
        self.assertEqual(payload["unit_path"], ["1"])
        self.assertTrue(payload["cobertura"]["articulo_cubierto"])
        self.assertEqual(payload["priority"], "baja")  # 30 - 8
        self.assertEqual(payload["priority_score"], 22)
        self.assertIn("precepto_cubierto_en_bloque: -10", payload["priority_reasons"])


# --------------------------------------------------------------------------------------
# 3. Cobertura parcial y denominador por ejercicio
# --------------------------------------------------------------------------------------


class TestCoberturaYDenominador(RepoDePrueba):
    """Cada unidad del universo cae en una sola categoría, y el ratio se calcula sin exclusiones."""

    def test_cobertura_parcial_de_un_precepto(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario(
                    "art-24",
                    [unidad(["1"]), unidad(["2"]), unidad(["3"])],
                    estado="cita_sin_formalizar",
                ),
                inventario("art-24", [unidad(["1"], "formalizado")]),  # el inventario lo da por hecho
                scopes("art-24", ["2"]),
            ),
        )
        self.assertEqual(resumen["contadores"]["unidades"], 3)
        self.assertEqual(resumen["contadores"]["cubiertas"], 2)
        self.assertEqual(resumen["contadores"]["faltantes"], 1)
        self.assertEqual([evento["payload"]["unit_path"] for evento in resumen["events"]], [["3"]])
        (fila,) = resumen["denominador"]
        self.assertEqual(fila["unidades"], 3)
        self.assertEqual(fila["cubiertas"], 2)
        self.assertEqual(fila["faltantes"], 1)
        self.assertEqual(fila["ratio_cobertura"], 0.6667)

    def test_el_denominador_es_por_ejercicio(self) -> None:
        self.escribir_manifest(
            manifest(
                [
                    {"id": SOURCE, "boe_id": BOE, "tax_year": 2026, "local_path": LOCAL, "commit": COMMIT},
                    {
                        "id": SOURCE_OTRA,
                        "boe_id": BOE_OTRA,
                        "tax_year": 2027,
                        "local_path": "sources/rirpf_439_2007/2027/BOE-A-2007-6820.md",
                        "commit": COMMIT_OTRA,
                    },
                ]
            )
        )
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
                scopes("art-24", ["1"]),
                inventario(
                    "art-5",
                    [unidad([])],
                    estado="sin_citar",
                    source_id=SOURCE_OTRA,
                    boe_id=BOE_OTRA,
                    tax_year=2027,
                    commit=COMMIT_OTRA,
                ),
            ),
        )
        filas = {fila["tax_year"]: fila for fila in resumen["denominador"]}
        self.assertEqual(sorted(filas), [2026, 2027])
        self.assertEqual(filas[2026]["source_id"], SOURCE)
        self.assertEqual(filas[2026]["ratio_cobertura"], 0.5)
        self.assertEqual(filas[2027]["source_id"], SOURCE_OTRA)
        self.assertEqual(filas[2027]["ratio_cobertura"], 0.0)
        self.assertEqual(filas[2027]["faltantes"], 1)
        evento_2027 = resumen["events"][0]
        self.assertEqual(evento_2027["tax_year"], 2027)
        self.assertEqual(evento_2027["boe_id"], BOE_OTRA)
        self.assertEqual(evento_2027["payload"]["denominador"]["ejercicio"]["tax_year"], 2027)

    def test_el_denominador_de_cada_evento_trae_ejercicio_y_articulo(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
                scopes("art-24", ["1"]),
            ),
        )
        bloque = evento_salida["payload"]["denominador"]
        self.assertEqual(bloque["ejercicio"]["unidades"], 2)
        self.assertEqual(bloque["ejercicio"]["denominador"], 2)
        self.assertEqual(bloque["articulo"]["cubiertas"], 1)
        self.assertEqual(bloque["articulo"]["faltantes"], 1)

    def test_cuadre_de_contadores(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario(
                    "art-24",
                    [unidad(["1"]), unidad(["2"]), unidad(["3"]), unidad(["4"])],
                    estado="cita_sin_formalizar",
                ),
                scopes("art-24", ["1"]),
                clasifica("art-24", ["4"], exclusion={"motivo": "no computacional", "evidencia": [LINEA]}),
            ),
        )
        contadores = resumen["contadores"]
        self.assertEqual(
            contadores["unidades"], contadores["cubiertas"] + contadores["excluidas"] + contadores["faltantes"]
        )
        self.assertEqual(
            contadores["faltantes"], contadores["alta"] + contadores["media"] + contadores["baja"]
        )


# --------------------------------------------------------------------------------------
# 4. Exclusiones justificadas
# --------------------------------------------------------------------------------------


class TestExclusiones(RepoDePrueba):
    """Una exclusión saca del denominador solo con evidencia, y nunca tapa una cobertura."""

    def test_exclusion_con_evidencia_no_genera_faltante_ni_cuenta_en_el_denominador(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="sin_citar"),
                clasifica(
                    "art-24",
                    ["2"],
                    exclusion={"motivo": "no computacional", "evidencia": [f"{LOCAL}:990"]},
                ),
            ),
        )
        self.assertEqual([evento["payload"]["unit_path"] for evento in resumen["events"]], [["1"]])
        (fila,) = resumen["denominador"]
        self.assertEqual(fila["unidades"], 2)
        self.assertEqual(fila["excluidas"], 1)
        self.assertEqual(fila["denominador"], 1)
        self.assertEqual(fila["ratio_cobertura"], 0.0)

    def test_exclusion_sin_evidencia_no_excluye_y_pide_revision(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="sin_citar"),
                clasifica("art-24", ["1"], exclusion="no se modela", evidence=[]),
            ),
        )
        # La evidencia del sobre sigue siendo válida: se usa como soporte de la exclusión.
        self.assertEqual(resumen["contadores"]["excluidas"], 0)
        self.assertEqual(resumen["contadores"]["faltantes"], 1)

    def test_una_exclusion_sin_ninguna_evidencia_es_una_duda(self) -> None:
        self.escribir_fuente()
        crudo = clasifica("art-24", ["1"], exclusion="no se modela", evidence=[])
        resumen = lg_inv_faltantes.summary(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar", evidence=[]), crudo)
        )
        self.assertEqual(resumen["contadores"]["excluidas"], 0)
        (faltante,) = resumen["events"]
        self.assertIn("exclusion_sin_evidencia", faltante["payload"]["motivos_revision"])
        self.assertTrue(faltante["review_required"])

    def test_una_exclusion_no_tapa_una_cobertura(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                scopes("art-24", ["1"]),
                clasifica("art-24", ["1"], exclusion={"motivo": "no computacional", "evidencia": [f"{LOCAL}:990"]}),
            ),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["contadores"]["cubiertas"], 1)
        self.assertEqual(resumen["contadores"]["excluidas"], 0)

    def test_la_exclusion_del_inventario_es_la_del_precepto(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario(
                    "art-24",
                    [unidad(["1"])],
                    estado="exclusion_justificada",
                    exclusion={"motivo": "no computacional", "evidencia": [f"{LOCAL}:990"]},
                )
            ),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["contadores"]["excluidas"], 1)


# --------------------------------------------------------------------------------------
# 5. Cambio: la entrada cambia y el backlog responde
# --------------------------------------------------------------------------------------


class TestCambio(RepoDePrueba):
    """Una cobertura nueva quita un faltante; una unidad nueva lo añade."""

    def test_anadir_cobertura_quita_el_faltante(self) -> None:
        self.escribir_fuente()
        base = [
            inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
        ]
        antes = lg_inv_faltantes.summary(self.root, self.eventos(*base))
        self.assertEqual(len(antes["events"]), 2)
        self.assertEqual(antes["denominador"][0]["ratio_cobertura"], 0.0)

        despues = lg_inv_faltantes.summary(self.root, self.eventos(*base, scopes("art-24", ["1"])))
        self.assertEqual([evento["payload"]["unit_path"] for evento in despues["events"]], [["2"]])
        self.assertEqual(despues["denominador"][0]["ratio_cobertura"], 0.5)
        self.assertEqual(despues["contadores"]["cubiertas"], 1)

    def test_anadir_una_unidad_al_inventario_anade_un_faltante(self) -> None:
        self.escribir_fuente()
        antes = lg_inv_faltantes.summary(
            self.root,
            self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar")),
        )
        despues = lg_inv_faltantes.summary(
            self.root,
            self.eventos(inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="sin_citar")),
        )
        self.assertEqual(len(antes["events"]), 1)
        self.assertEqual(len(despues["events"]), 2)
        self.assertEqual(despues["denominador"][0]["unidades"], 2)
        self.assertEqual(despues["denominador"][0]["ratio_cobertura"], 0.0)

    def test_quitar_la_cobertura_devuelve_el_faltante(self) -> None:
        self.escribir_fuente()
        inventario_evento = inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar")
        con = lg_inv_faltantes.summary(self.root, self.eventos(inventario_evento, scopes("art-24", ["1"])))
        sin = lg_inv_faltantes.summary(self.root, self.eventos(inventario_evento))
        self.assertEqual(con["events"], [])
        self.assertEqual(len(sin["events"]), 1)
        self.assertEqual(sin["contadores"]["faltantes"], 1)

    def test_el_cambio_de_ejercicio_no_mezcla_denominadores(self) -> None:
        self.escribir_manifest(
            manifest(
                [
                    {"id": SOURCE, "boe_id": BOE, "tax_year": 2026, "local_path": LOCAL, "commit": COMMIT},
                    {
                        "id": SOURCE_OTRA,
                        "boe_id": BOE_OTRA,
                        "tax_year": 2027,
                        "local_path": "sources/rirpf_439_2007/2027/BOE-A-2007-6820.md",
                        "commit": COMMIT_OTRA,
                    },
                ]
            )
        )
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad([])], estado="sin_citar"),
                inventario(
                    "art-5",
                    [unidad([])],
                    estado="sin_citar",
                    source_id=SOURCE_OTRA,
                    boe_id=BOE_OTRA,
                    tax_year=2027,
                    commit=COMMIT_OTRA,
                ),
            ),
        )
        self.assertEqual(len(resumen["events"]), 2)
        self.assertEqual({evento["payload"]["denominador"]["ejercicio"]["unidades"] for evento in resumen["events"]}, {1})


# --------------------------------------------------------------------------------------
# 6. Dependencias y orden
# --------------------------------------------------------------------------------------


class TestDependencias(RepoDePrueba):
    """El orden respeta las remisiones y un ciclo se marca, no se borra."""

    def test_el_precepto_al_que_se_remite_va_antes(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["2"])], estado="sin_citar"),
                inventario("art-85", [unidad([])], estado="sin_citar"),
                clasifica("art-24", ["2"], remisiones=[{"article": "85"}]),
            ),
        )
        orden = [evento["article"] for evento in resumen["events"]]
        self.assertEqual(orden, ["art-85", "art-24"])
        primero, segundo = resumen["events"]
        self.assertEqual(primero["payload"]["order"], 1)
        self.assertEqual(segundo["payload"]["order"], 2)
        self.assertEqual(segundo["payload"]["depends_on"], [f"{SOURCE}#art-85"])
        self.assertEqual(primero["payload"]["dependents"], [f"{SOURCE}#art-24"])

    def test_remision_sin_faltante_en_la_tanda_queda_como_nota(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["2"])], estado="sin_citar"),
                clasifica("art-24", ["2"], remisiones=[{"article": "85"}]),
            ),
        )
        self.assertEqual(evento_salida["payload"]["depends_on"], [])
        (remision,) = evento_salida["payload"]["remisiones"]
        self.assertEqual(remision["motivo"], "sin_faltante_en_la_tanda")
        self.assertEqual(remision["target"], f"{SOURCE}#art-85")

    def test_remision_al_propio_precepto_no_crea_dependencia(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["2"])], estado="sin_citar"),
                clasifica("art-24", ["2"], remisiones=[{"article": "24"}]),
            ),
        )
        self.assertEqual(evento_salida["payload"]["depends_on"], [])
        self.assertEqual(
            evento_salida["payload"]["remisiones"][0]["motivo"], "remision_al_propio_precepto"
        )

    def test_un_ciclo_se_marca_y_no_se_pierde(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad([])], estado="sin_citar"),
                inventario("art-85", [unidad([])], estado="sin_citar"),
                clasifica("art-24", [], remisiones=[{"article": "85"}]),
                clasifica("art-85", [], remisiones=[{"article": "24"}]),
            ),
        )
        self.assertEqual(len(resumen["events"]), 2)
        self.assertEqual(resumen["contadores"]["ciclos"], 2)
        for event in resumen["events"]:
            self.assertTrue(event["review_required"])
            self.assertIn("ciclo_de_remisiones", event["payload"]["motivos_revision"])

    def test_remision_a_otra_norma_fijada(self) -> None:
        self.escribir_manifest(
            manifest(
                [
                    {"id": SOURCE, "boe_id": BOE, "tax_year": 2026, "local_path": LOCAL, "commit": COMMIT},
                    {
                        "id": SOURCE_OTRA,
                        "boe_id": BOE_OTRA,
                        "tax_year": 2026,
                        "local_path": "sources/lirpf_35_2006/2026/BOE-A-2007-6820.md",
                        "commit": COMMIT_OTRA,
                    },
                ]
            )
        )
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad([])], estado="sin_citar"),
                inventario("art-9", [unidad([])], estado="sin_citar", source_id=SOURCE_OTRA, boe_id=BOE_OTRA, commit=COMMIT_OTRA),
                clasifica("art-24", [], remisiones=[{"source_id": SOURCE_OTRA, "article": "9"}]),
            ),
        )
        orden = [(evento["article"], evento["payload"]["source_id"]) for evento in resumen["events"]]
        self.assertEqual(orden, [("art-9", SOURCE_OTRA), ("art-24", SOURCE)])
        self.assertEqual(resumen["events"][1]["payload"]["depends_on"], [f"{SOURCE_OTRA}#art-9"])


# --------------------------------------------------------------------------------------
# 7. Fuentes ausentes: el cruce degrada, no inventa
# --------------------------------------------------------------------------------------


class TestFuentesAusentes(RepoDePrueba):
    """Sin un módulo de la línea no se rellena el hueco: se dice."""

    def test_sin_inventario_no_hay_universo_ni_eventos(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(self.root, self.eventos(scopes("art-24", ["1"])))
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["fuentes"]["inventario"], "ausente")
        self.assertEqual(resumen["contadores"]["unidades"], 0)

    def test_sin_scopes_la_cobertura_es_la_del_inventario(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar")),
        )
        self.assertEqual(resumen["fuentes"]["scopes"], "ausente")
        self.assertEqual(len(resumen["events"]), 2)
        for event in resumen["events"]:
            self.assertEqual(event["payload"]["fuentes"]["scopes"], "ausente")
            self.assertEqual(event["payload"]["cobertura"]["scopes"], [])

    def test_sin_clasifica_no_hay_ejes_ni_exclusiones(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar")),
        )
        self.assertEqual(resumen["fuentes"]["clasifica"], "ausente")
        (evento_salida,) = resumen["events"]
        self.assertEqual(evento_salida["payload"]["gaps"], [])
        self.assertIsNone(evento_salida["payload"]["exclusion"])

    def test_una_fuente_no_fijada_no_produce_eventos(self) -> None:
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(inventario("art-24", [unidad(["1"])], source_id="NORMA_INVENTADA")),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["sin_fuente"][0]["motivo"], "fuente_no_fijada")
        self.assertEqual(resumen["sin_fuente"][0]["source_id"], "NORMA_INVENTADA")

    def test_sin_manifest_no_hay_nada_que_cruzar(self) -> None:
        (self.root / "sources" / "MANIFEST.json").unlink()
        resumen = lg_inv_faltantes.summary(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], source_id=None))
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(len(resumen["sin_fuente"]), 1)

    def test_la_fuente_se_resuelve_por_boe_y_ejercicio_si_falta_source_id(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar", source_id=None))
        )
        self.assertEqual(evento_salida["payload"]["source_id"], SOURCE)
        self.assertEqual(evento_salida["source_commit"], COMMIT)


# --------------------------------------------------------------------------------------
# 8. Idempotencia
# --------------------------------------------------------------------------------------


class TestIdempotencia(RepoDePrueba):
    """Dos ejecuciones con la misma entrada dan lo mismo, y no se escribe nada en la raíz."""

    def _instantanea(self) -> list[tuple[str, int, int]]:
        return sorted(
            (path.relative_to(self.root).as_posix(), path.stat().st_size, path.stat().st_mtime_ns)
            for path in self.root.rglob("*")
            if path.is_file()
        )

    def test_dos_ejecuciones_son_identicas(self) -> None:
        self.escribir_fuente()
        bloques = self.eventos(
            inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
            inventario("art-85", [unidad([])], estado="sin_citar"),
            scopes("art-24", ["1"]),
            clasifica("art-24", ["2"], gaps=["excepcion"], remisiones=[{"article": "85"}]),
        )
        primera = lg_inv_faltantes.run(self.root, bloques)
        segunda = lg_inv_faltantes.run(self.root, bloques)
        self.assertEqual(json.dumps(primera, ensure_ascii=False), json.dumps(segunda, ensure_ascii=False))
        self.assertEqual(
            json.dumps(lg_inv_faltantes.summary(self.root, bloques), ensure_ascii=False),
            json.dumps(lg_inv_faltantes.summary(self.root, bloques), ensure_ascii=False),
        )

    def test_no_escribe_nada_en_la_raiz(self) -> None:
        self.escribir_fuente()
        antes = self._instantanea()
        lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar"))
        )
        lg_inv_faltantes.summary(
            self.root, self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar"))
        )
        self.assertEqual(antes, self._instantanea())

    def test_el_orden_de_entrada_no_cambia_el_resultado(self) -> None:
        self.escribir_fuente()
        bloques = [
            inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
            scopes("art-24", ["2"]),
            clasifica("art-24", ["1"], gaps=["procedimiento"]),
            inventario("da-61", [unidad([])], estado="sin_citar"),
        ]
        referencia = json.dumps(lg_inv_faltantes.run(self.root, bloques), sort_keys=True)
        for permutation in (
            list(reversed(bloques)),
            bloques[1:] + bloques[:1],
            bloques[2:] + bloques[:2],
        ):
            self.assertEqual(
                referencia,
                json.dumps(lg_inv_faltantes.run(self.root, permutation), sort_keys=True),
            )

    def test_dos_eventos_del_mismo_precepto_se_funden_sin_duplicar(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                inventario("art-24", [unidad(["1"])], estado="sin_citar"),
            ),
        )
        self.assertEqual(len(resumen["events"]), 1)
        self.assertEqual(resumen["contadores"]["unidades"], 1)


# --------------------------------------------------------------------------------------
# 9. Desacuerdo entre inventario y scopes
# --------------------------------------------------------------------------------------


class TestDesacuerdo(RepoDePrueba):
    """Si la cobertura y el inventario no coinciden, gana la cobertura y se revisa."""

    def test_scopes_cubre_lo_que_el_inventario_da_por_citado(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                scopes("art-24", ["1"]),
            ),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["contadores"]["cubiertas"], 1)
        (desacuerdo,) = resumen["desacuerdos"]
        self.assertEqual(desacuerdo["motivo"], "desacuerdo_inventario_scopes")
        self.assertEqual(desacuerdo["unit_path"], ["1"])
        self.assertEqual(desacuerdo["inventario"], "cita_sin_formalizar")
        self.assertEqual(desacuerdo["scopes"][0]["scope"], "rendimiento_parentesco")

    def test_si_los_dos_coinciden_no_hay_desacuerdo(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"], "formalizado")], estado="formalizado"),
                scopes("art-24", ["1"]),
            ),
        )
        self.assertEqual(resumen["desacuerdos"], [])
        self.assertEqual(resumen["contadores"]["cubiertas"], 1)


# --------------------------------------------------------------------------------------
# 10. La cola de la línea entiende estos eventos
# --------------------------------------------------------------------------------------


class TestConsumiblePorLaLinea(RepoDePrueba):
    """El validador real de la cola de LG19 acepta los eventos sin un solo motivo."""

    def test_validate_event_de_lg_cola_acepta_los_eventos(self) -> None:
        try:
            import lg_cola
        except Exception as error:  # pragma: no cover - dependencia de la línea, no del módulo
            self.skipTest(f"la cola de la línea no está disponible: {error}")
        self.escribir_fuente()
        eventos = lg_inv_faltantes.run(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="cita_sin_formalizar"),
                inventario("art-85", [unidad([])], estado="sin_citar"),
                clasifica("art-24", ["1"], gaps=["excepcion"], remisiones=[{"article": "85"}]),
            ),
        )
        self.assertTrue(eventos)
        manifest_data = json.loads((self.root / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
        for event in eventos:
            veredicto = lg_cola.validate_event(self.root, event, manifest_data)
            self.assertTrue(veredicto["ok"], veredicto["motivos"])
            self.assertEqual(veredicto["motivos"], [])


# --------------------------------------------------------------------------------------
# 11. CLI
# --------------------------------------------------------------------------------------


class TestCLI(RepoDePrueba):
    """La CLI devuelve lo mismo que la API y sus códigos de salida son los documentados."""

    def _escribir_eventos(self, bloques: list[dict]) -> Path:
        path = self.root / "eventos.json"
        path.write_text(json.dumps(bloques, ensure_ascii=False), encoding="utf-8")
        return path

    def _ejecutar(self, *argv: str) -> tuple[int, str, str]:
        salida, errores = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(errores):
            codigo = lg_inv_faltantes.main(list(argv))
        return codigo, salida.getvalue(), errores.getvalue()

    def test_run_devuelve_los_eventos(self) -> None:
        self.escribir_fuente()
        path = self._escribir_eventos(self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar")))
        codigo, salida, _ = self._ejecutar("run", "--root", str(self.root), "--events", str(path))
        self.assertEqual(codigo, 0)
        self.assertEqual(len(json.loads(salida)), 1)
        self.assertEqual(json.loads(salida)[0]["kind"], "inv_faltantes")

    def test_faltantes_y_denominador(self) -> None:
        self.escribir_fuente()
        path = self._escribir_eventos(
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                clasifica("art-24", ["1"], gaps=["excepcion", "remision"]),
            )
        )
        codigo, salida, _ = self._ejecutar("faltantes", "--root", str(self.root), "--events", str(path))
        self.assertEqual(codigo, 0)
        self.assertEqual(json.loads(salida)[0]["priority"], "alta")
        codigo, salida, _ = self._ejecutar("denominador", "--root", str(self.root), "--events", str(path))
        self.assertEqual(codigo, 0)
        (fila,) = json.loads(salida)
        self.assertEqual(fila["denominador"], 1)
        self.assertEqual(fila["ratio_cobertura"], 0.0)

    def test_summary_cuenta_los_eventos(self) -> None:
        self.escribir_fuente()
        path = self._escribir_eventos(self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar")))
        codigo, salida, _ = self._ejecutar("summary", "--root", str(self.root), "--events", str(path))
        self.assertEqual(codigo, 0)
        resumen = json.loads(salida)
        self.assertEqual(resumen["eventos"], 1)
        self.assertNotIn("events", resumen)

    def test_fail_on_alta(self) -> None:
        self.escribir_fuente()
        path = self._escribir_eventos(
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="cita_sin_formalizar"),
                clasifica("art-24", ["1"], gaps=["excepcion", "remision"]),
            )
        )
        codigo, _, _ = self._ejecutar("run", "--root", str(self.root), "--events", str(path), "--fail-on-alta")
        self.assertEqual(codigo, 1)

    def test_sin_faltantes_de_alta_no_falla(self) -> None:
        self.escribir_fuente()
        path = self._escribir_eventos(self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar")))
        codigo, _, _ = self._ejecutar("run", "--root", str(self.root), "--events", str(path), "--fail-on-alta")
        self.assertEqual(codigo, 0)

    def test_strict_avisa_de_los_modulos_ausentes(self) -> None:
        self.escribir_fuente()
        path = self._escribir_eventos(self.eventos(inventario("art-24", [unidad(["1"])], estado="sin_citar")))
        codigo, _, errores = self._ejecutar("run", "--root", str(self.root), "--events", str(path), "--strict")
        self.assertEqual(codigo, 1)
        self.assertIn("clasifica", errores)
        self.assertIn("scopes", errores)

    def test_eventos_ilegibles_salen_con_dos(self) -> None:
        (self.root / "roto.json").write_text("{no es json", encoding="utf-8")
        codigo, _, errores = self._ejecutar("run", "--root", str(self.root), "--events", str(self.root / "roto.json"))
        self.assertEqual(codigo, 2)
        self.assertIn("ilegibles", errores)

    def test_raiz_inexistente_sale_con_dos(self) -> None:
        codigo, _, errores = self._ejecutar("run", "--root", str(self.root / "no-existe"))
        self.assertEqual(codigo, 2)
        self.assertIn("raíz inexistente", errores)

    def test_sin_eventos_no_hay_salida(self) -> None:
        codigo, salida, _ = self._ejecutar("run", "--root", str(self.root))
        self.assertEqual(codigo, 0)
        self.assertEqual(json.loads(salida), [])


class TestFormasDeEntrada(RepoDePrueba):
    """Las formas documentadas de `unit_path` se leen igual, y lo ilegible no se adivina."""

    def test_unit_path_de_dos_elementos_en_scopes_es_una_sola_unidad(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["3"]), unidad(["3", "a"])], estado="cita_sin_formalizar"),
                evento("scopes", "art-24", {"source_id": SOURCE, "unit_path": ["3", "a"], "scope": "s"}),
            ),
        )
        self.assertEqual(resumen["contadores"]["cubiertas"], 1)
        self.assertEqual([evento_salida["payload"]["unit_path"] for evento_salida in resumen["events"]], [["3"]])

    def test_scopes_puede_declarar_varias_unidades(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["3"]), unidad(["3", "a"])], estado="cita_sin_formalizar"),
                evento(
                    "scopes",
                    "art-24",
                    {"source_id": SOURCE, "unit_path": [["3"], ["3", "a"]], "scope": "s"},
                ),
            ),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["contadores"]["cubiertas"], 2)

    def test_clasifica_sin_unit_path_habla_del_precepto_entero(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"]), unidad(["2"])], estado="sin_citar"),
                evento("clasifica", "art-24", {"source_id": SOURCE, "gaps": ["excepcion"]}),
            ),
        )
        self.assertEqual(len(resumen["events"]), 2)
        for evento_salida in resumen["events"]:
            self.assertIn("excepcion", evento_salida["payload"]["gaps"])

    def test_clasifica_con_unidad_ilegible_es_una_duda(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                inventario("art-24", [unidad(["1"])], estado="sin_citar"),
                evento("clasifica", "art-24", {"source_id": SOURCE, "unit_path": ["3 bis ¿?"]}),
            ),
        )
        self.assertTrue(resumen["problemas"]["clasifica"])
        self.assertEqual(len(resumen["events"]), 1)

    def test_una_unidad_del_inventario_sin_identificador_es_el_precepto_entero(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root, self.eventos(inventario("art-24", [{"status": "sin_citar"}]))
        )
        self.assertEqual(evento_salida["payload"]["unit_path"], [])
        self.assertEqual(evento_salida["payload"]["estado"], "sin_citar")

    def test_unidad_con_apartado_y_letra_se_monta(self) -> None:
        self.escribir_fuente()
        (evento_salida,) = lg_inv_faltantes.run(
            self.root,
            self.eventos(inventario("art-24", [{"apartado": "3", "letra": "b", "estado": "sin_citar"}])),
        )
        self.assertEqual(evento_salida["payload"]["unit_path"], ["3", "b"])
        self.assertEqual(evento_salida["payload"]["unit_label"], "art. 24.3.b)")


def evento_inventario_unidad(
    article: str,
    unit_path: list | None = None,
    *,
    nivel: str = "apartado",
    eje: str | None = None,
    estado_inventario: str | None = None,
    cuenta: bool = True,
    motivo_no_cuenta: str | None = None,
    gaps: list | None = None,
    excluido_por: list | None = None,
    estado_delta: str = "nuevo",
) -> dict:
    """Evento con la forma real de `lg_inv_inventario`: uno por unidad, con `datos` y `cuenta`."""
    return evento(
        "inv_inventario",
        article,
        {
            "schema": "quod.lg.inv.unidad/1",
            "clave": f"{SOURCE}|2026|{COMMIT}|{'0' * 4}|{article}",
            "source_id": SOURCE,
            "unidad_id": article,
            "unit_path": list(unit_path or []),
            "nivel": nivel,
            "version": {"tax_year": 2026, "commit": COMMIT},
            "estado": estado_delta,
            "cuenta": cuenta,
            "motivo_no_cuenta": motivo_no_cuenta,
            "huella": "f" * 64,
            "resumen": {},
            "historial": [],
            "cambios": [],
            "datos": {
                "nivel": nivel,
                "precepto": article,
                "estado_inventario": estado_inventario,
                "eje": eje,
                "gaps": list(gaps or []),
                "excluido_por": list(excluido_por or []),
            },
            "ingesta": {},
        },
        evidence=[f"{LOCAL}#{article}", f"commit:{COMMIT}"],
    )


def evento_scopes_vinculo(
    article: str,
    unit_path: list | None = None,
    *,
    cuerpo: str = "implementado",
    scope: str = "rendimiento_parentesco",
    tipo: str = "vinculo",
) -> dict:
    """Evento con la forma real de `lg_inv_scopes`: `vinculo` con `implementacion.cuerpo`."""
    return evento(
        "inv_scopes",
        article,
        {
            "tipo": tipo,
            "source_id": SOURCE,
            "norma": SOURCE,
            "unit_path": list(unit_path or []),
            "unidad": article,
            "scope": scope,
            "module": "src/lirpf/rendimientos",
            "file": "src/lirpf/rendimientos.catala_en.md",
            "nivel": "apartado" if unit_path else "articulo",
            "cita": {"modo": "norma_en_la_seccion", "confianza": "alias", "apariciones": 1},
            "implementacion": {"cuerpo": cuerpo, "reglas": 4, "linea": 12},
            "validacion": {"estado_unidad": [], "estado_modulo": [], "tests": []},
        },
        evidence=[f"{SCOPE_EVIDENCE} «scope rendimiento_parentesco»"],
    )


def evento_scopes_huerfano(article: str, *, clase: str = "unidad_sin_scope") -> dict:
    """Evento con la forma real de `lg_inv_scopes` para un huérfano."""
    return evento(
        "inv_scopes",
        article,
        {
            "tipo": "huerfano",
            "source_id": SOURCE,
            "unit_path": [],
            "clase": clase,
            "scope": None,
            "file": LOCAL,
            "linea": 974,
            "unidad": article,
            "detalle": f"{SOURCE}#{article} está fijado en sources/ y ningún scope lo cita",
        },
        evidence=[f"{LOCAL}:974 «{article} sin scope»"],
    )


def evento_clasifica_etiquetas(
    article: str, unit_path: list | None, etiquetas: list, *, tipo: str = "unidad"
) -> dict:
    """Evento con la forma real de `lg_inv_clasifica`: `etiquetas` y evidencia por etiqueta."""
    payload = {
        "tipo": tipo,
        "clasifica": "quod.inv.clasifica/1",
        "source_id": SOURCE,
        "unit_path": list(unit_path or []),
        "unidad": article,
        "etiquetas": list(etiquetas),
        "orden_etiquetas": ["calculo", "definicion", "condicion", "excepcion", "tramite", "remision", "revision"],
        "etiquetas_multiples": len(etiquetas) > 1,
        "ocurrencias": {},
        "evidencia_por_etiqueta": {etiqueta: [f"{LOCAL}:974"] for etiqueta in etiquetas},
        "sin_etiqueta": not etiquetas,
        "gaps_precepto": [],
        "linea": 974,
        "lineas": [974, 990],
        "apartados": [],
        "notas_excluidas": False,
    }
    if tipo == "abstencion":
        payload["motivo"] = "sin_texto"
        payload["detalle"] = "el precepto no tiene texto indexado"
    return evento("inv_clasifica", article, payload, evidence=[f"{LOCAL}:974 "])


class TestFormasRealesDeLaLinea(RepoDePrueba):
    """Consume las formas que publican de verdad `inv_inventario`, `inv_clasifica` e `inv_scopes`."""

    def test_evento_por_unidad_del_inventario(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad("art-24", ["1"], eje="cita", gaps=["remision"]),
            ),
        )
        (evento_salida,) = resumen["events"]
        self.assertEqual(evento_salida["payload"]["unit_path"], ["1"])
        self.assertEqual(evento_salida["payload"]["estado"], "cita_sin_formalizar")
        self.assertIn("remision", evento_salida["payload"]["gaps"])
        self.assertEqual(evento_salida["source_commit"], COMMIT)

    def test_el_contenedor_del_inventario_no_cuenta(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad(
                    "art-24",
                    [],
                    nivel="articulo",
                    estado_inventario="cita_sin_formalizar",
                    cuenta=False,
                    motivo_no_cuenta="contenedor_de_apartados",
                ),
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
                evento_inventario_unidad("art-24", ["2"], eje="completa"),
            ),
        )
        self.assertEqual(resumen["contadores"]["unidades"], 2)
        self.assertEqual(resumen["contadores"]["cubiertas"], 1)
        self.assertEqual(resumen["contadores"]["faltantes"], 1)
        (no_cuenta,) = resumen["no_cuentan"]
        self.assertEqual(no_cuenta["motivo"], "contenedor_de_apartados")
        self.assertEqual(no_cuenta["unit_path"], [])

    def test_una_redaccion_historica_no_cuenta(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad(
                    "art-24", ["1"], eje="cita", cuenta=False, motivo_no_cuenta="redaccion_historica"
                ),
            ),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["contadores"]["unidades"], 0)
        self.assertEqual(resumen["no_cuentan"][0]["motivo"], "redaccion_historica")

    def test_un_vinculo_implementado_cubre(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
                evento_scopes_vinculo("art-24", ["1"]),
            ),
        )
        self.assertEqual(resumen["events"], [])
        self.assertEqual(resumen["contadores"]["cubiertas"], 1)
        self.assertEqual(resumen["promesas"], [])

    def test_un_vinculo_sin_cuerpo_es_una_promesa_y_no_cubre(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
                evento_scopes_vinculo("art-24", ["1"], cuerpo="declarado_sin_cuerpo"),
            ),
        )
        (evento_salida,) = resumen["events"]
        self.assertTrue(evento_salida["review_required"])
        self.assertIn("scope_sin_cuerpo", evento_salida["payload"]["motivos_revision"])
        self.assertEqual(evento_salida["payload"]["cobertura"]["scopes"], [])
        (promesa,) = resumen["promesas"]
        self.assertEqual(promesa["cuerpo"], "declarado_sin_cuerpo")
        self.assertEqual(promesa["scope"], "rendimiento_parentesco")

    def test_scopes_sin_scope_sube_la_prioridad(self) -> None:
        self.escribir_fuente()
        con = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
                evento_scopes_huerfano("art-24"),
            ),
        )
        sin = lg_inv_faltantes.summary(
            self.root,
            self.eventos(evento_inventario_unidad("art-24", ["1"], eje="cita")),
        )
        self.assertTrue(con["events"][0]["payload"]["cobertura"]["sin_scope"])
        self.assertEqual(con["sin_scope"], [f"{SOURCE}#art-24"])
        self.assertEqual(
            con["events"][0]["payload"]["priority_score"],
            sin["events"][0]["payload"]["priority_score"] + 10,
        )

    def test_etiquetas_de_clasifica_se_mapean_a_ejes(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
                evento_clasifica_etiquetas(
                    "art-24", ["1"], ["calculo", "excepcion", "remision", "revision"]
                ),
            ),
        )
        (evento_salida,) = resumen["events"]
        self.assertEqual(evento_salida["payload"]["gaps"], ["excepcion", "remision", "ambiguedad"])
        self.assertEqual(resumen["modulos"]["clasifica"], {"unidad": 1})

    def test_una_abstencion_de_clasifica_no_crea_ejes(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
                evento_clasifica_etiquetas("art-24", [], [], tipo="abstencion"),
            ),
        )
        (evento_salida,) = resumen["events"]
        self.assertEqual(evento_salida["payload"]["gaps"], [])
        self.assertEqual(resumen["abstenciones"], 1)
        self.assertEqual(resumen["modulos"]["clasifica"], {"abstencion": 1})

    def test_exclusion_del_inventario_con_su_evidencia(self) -> None:
        self.escribir_fuente()
        resumen = lg_inv_faltantes.summary(
            self.root,
            self.eventos(
                evento_inventario_unidad(
                    "art-24",
                    ["3"],
                    eje="exclusion",
                    estado_inventario="exclusion_justificada",
                    excluido_por=["docs/COVERAGE.md:120"],
                ),
                evento_inventario_unidad("art-24", ["1"], eje="cita"),
            ),
        )
        self.assertEqual(resumen["contadores"]["excluidas"], 1)
        self.assertEqual(resumen["contadores"]["faltantes"], 1)
        self.assertEqual(resumen["denominador"][0]["denominador"], 1)
        self.assertEqual(
            [evento_salida["payload"]["unit_path"] for evento_salida in resumen["events"]], [["1"]]
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
