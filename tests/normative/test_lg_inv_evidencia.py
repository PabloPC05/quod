"""Evidencia y unidad de la muestra INV19: localizadores, clave de precepto y `unit_path`.

Estos tests fijan lo que se corrigió en `scripts/lg_inv_remisiones.py` y `scripts/lg_inv_xml.py`,
sin releer el BOE para decidir nada y sin sustituir la auditoría: la comprobación de fondo se hace
con `lg_inv_adversarial.audit`, que es el arnés de la línea, y no con una copia más laxa de sus
reglas.

Lo que se fija:

1. **El ordinal del precepto no abre unidad.** `art-7.º` es el artículo 7 (`unit_path` vacío), no el
   apartado `º`; `dt-13.ª` es la disposición transitoria 13. Un ordinal **con** número delante
   (`3.ª`) sí es la unidad, y se publica en un solo tramo y no partido en `["3", "ª"]`.
2. **La evidencia es un localizador**, no una miga legible: `fichero:línea` o ancla de precepto. La
   nota que acompañaba al localizador se conserva en el `payload`, no se tira.
3. **El XML no confunde la huella con la cita**: `sha256:`, `commit:` y `boe:` identifican la
   fuente pero no la línea, así que van en `payload.trazabilidad` y no en `evidence`.
4. **La unidad se afirma solo cuando una norma la sostiene.** Una cita escrita en un fichero que no
   es una fuente fijada (un módulo, un test, un ADR) no lleva `article` ni `payload.unit_path`, y su
   precepto se queda en `payload.clave`/`payload.apartado`; la que sí vive en una fuente fijada
   lleva la clave del registro en `article` y los tramos en `payload.unit_path`. Las dos mitades se
   fijan juntas en `ReconciliacionDelContratoTests`, porque por separado cada una deja pasar el
   defecto de la otra.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_inv_adversarial  # noqa: E402
import lg_inv_remisiones  # noqa: E402
import lg_inv_xml  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parents[2]
LIRPF = "BOE-A-2006-20764"

#: Las tres reglas del encargo: es lo que se mide antes y después.
REGLAS = ("evidencia_sin_procedencia", "articulo_no_interpretable", "unit_path_invalido")

#: Una ley con un precepto cuyo número lleva ordinal (`Artículo 7.º`) y otro con apartados y letras.
LEY = r"""---
title: "Ley 3/2020, de 1 de enero, de prueba"
identifier: "BOE-A-2020-0003"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
entry_into_force: "2020-01-11"
status: "in_force"
official_journal: "Boletín Oficial del Estado"
---

# Ley 3/2020, de 1 de enero, de prueba

###### Artículo 7.º Escala autonómica.

La escala del impuesto se aplica según el artículo 24 de esta Ley.

###### Artículo 24. Base liquidable.

1\. La base se obtiene aplicando la reducción del artículo 7.º de esta Ley.

a) La letra a) del apartado 1 se aplica según el artículo 7.º de esta Ley.

###### Disposición transitoria 13.ª Régimen transitorio.

El régimen se remite al artículo 24 de esta Ley.
"""


class RepoMinimo:
    """Repo mínimo con la forma de los ficheros reales: un `MANIFEST` y una ley transcrita."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "sources" / "ley.md").write_text(LEY, encoding="utf-8")
        (root / "sources" / "MANIFEST.json").write_text(
            '{\n  "source_repo": "https://example.invalid/legalize-es",\n'
            '  "pinned_commit": null,\n  "norms": [\n'
            '    {\n      "id": "LEY_PRUEBA",\n      "boe_id": "BOE-A-2020-0003",\n'
            '      "tax_year": 2026,\n      "local_path": "sources/ley.md"\n    }\n  ]\n}\n',
            encoding="utf-8",
        )


