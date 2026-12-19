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