class LocalizadorTests(unittest.TestCase):
    """El localizador y su nota, que es la pieza que se normaliza."""

    def test_el_localizador_se_publica_sin_la_nota(self) -> None:
        locutor, nota = lg_inv_remisiones._procedencia(
            "sources/ley.md:44 cita «artículo 12» → NORMA#art-12"
        )
        self.assertEqual(locutor, "sources/ley.md:44")
        self.assertEqual(nota, "cita «artículo 12» → NORMA#art-12")

    def test_el_localizador_con_columna_se_conserva(self) -> None:
        locutor, nota = lg_inv_remisiones._procedencia("scripts/x.py:12:3 ejercita A.B")
        self.assertEqual(locutor, "scripts/x.py:12:3")
        self.assertEqual(nota, "ejercita A.B")

    def test_el_ancla_de_precepto_es_un_localizador(self) -> None:
        self.assertEqual(
            lg_inv_remisiones._procedencia("sources/ley.md#art-24"),
            ("sources/ley.md#art-24", ""),
        )

    def test_la_miga_legible_no_es_evidencia(self) -> None:
        """Un motivo, una lista de candidatas y un nodo no llevan a ninguna línea."""
        for miga in (
            "lg_grafo: motivo fuente_ambigua",
            "candidatas: CCAA_ANDALUCIA, CCAA_ARAGON",
            "remisión en RDL_13_2022_COTIZACION_AUTONOMOS#art-1",
            "ciclo de remisiones entre unidades: A#art-1 → B#art-2 → A#art-1",
            "",
        ):
            self.assertIsNone(lg_inv_remisiones._procedencia(miga), miga)

    def test_los_locutores_se_deduplican_y_la_nota_se_guarda(self) -> None:
        items = [
            "sources/ley.md:44 cita «artículo 12»",
            "sources/ley.md:44 cita «artículo 12»",
            "lg_grafo: motivo sin_fuente",
            "sources/ley.md:51 cita «artículo 13»",
        ]
        self.assertEqual(
            lg_inv_remisiones._locutores(items),
            ["sources/ley.md:44", "sources/ley.md:51"],
        )
        self.assertEqual(
            lg_inv_remisiones._notas(items),
            ["cita «artículo 12»", "cita «artículo 13»"],
        )


class UnidadTests(unittest.TestCase):
    """La descomposición de un nodo en clave y camino de unidad."""

    def test_el_ordinal_del_precepto_no_abre_unidad(self) -> None:
        """`art-7.º` es el artículo 7: el `º` es su ordinal, no un apartado."""
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#art-7.º"), [])
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#dt-13.ª"), [])
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#art-24"), [])

    def test_el_ordinal_del_apartado_es_un_solo_tramo(self) -> None:
        """`3.ª` no se parte en `["3", "ª"]`: la marca es del número que la precede."""
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#art-24.3.ª"), ["3.ª"])
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#art-24.1.a"), ["1", "a"])
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#art-24.2"), ["2"])

    def test_la_unidad_se_dice_una_sola_vez(self) -> None:
        """`article` es la clave y el camino va aparte, también cuando hay ordinal."""
        self.assertEqual(lg_inv_remisiones._unidad("art-7", "º"), ("art-7", []))
        self.assertEqual(lg_inv_remisiones._unidad("dt-13", "ª"), ("dt-13", []))
        self.assertEqual(lg_inv_remisiones._unidad("art-24", "3.ª"), ("art-24", ["3.ª"]))
        self.assertEqual(lg_inv_remisiones._unidad(None, "1"), (None, []))


class RemisionesContraLaAuditoriaTests(unittest.TestCase):
    """La salida real del módulo, juzgada por el arnés de la línea (sin relajarlo)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        RepoMinimo(self.root)
        self.eventos = lg_inv_remisiones.run(self.root, [], cache=False)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _hallazgos(self, reglas: tuple[str, ...]) -> list[dict]:
        return [
            hallazgo
            for hallazgo in lg_inv_adversarial.audit(self.root, self.eventos)
            if hallazgo["regla"] in reglas
        ]

    def test_el_modulo_produce_eventos(self) -> None:
        self.assertTrue(self.eventos, "sin eventos no se está midiendo nada")

    def test_sin_evidencia_sin_procedencia(self) -> None:
        self.assertEqual(
            [h["observado"] for h in self._hallazgos(("evidencia_sin_procedencia",))], []
        )

    def test_sin_unit_path_invalido(self) -> None:
        self.assertEqual([h["observado"] for h in self._hallazgos(("unit_path_invalido",))], [])

    def test_sin_articulo_no_interpretable(self) -> None:
        """En este corpus todos los preceptos tienen clave: ninguno debe quedar sin interpretar."""
        self.assertEqual(
            [h["observado"] for h in self._hallazgos(("articulo_no_interpretable",))], []
        )

    def test_el_article_publicado_es_una_clave_del_registro(self) -> None:
        for evento in self.eventos:
            article = evento["article"]
            if article is None:
                continue
            self.assertNotIn(".", article, f"la unidad no va dentro de la clave: {article!r}")
            self.assertNotEqual(lg_inv_adversarial.normalise_article(article), "", article)
            self.assertIn(article.split("-", 1)[0], {"art", "da", "dt", "dd", "df"})

    def test_la_evidencia_publicada_solo_lleva_localizadores(self) -> None:
        for evento in self.eventos:
            for item in evento["evidence"]:
                procedencia = lg_inv_remisiones._procedencia(item)
                self.assertIsNotNone(procedencia, f"evidencia no seguible: {item!r}")
                self.assertEqual(procedencia[1], "", f"localizador con nota pegada: {item!r}")

    def test_la_nota_literal_del_marcador_se_conserva_en_el_payload(self) -> None:
        """Quitar la nota del localizador no puede perder lo que la línea decía."""
        remisiones = [
            evento
            for evento in self.eventos
            if (evento["payload"] or {}).get("tipo") == "remision"
        ]
        self.assertTrue(remisiones)
        for evento in remisiones:
            self.assertTrue(
                evento["payload"]["marcadores"],
                f"el marcador literal se ha perdido en {evento['payload']['origen']}",
            )


#: La ley de arriba más una letra que cita un precepto que la norma no transcribe: la cita nace
#: **dentro** de una fuente fijada y no se resuelve, que es el caso que el contrato distingue.
LEY_CON_CITA_SIN_RESOLVER = LEY + "\nb) Esta letra se remite al artículo 99 de esta Ley.\n"

#: Cita con apartado escrita en un módulo: no hay norma que la sostenga.
MODULO_CITA = """> Module Cita

# El art. 98.2 no está transcrito en ninguna norma fijada.
"""

#: Cita escrita en un ADR: tampoco es una norma del `MANIFEST`.
ADR_CITA = """# ADR 002 — Cita suelta

Decisión sobre el art. 77 de la Ley 3/2020.
"""


class RepoReconciliado(RepoMinimo):
    """La ley de `RepoMinimo` más un módulo y un ADR que citan, que es donde diverge el contrato."""

    def __init__(self, root: Path) -> None:
        super().__init__(root)
        (root / "sources" / "ley.md").write_text(LEY_CON_CITA_SIN_RESOLVER, encoding="utf-8")
        (root / "src" / "lirpf" / "2026").mkdir(parents=True)
        (root / "src" / "lirpf" / "2026" / "cita.catala_en.md").write_text(
            MODULO_CITA, encoding="utf-8"
        )
        (root / "docs" / "ADR").mkdir(parents=True)
        (root / "docs" / "ADR" / "002-cita.md").write_text(ADR_CITA, encoding="utf-8")


class ReconciliacionDelContratoTests(unittest.TestCase):
    """Los dos contratos a la vez: la unidad se afirma solo cuando una norma la sostiene.

    `fix/qnext19-origen` trajo que la cita escrita en un fichero que no es una fuente fijada no
    afirma unidad, y `fix/qnext19-evidencia` trajo que la que sí la tiene se dice con la clave del
    registro en `article` y los tramos en `payload.unit_path`. Por separado cada mitad deja pasar el
    defecto de la otra: sin la primera quedan eventos con `article` y `payload.source_id: null`; sin
    la segunda la unidad se publica dentro de la clave (`art-24.1`) y se parte en tramos que no son
    apartados (`["3", "ª"]`). Estos tests fijan la conjunción sobre la misma pasada.
    """

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        RepoReconciliado(self.root)
        self.eventos = lg_inv_remisiones.run(self.root, [], cache=False)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def referencias(self) -> list[dict]:
        return [
            evento
            for evento in self.eventos
            if str(evento["payload"]["tipo"]).startswith("referencia_")
        ]

    def remisiones(self) -> list[dict]:
        return [evento for evento in self.eventos if evento["payload"]["tipo"] == "remision"]

    def test_cita_desde_un_fichero_que_no_es_norma_no_afirma_unidad(self) -> None:
        """Un módulo y un ADR citan: el evento dice dónde, no una unidad que nadie sostiene."""
        sin_norma = [item for item in self.referencias() if item["payload"]["ley_origen"] is None]
        self.assertEqual(
            {item["payload"]["origen"] for item in sin_norma},
            {"src/lirpf/2026/cita.catala_en.md", "docs/ADR/002-cita.md"},
        )
        for evento in sin_norma:
            payload = evento["payload"]
            self.assertIsNone(evento["article"])
            self.assertEqual(payload["unit_path"], [])
            self.assertIsNone(payload["source_id"])
            self.assertIsNone(evento["boe_id"])
            self.assertIsNone(evento["tax_year"])
            # Nada se borra: la cita sigue dicha donde el corpus la deja, con su miga.
            self.assertTrue(payload["clave"])
            self.assertIsInstance(payload["linea"], int)
            self.assertEqual(evento["evidence"].count(f"{payload['origen']}:{payload['linea']}"), 1)

    def test_el_apartado_de_una_cita_sin_norma_no_se_publica_como_unidad(self) -> None:
        """`art. 98.2` desde un módulo: el `2` se queda en `payload.apartado`, no en `unit_path`."""
        con_apartado = [
            item for item in self.referencias() if item["payload"]["apartado"] == "2"
        ]
        self.assertEqual(len(con_apartado), 1)
        evento = con_apartado[0]
        self.assertEqual(evento["payload"]["clave"], "art-98")
        self.assertIsNone(evento["article"])
        self.assertEqual(evento["payload"]["unit_path"], [])

    def test_cita_desde_una_norma_fijada_publica_su_clave_y_su_norma(self) -> None:
        """La cita que vive en una fuente fijada sí tiene norma, y la unidad va fuera de la clave."""
        con_norma = [
            item for item in self.referencias() if item["payload"]["ley_origen"] is not None
        ]
        self.assertEqual(len(con_norma), 1)
        evento = con_norma[0]
        payload = evento["payload"]
        self.assertEqual(payload["origen"], "sources/ley.md")
        self.assertEqual(payload["source_id"], "LEY_PRUEBA")
        self.assertEqual(evento["boe_id"], "BOE-A-2020-0003")
        # `article` es la clave del registro, no el identificador con la unidad dentro.
        self.assertEqual(evento["article"], payload["clave"])
        self.assertNotIn(".", evento["article"])
        self.assertEqual(
            payload["unit_path"],
            lg_inv_remisiones._tramos_de(payload["apartado"] or ""),
        )

    def test_la_norma_con_ordinal_no_parte_la_unidad(self) -> None:
        """`dt-13.ª` es la disposición transitoria 13: el `ª` no es un tramo de la unidad."""
        por_nodo = {item["payload"]["origen"]: item for item in self.remisiones()}
        transitoria = por_nodo["LEY_PRUEBA#dt-13"]
        self.assertEqual(transitoria["article"], "dt-13")
        self.assertEqual(transitoria["payload"]["unit_path"], [])
        # El ordinal que el BOE escribe pegado al número del precepto no abre tramo, y el que
        # lleva número delante sí es la unidad y no se parte.
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#dt-13.ª"), [])
        self.assertEqual(lg_inv_remisiones.unit_path_de("LEY#art-24.3.ª"), ["3.ª"])

    def test_la_evidencia_publicada_no_lleva_prosa_en_ningun_caso(self) -> None:
        """Las dos mitades publican localizadores: `fichero:línea` o ancla, nunca una miga."""
        for evento in self.eventos:
            for item in evento["evidence"]:
                procedencia = lg_inv_remisiones._procedencia(item)
                self.assertIsNotNone(procedencia, f"evidencia no seguible: {item!r}")
                self.assertEqual(procedencia[1], "", f"localizador con prosa pegada: {item!r}")

    def test_la_auditoria_no_ve_unidad_sin_norma_ni_evidencia_en_prosa(self) -> None:
        """La invariante que sostiene el contrato, medida con el arnés de la línea."""
        reglas = (
            "payload_sin_source_id",
            "evidencia_sin_procedencia",
            "unit_path_invalido",
            "articulo_no_interpretable",
        )
        hallazgos = [
            (h["regla"], h["observado"])
            for h in lg_inv_adversarial.audit(self.root, self.eventos)
            if h["regla"] in reglas
        ]
        self.assertEqual(hallazgos, [])


class XmlContraLaAuditoriaTests(unittest.TestCase):
    """La evidencia del adaptador XML: ancla del precepto, no huella ni commit."""

    def _evento(self, article: str = "art-24") -> dict:
        return {
            "kind": "consulta",
            "boe_id": LIRPF,
            "article": article,
            "tax_year": 2026,
            "source_commit": None,
            "evidence": [],
            "review_required": False,
            "payload": {},
        }

    def test_la_evidencia_es_el_ancla_del_precepto(self) -> None:
        self.assertEqual(
            lg_inv_xml._evidencia({"local_path": "sources/ley.md"}, "art-24"),
            ["sources/ley.md#art-24"],
        )

    def test_sin_precepto_no_hay_ancla_ni_miga(self) -> None:
        self.assertEqual(lg_inv_xml._evidencia({"local_path": "sources/ley.md"}, None), [])

    def test_la_huella_y_el_commit_no_son_evidencia(self) -> None:
        entrada = {
            "local_path": "sources/ley.md",
            "commit": "a" * 40,
            "boe_id": "BOE-A-2020-0003",
        }
        evidencia = lg_inv_xml._evidencia(entrada, "art-24")
        self.assertEqual(evidencia, ["sources/ley.md#art-24"])
        for prefijo in ("sha256:", "commit:", "boe:"):
            self.assertFalse(
                [item for item in evidencia if item.startswith(prefijo)],
                f"{prefijo} no es un localizador",
            )

    def test_el_corpus_real_no_produce_evidencia_sin_procedencia(self) -> None:
        eventos = lg_inv_xml.run(REAL_ROOT, [self._evento()])
        self.assertTrue(eventos)
        hallazgos = [
            hallazgo
            for hallazgo in lg_inv_adversarial.audit(REAL_ROOT, eventos)
            if hallazgo["regla"] in REGLAS
        ]
        self.assertEqual([h["observado"] for h in hallazgos], [])
        for evento in eventos:
            self.assertTrue(evento["evidence"], "un precepto resuelto tiene que traer su ancla")
            self.assertIn(
                "#art-24", evento["evidence"][0], "la evidencia es el ancla del precepto"
            )
            # La trazabilidad no se pierde: solo cambia de sitio.
            self.assertIn("trazabilidad", evento["payload"])


if __name__ == "__main__":
    unittest.main()
