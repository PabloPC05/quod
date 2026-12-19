"""Tests de `scripts/lg_inv_extrae.py` (jerarquía Markdown y apartados/letras de la línea INV19).

Sin red y sin Catala. Dos clases de fixture, y las dos son necesarias:

- un **repo mínimo de mentira** (`sources/`, `MANIFEST.json`) con la forma de los ficheros reales
  —frontmatter de legalize-es, encabezados `###### Artículo 684-2.`, marcadores `1\\.`, `a)`, `1.º`,
  notas `> <small>`— para mover el corpus sin tocar `sources/` ni `src/` del repo, y
- las **fuentes fijadas** del repo (`sources/ccaa/2026/cataluna/…` y `sources/lgt_58_2003/…`), que
  son el caso que el ticket nombra: `684-1` frente a `684-2`, los artículos 54 a 57 con `bis` y
  `ter`, y las disposiciones. Si esas fuentes no están, esos tests se saltan y se dice.

Lo que estos tests fijan:

1. **El identificador compuesto no se trunca**: `Artículo 684-1` y `Artículo 684-2` son dos
   preceptos (`art-684-1`, `art-684-2`), no el mismo `art-684`, y lo mismo con el cualificativo
   (`177 sexies`, `54 bis`) y con los artículos de cuatro cifras.
2. **La compatibilidad no se rompe**: `art-24`, `da-61`, `df-unico`, los rangos con `a` (`arts. 24
   a 26`) y los rangos con guion (`arts. 41-42` → `art-41`) siguen dando lo mismo que antes.
3. **La jerarquía Markdown viaja con el precepto** y cada encabezado sale con su nivel y su cadena.
4. **Cada apartado, letra y ordinal tiene ancla exacta** (línea, columna y offsets) y **texto
   intacto**: el corte coincide carácter a carácter con la fuente y la huella del cuerpo coincide
   con la que guarda `normative_impact`.
5. **Lo que no cuadra se informa, no se esconde**: hueco de numeración, marcador repetido,
   identidad repetida en el propio texto, clave duplicada, fuente sin índice y precepto pedido que
   no existe.
6. **El contrato de eventos se respeta**: `kind`, `boe_id`, `article`, `tax_year`, `source_commit`,
   `evidence`, `review_required` y `payload`, con `null` donde falta el dato.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))

import lg_inv_extrae  # noqa: E402
import normative_impact as ni  # noqa: E402

COMMIT_CAT = "c" * 40
COMMIT_LARGA = "d" * 40
COMMIT_FORAL = "e" * 40
COMMIT_DUP = "f" * 40

#: La ley con artículo compuesto: `684-1` y `684-2` comparten base y no son el mismo precepto.
CATALUNA = """---
title: "Decreto Legislativo 1/2024, de prueba"
identifier: "BOE-A-2024-6951"
publication_date: "2024-04-09"
last_updated: "2026-07-14"
status: "in_force"
---

# LIBRO SEXTO. Relativo a los tributos cedidos

## TÍTULO VIII. Obligaciones formales

### CAPÍTULO IV. Obligaciones formales en los tributos sobre el juego

###### Artículo 684-1. Obligaciones formales de los notarios.

1\\. El notario debe enviar una declaración informativa notarial.

2\\. La Agencia Tributaria puede fijar el procedimiento.

###### Artículo 684-2. Obligación de suministro de datos por Loteries de Catalunya.

**(Derogado)**

> <small>Se deroga, con efectos de 1 de febrero de 2027, por la disposición derogatoria.2.t) de la Ley 11/2026, de 9 de julio.</small>

###### Disposición adicional primera. Deducción por nacimiento.

Texto de la disposición adicional, sin apartados.
"""

#: Artículos 54 a 57 con `bis` y `ter`, apartados, letras, ordinales, un hueco y una nota.
LARGA = r"""---
title: "Ley 9/2020, de prueba, de artículos largos"
identifier: "BOE-A-2007-15984"
publication_date: "2020-01-10"
last_updated: "2026-11-26"
status: "in_force"
---

# Ley 9/2020, de prueba

## TÍTULO I. Preceptos

###### Artículo 54. Operaciones no calificadas como de transformación.

1\. Apartado uno del artículo cincuenta y cuatro.

2\. Apartado dos, que trae letras:

a) Letra a del apartado dos.

b) Letra b del apartado dos, con ordinales:

1.º Ordinal uno de la letra b.

2.º Ordinal dos de la letra b.

3\. Apartado tres del artículo.

###### Artículo 54 bis. Obligación de informar sobre bienes inmuebles.

1\. Apartado uno del artículo cincuenta y cuatro bis.

2\. Apartado dos del artículo cincuenta y cuatro bis:

a) Primera letra del apartado dos.

b) Segunda letra del apartado dos.

###### Artículo 54 ter. Obligación de información de actividades.

1\. Apartado uno del artículo cincuenta y cuatro ter.

###### Artículo 55. Obligaciones formales.

Texto sin apartados, en un solo párrafo.

###### Artículo 56. Exclusiones del régimen.

1\. Único apartado del artículo cincuenta y seis.

> <small>Se modifica por el art. 2.1 del Real Decreto 2004/2009, de 23 de diciembre.</small>

###### Artículo 57. Contenido del régimen.

1\. Apartado uno del artículo cincuenta y siete.

4\. Apartado cuatro: el texto se salta el dos y el tres.

###### Disposición adicional decimoctava. Obligación de informar.

1\. Apartado de la disposición adicional.

###### Disposición final única. Entrada en vigor.

La presente ley entrará en vigor el día siguiente al de su publicación.
"""

#: Fuente sin encabezados, como la norma foral extraída de PDF.
FORAL = "Texto consolidado de la Diputación Foral, extraído de un PDF y sin encabezados.\n"

#: Dos encabezados con la misma clave y un encabezado de nivel 6 que no es precepto.
DUPLICADA = r"""---
title: "Ley 5/2005, de prueba, con un precepto repetido"
identifier: "BOE-A-2005-00005"
publication_date: "2005-01-10"
last_updated: "2026-01-10"
status: "in_force"
---

# Ley 5/2005, de prueba

###### Artículo 7. Primer encabezado del artículo siete.

1\. Apartado del primer encabezado.

###### Artículo 7. Segundo encabezado del artículo siete.

1\. Apartado del segundo encabezado.

###### ANEXO. Tabla de coeficientes.

| Año | Coeficiente |
| --- | --- |
| 1 | 0,5 |
"""


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Fixture:
    """Repo mínimo: una ley con artículo compuesto, una larga, una sin índice y una duplicada."""

    def __init__(self, root: Path) -> None:
        self.root = root
        (root / "sources").mkdir(parents=True)
        (root / "sources" / "catalana.md").write_text(CATALUNA, encoding="utf-8")
        (root / "sources" / "larga.md").write_text(LARGA, encoding="utf-8")
        (root / "sources" / "foral.md").write_text(FORAL, encoding="utf-8")
        (root / "sources" / "duplicada.md").write_text(DUPLICADA, encoding="utf-8")
        self.write_manifest()

    def entrada(self, identificador: str, local: str, boe: str | None, anio: int, commit: str) -> dict:
        path = self.root / local
        return {
            "id": identificador,
            "boe_id": boe,
            "title": f"Norma de prueba {identificador}",
            "tax_year": anio,
            "local_path": local,
            "commit": commit,
            "sha256": _digest(path),
            "bytes": path.stat().st_size,
        }

    def manifest(self) -> dict:
        return {
            "source_repo": "https://example.invalid/legalize-es",
            "pinned_commit": None,
            "norms": [
                self.entrada("CCAA_CATALUNA", "sources/catalana.md", "BOE-A-2024-6951", 2026, COMMIT_CAT),
                self.entrada("LEY_LARGA", "sources/larga.md", "BOE-A-2007-15984", 2026, COMMIT_LARGA),
                self.entrada("LEY_FORAL", "sources/foral.md", None, 2026, COMMIT_FORAL),
                self.entrada("LEY_DUPLICADA", "sources/duplicada.md", "BOE-A-2005-00005", 2026, COMMIT_DUP),
            ],
        }

    def write_manifest(self) -> None:
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(self.manifest(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    def texto(self, relativo: str) -> str:
        return (self.root / relativo).read_bytes().decode("utf-8")


class FixtureTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.fixture = Fixture(self.root)
        self.eventos = lg_inv_extrae.run(self.root, [])

    # -- utilidades de lectura de eventos ---------------------------------

    def por_tipo(self, tipo: str) -> list[dict]:
        return [evento for evento in self.eventos if (evento["payload"] or {}).get("tipo") == tipo]

    def precepto(self, article: str) -> dict:
        for evento in self.por_tipo("precepto"):
            if evento["article"] == article:
                return evento
        raise AssertionError(f"no hay evento de precepto para {article}")

    def unidades(self, article: str) -> list[dict]:
        return [
            evento
            for evento in self.por_tipo("unidad")
            if (evento["payload"]["source_id"], evento["payload"]["key"]) == tuple(article.split("#"))
        ]

    def unit_paths(self, article: str) -> list[list[str]]:
        return [evento["payload"]["unit_path"] for evento in self.unidades(article)]


# ------------------------------------------------------------------ utilidades


class UtilidadTests(unittest.TestCase):
    def test_componente_de_un_marcador(self) -> None:
        ancla = lg_inv_extrae.Ancla(linea=1, columna=1, offset=0)
        self.assertEqual(
            lg_inv_extrae.componente(lg_inv_extrae.Marca("apartado", "5", "5\\.", ancla)), "5"
        )
        self.assertEqual(lg_inv_extrae.componente(lg_inv_extrae.Marca("letra", "a", "a)", ancla)), "a")
        self.assertEqual(
            lg_inv_extrae.componente(lg_inv_extrae.Marca("ordinal", "3", "3.º", ancla)), "3º"
        )

    def test_identificador_de_articulo_lleva_el_apartado(self) -> None:
        self.assertEqual(lg_inv_extrae.id_de_articulo("LEY", "art-684-2"), "LEY#art-684-2")
        self.assertEqual(
            lg_inv_extrae.id_de_articulo("LEY", "art-24", ["1", "a"]), "LEY#art-24.1.a"
        )
        self.assertEqual(
            lg_inv_extrae.id_de_articulo("LEY", "art-52", ["2", "a", "3º"]), "LEY#art-52.2.a.3º"
        )

    def test_corte_y_ancla_apuntan_al_texto_del_fichero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.md"
            path.write_text("# Uno\n\ntexto\n\nsin salto final", encoding="utf-8")
            fuente = lg_inv_extrae.leer_fuente(path, {"id": "X"}, "x.md")
            offset, offset_fin, ultima = lg_inv_extrae.corte(fuente, 1, len(fuente.lineas))
            self.assertEqual(ultima, 5)
            self.assertEqual(fuente.texto[offset:offset_fin], "# Uno\n\ntexto\n\nsin salto final")
            self.assertEqual(lg_inv_extrae.ancla_de(fuente, 3, 1).offset, offset + len("# Uno\n\n"))
            self.assertEqual(lg_inv_extrae.linea_de_offset(fuente, offset_fin), 5)

    def test_parte_de_articulo_descarta_el_apartado(self) -> None:
        self.assertEqual(
            lg_inv_extrae._parte_de_articulo("CCAA_CATALUNA#art-684-2.5.a"),
            ("CCAA_CATALUNA", "art-684-2"),
        )
        self.assertEqual(lg_inv_extrae._parte_de_articulo("art-24"), ("", "art-24"))

    def test_resumen_cuenta_tipos_y_motivos(self) -> None:
        eventos = [
            {"review_required": True, "payload": {"tipo": "precepto", "source_id": "A", "motivos": []}},
            {"review_required": False, "payload": {"tipo": "unidad", "motivos": ["unidad_sin_texto"]}},
            {"review_required": True, "payload": {"tipo": "sin_indice", "motivo": "sin_encabezados"}},
        ]
        datos = lg_inv_extrae.resumen(eventos)
        self.assertEqual(datos["por_tipo"], {"precepto": 1, "sin_indice": 1, "unidad": 1})
        self.assertEqual(datos["por_motivo"], {"sin_encabezados": 1, "unidad_sin_texto": 1})
        self.assertEqual(datos["preceptos_por_fuente"], {"A": 1})
        self.assertEqual(datos["revision"], 2)
        self.assertIn("por tipo", lg_inv_extrae.render_resumen(datos))


# -------------------------------------------------- jerarquía Markdown


class JerarquiaTests(FixtureTestCase):
    def test_el_precepto_viaja_con_su_jerarquia(self) -> None:
        evento = self.precepto("CCAA_CATALUNA#art-684-1")
        self.assertEqual(
            evento["payload"]["jerarquia"],
            [
                "LIBRO SEXTO. Relativo a los tributos cedidos",
                "TÍTULO VIII. Obligaciones formales",
                "CAPÍTULO IV. Obligaciones formales en los tributos sobre el juego",
            ],
        )
        self.assertTrue(any("jerarquía:" in evidencia for evidencia in evento["evidence"]))

    def test_cada_encabezado_sale_con_su_nivel_y_su_ancestro(self) -> None:
        estructura = [
            evento
            for evento in self.por_tipo("estructura")
            if evento["payload"]["source_id"] == "CCAA_CATALUNA"
        ]
        self.assertEqual([evento["payload"]["nivel"] for evento in estructura], [1, 2, 3])
        self.assertEqual(estructura[0]["payload"]["ancestro"], [])
        self.assertEqual(
            estructura[2]["payload"]["ancestro"],
            [
                "LIBRO SEXTO. Relativo a los tributos cedidos",
                "TÍTULO VIII. Obligaciones formales",
            ],
        )
        self.assertEqual(
            estructura[2]["evidence"],
            [
                "sources/catalana.md:13 encabezado «### CAPÍTULO IV. Obligaciones formales "
                "en los tributos sobre el juego»"
            ],
        )

    def test_el_frontmatter_no_es_un_encabezado(self) -> None:
        titulos = [evento["payload"]["titulo"] for evento in self.por_tipo("estructura")]
        self.assertFalse(any(titulo.startswith("title:") for titulo in titulos))
        self.assertNotIn("---", titulos)

    def test_encabezado_de_nivel_seis_que_no_es_precepto_se_marca(self) -> None:
        anexo = [
            evento
            for evento in self.por_tipo("estructura")
            if evento["payload"]["source_id"] == "LEY_DUPLICADA"
            and evento["payload"]["titulo"].startswith("ANEXO")
        ]
        self.assertEqual(len(anexo), 1)
        self.assertEqual(anexo[0]["payload"]["nivel"], 6)
        self.assertFalse(anexo[0]["payload"]["es_precepto"])
        self.assertTrue(anexo[0]["review_required"])


# ------------------------------------------- artículo compuesto y cualificativos


class CompuestoTests(FixtureTestCase):
    def test_684_1_y_684_2_son_dos_preceptos(self) -> None:
        extraccion = ni.extract_source(self.root / "sources" / "catalana.md")
        claves = [precepto["key"] for precepto in extraccion.precepts]
        self.assertEqual(claves, ["art-684-1", "art-684-2", "da-1"])

    def test_la_etiqueta_conserva_el_compuesto(self) -> None:
        extraccion = ni.extract_source(self.root / "sources" / "catalana.md")
        primero, segundo = extraccion.precepts[0], extraccion.precepts[1]
        self.assertEqual(ni.precept_citation_label(primero), "art. 684-1")
        self.assertEqual(ni.precept_citation_label(segundo), "art. 684-2")
        self.assertEqual(primero["suffix"], "1")
        self.assertEqual(segundo["suffix"], "2")

    def test_los_dos_articulos_salen_con_ancla_y_texto_distintos(self) -> None:
        primero = self.precepto("CCAA_CATALUNA#art-684-1")
        segundo = self.precepto("CCAA_CATALUNA#art-684-2")
        self.assertNotEqual(primero["payload"]["ancla"], segundo["payload"]["ancla"])
        self.assertNotEqual(primero["payload"]["texto_sha256"], segundo["payload"]["texto_sha256"])
        self.assertIn("declaración informativa notarial", primero["payload"]["texto"])
        self.assertIn("Derogado", segundo["payload"]["texto"])
        self.assertNotIn("Derogado", primero["payload"]["texto"])

    def test_el_texto_es_el_corte_literal_de_la_fuente(self) -> None:
        contenidos = {
            "CCAA_CATALUNA": self.fixture.texto("sources/catalana.md"),
            "LEY_LARGA": self.fixture.texto("sources/larga.md"),
            "LEY_DUPLICADA": self.fixture.texto("sources/duplicada.md"),
        }
        for evento in self.por_tipo("precepto") + self.por_tipo("unidad"):
            payload = evento["payload"]
            contenido = contenidos[payload["source_id"]]
            self.assertEqual(
                payload["texto"],
                contenido[payload["offset"]: payload["offset_fin"]],
                msg=f"el corte de {evento['article']} no coincide con la fuente",
            )
            self.assertEqual(payload["texto_sha256"], ni.sha256_text(payload["texto"]))
            self.assertEqual(payload["caracteres"], len(payload["texto"]))

    def test_la_huella_del_cuerpo_coincide_con_el_registro(self) -> None:
        extraccion = ni.extract_source(self.root / "sources" / "catalana.md")
        del_registro = {precepto["key"]: precepto["sha256"] for precepto in extraccion.precepts}
        for evento in self.por_tipo("precepto"):
            if evento["payload"]["source_id"] != "CCAA_CATALUNA":
                continue
            self.assertEqual(
                evento["payload"]["cuerpo_sha256"], del_registro[evento["payload"]["key"]]
            )

    def test_una_cita_compuesta_resuelve_al_precepto_compuesto(self) -> None:
        citas = ni.parse_citations("según el art. 684-2 y el art. 684-1", 1)
        self.assertEqual([cita.key for cita in citas], ["art-684-2", "art-684-1"])
        self.assertEqual(ni.parse_citations("art. 684-2.1", 1)[0].pin, ".1")

    def test_los_rangos_con_guion_siguen_siendo_rangos(self) -> None:
        self.assertEqual([cita.key for cita in ni.parse_citations("arts. 41-42", 1)], ["art-41"])
        self.assertEqual(
            [cita.key for cita in ni.parse_citations("arts. 24 a 26", 1)],
            ["art-24", "art-25", "art-26"],
        )

    def test_un_rango_en_el_encabezado_no_se_trunca(self) -> None:
        match = ni.PRECEPT_HEADING_RE.match("###### Artículo 301 a 324.")
        self.assertIsNotNone(match)
        parsed = ni.parse_precept_heading(match.group("label"), match.group("rest"))
        self.assertEqual(parsed["key"], "art-301")
        self.assertEqual(parsed["title"], "")

    def test_articulo_de_cuatro_cifras_conserva_su_numero(self) -> None:
        match = ni.PRECEPT_HEADING_RE.match("###### Artículo 1976. Derogado.")
        parsed = ni.parse_precept_heading(match.group("label"), match.group("rest"))
        self.assertEqual(parsed["key"], "art-1976")
        self.assertEqual([cita.key for cita in ni.parse_citations("el art. 1976", 1)], ["art-1976"])


class CualificativoTests(unittest.TestCase):
    def test_todos_los_cualificativos_del_boe_dan_clave_propia(self) -> None:
        for palabra in ni.QUALIFIER_WORDS:
            with self.subTest(palabra=palabra):
                match = ni.PRECEPT_HEADING_RE.match(f"###### Artículo 24 {palabra}. Título.")
                self.assertIsNotNone(match)
                parsed = ni.parse_precept_heading(match.group("label"), match.group("rest"))
                self.assertEqual(parsed["key"], f"art-24-{palabra}")
                self.assertEqual(parsed["qualifier"], palabra)
                citas = ni.parse_citations(f"el art. 24 {palabra}", 1)
                self.assertEqual([cita.key for cita in citas], [f"art-24-{palabra}"])

    def test_un_cualificativo_acentuado_da_la_misma_clave(self) -> None:
        match = ni.PRECEPT_HEADING_RE.match("###### Artículo 5 quáter. Algo.")
        parsed = ni.parse_precept_heading(match.group("label"), match.group("rest"))
        self.assertEqual(parsed["key"], "art-5-quater")
        self.assertEqual([cita.key for cita in ni.parse_citations("art. 5 quáter", 1)], ["art-5-quater"])

    def test_una_palabra_cualquiera_detras_del_numero_no_es_cualificativo(self) -> None:
        self.assertEqual([cita.key for cita in ni.parse_citations("el art. 24 exige 3 años", 1)], ["art-24"])
        self.assertEqual([cita.key for cita in ni.parse_citations("el art. 110 suma y sigue", 1)], ["art-110"])
        self.assertEqual(
            [cita.key for cita in ni.parse_citations("arts. 24 y 25", 1)], ["art-24", "art-25"]
        )

    def test_la_compatibilidad_de_las_claves_de_siempre(self) -> None:
        casos = {
            "###### Artículo 24. Rendimiento en caso de parentesco.": "art-24",
            "###### Artículo 54 bis. Obligación de informar.": "art-54-bis",
            "###### Artículo 117 bis. Solicitudes de devolución.": "art-117-bis",
            "###### Artículo único.": "art-unico",
            "###### Disposición adicional sexagésima primera. Deducción.": "da-61",
            "###### Disposición final única. Entrada en vigor.": "df-unico",
            "###### Disposición transitoria primera. Tarifa.": "dt-1",
            "###### Disposición derogatoria segunda. Derogación.": "dd-2",
        }
        for encabezado, esperada in casos.items():
            with self.subTest(encabezado=encabezado):
                match = ni.PRECEPT_HEADING_RE.match(encabezado)
                parsed = ni.parse_precept_heading(match.group("label"), match.group("rest"))
                self.assertEqual(parsed["key"], esperada)


class UseForTests(FixtureTestCase):
    def test_la_entrada_cdcat_del_manifest_queda_interpretada(self) -> None:
        manifest = self.fixture.manifest()
        manifest["norms"].append(
            {
                "id": "CCAA_CATALUNA_PRE2027_A",
                "snapshot_of": "CCAA_CATALUNA",
                "boe_id": "BOE-A-2024-6951",
                "tax_year": 2026,
                "local_path": "sources/cataluna_pre2027.md",
                "commit": COMMIT_CAT,
                "use_for": ["Libro sexto CDCAT art. 684-2"],
            }
        )
        (self.root / "sources" / "cataluna_pre2027.md").write_text(CATALUNA, encoding="utf-8")
        sources: dict[str, dict] = {}
        for entrada in manifest["norms"]:
            path = self.root / entrada["local_path"]
            extraccion = ni.extract_source(path)
            ficha = ni.describe_source(entrada, extraccion, entrada["local_path"], _digest(path))
            sources[ficha["id"]] = ficha
        indice = ni.build_use_for_index(manifest, ni.build_alias_index(sources))
        self.assertEqual(indice["no_interpretados"], [])
        self.assertEqual(
            indice["preceptos"]["CCAA_CATALUNA#art-684-2"], {"instantanea": "CCAA_CATALUNA_PRE2027_A", "spec": "Libro sexto CDCAT art. 684-2"}
        )
        self.assertNotIn("CCAA_CATALUNA#art-684", indice["preceptos"])


# ------------------------------------------------- apartados, letras y ordinales


class UnidadTests(FixtureTestCase):
    def test_apartados_letras_y_ordinales_de_un_articulo(self) -> None:
        self.assertEqual(
            self.unit_paths("LEY_LARGA#art-54"),
            [
                ["1"],
                ["2"],
                ["2", "a"],
                ["2", "b"],
                ["2", "b", "1º"],
                ["2", "b", "2º"],
                ["3"],
            ],
        )

    def test_el_apartado_viaja_en_el_identificador(self) -> None:
        self.assertIn("LEY_LARGA#art-54.2.b.1º", [evento["article"] for evento in self.por_tipo("unidad")])

    def test_el_ancla_apunta_al_marcador_en_la_fuente(self) -> None:
        contenido = self.fixture.texto("sources/larga.md").splitlines()
        unidades = [e for e in self.por_tipo("unidad") if e["payload"]["source_id"] == "LEY_LARGA"]
        self.assertTrue(unidades)
        for evento in unidades:
            payload = evento["payload"]
            linea = contenido[payload["linea"] - 1]
            desde = payload["columna"] - 1
            self.assertEqual(
                linea[desde: desde + len(payload["marcador"])],
                payload["marcador"],
                msg=f"el ancla de {evento['article']} no apunta a su marcador",
            )
            self.assertTrue(payload["texto"].startswith(payload["marcador"]))

    def test_el_ancla_usa_linea_y_columna_uno_based(self) -> None:
        unidad = self.unidades("LEY_LARGA#art-54")[0]
        self.assertEqual(unidad["payload"]["ancla"], "sources/larga.md:15:1")
        self.assertEqual(unidad["payload"]["linea"], 15)
        self.assertEqual(unidad["payload"]["columna"], 1)

    def test_una_unidad_incluye_sus_anidadas(self) -> None:
        texto = self.unidades("LEY_LARGA#art-54")[1]["payload"]["texto"]
        self.assertIn("Apartado dos", texto)
        self.assertIn("a) Letra a del apartado dos.", texto)
        self.assertIn("1.º Ordinal uno de la letra b.", texto)

    def test_una_unidad_termina_antes_de_la_siguiente(self) -> None:
        texto = self.unidades("LEY_LARGA#art-54")[0]["payload"]["texto"]
        self.assertTrue(texto.startswith("1\\."))
        self.assertNotIn("2\\. Apartado dos", texto)

    def test_la_nota_no_se_come_la_ultima_unidad(self) -> None:
        unidad = self.unidades("LEY_LARGA#art-56")[0]
        self.assertNotIn("Se modifica por", unidad["payload"]["texto"])
        precepto = self.precepto("LEY_LARGA#art-56")
        self.assertIn("Se modifica por", precepto["payload"]["texto"])
        lineas = self.fixture.texto("sources/larga.md").splitlines()
        nota = next(numero for numero, linea in enumerate(lineas, 1) if linea.startswith("> <small>Se modifica"))
        self.assertEqual(precepto["payload"]["notas"], [nota])

    def test_un_hueco_de_numeracion_se_marca(self) -> None:
        unidades = self.unidades("LEY_LARGA#art-57")
        self.assertEqual([unidad["payload"]["unit_path"] for unidad in unidades], [["1"], ["1", "4"]])
        cuarta = unidades[1]
        self.assertIn("numeracion_no_continua", cuarta["payload"]["motivos"])
        self.assertTrue(cuarta["review_required"])
        self.assertTrue(any("serie de marcadores" in evidencia for evidencia in cuarta["evidence"]))

    def test_las_letras_vuelven_a_empezar_en_cada_apartado(self) -> None:
        for unidad in self.unidades("LEY_LARGA#art-54-bis"):
            self.assertEqual(unidad["payload"]["motivos"], [])
            self.assertFalse(unidad["review_required"])

    def test_un_marcador_repetido_se_marca(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir()
            (root / "sources" / "repe.md").write_text(
                "# Ley\n\n###### Artículo 3. Repetido.\n\n1\\. Uno.\n\n1\\. Otra vez uno.\n",
                encoding="utf-8",
            )
            path = root / "sources" / "repe.md"
            (root / "sources" / "MANIFEST.json").write_text(
                json.dumps(
                    {
                        "norms": [
                            {
                                "id": "LEY_REPE",
                                "boe_id": "BOE-A-1-1",
                                "tax_year": 2026,
                                "local_path": "sources/repe.md",
                                "commit": COMMIT_DUP,
                                "sha256": _digest(path),
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            eventos = lg_inv_extrae.run(root, [])
        unidades = [evento for evento in eventos if evento["payload"]["tipo"] == "unidad"]
        self.assertEqual(len(unidades), 2)
        # El segundo `1\.` no continúa la serie: se lee como enumeración dentro del primero y se
        # marca. La identidad no se repite porque el anidamiento ya los distingue.
        self.assertEqual(unidades[1]["payload"]["unit_path"], ["1", "1"])
        self.assertIn("marcador_repetido", unidades[1]["payload"]["motivos"])
        self.assertIn("numeracion_no_continua", unidades[1]["payload"]["motivos"])
        self.assertNotIn("identidad_repetida", unidades[1]["payload"]["motivos"])
        self.assertIsNone(unidades[1]["payload"]["repite_identificador_de"])
        self.assertTrue(unidades[1]["review_required"])

    def test_un_articulo_sin_marcadores_no_emite_unidades(self) -> None:
        self.assertEqual(self.unidades("LEY_LARGA#art-55"), [])
        self.assertEqual(self.precepto("LEY_LARGA#art-55")["payload"]["unidades"], 0)

    def test_una_disposicion_no_lleva_unit_path_en_su_precepto(self) -> None:
        evento = self.precepto("LEY_LARGA#da-18")
        self.assertEqual(evento["payload"]["unit_path"], [])
        self.assertEqual(evento["payload"]["kind"], "da")
        self.assertIn("LEY_LARGA#da-18.1", [u["article"] for u in self.por_tipo("unidad")])


# --------------------------------------------------- selección y contrato


class ContratoTests(FixtureTestCase):
    CLAVES = {"kind", "boe_id", "article", "tax_year", "source_commit", "evidence", "review_required", "payload"}

    def test_los_ocho_campos_del_contrato_siempre_estan(self) -> None:
        for evento in self.eventos:
            self.assertEqual(set(evento), self.CLAVES, msg=f"evento {evento['payload']}")
            self.assertEqual(evento["kind"], "inv_extrae")
            self.assertTrue(evento["evidence"])

    def test_los_datos_de_la_fuente_salen_del_manifest(self) -> None:
        evento = self.precepto("CCAA_CATALUNA#art-684-1")
        self.assertEqual(evento["boe_id"], "BOE-A-2024-6951")
        self.assertEqual(evento["tax_year"], 2026)
        self.assertEqual(evento["source_commit"], COMMIT_CAT)

    def test_una_fuente_sin_indice_sale_como_tal_y_sin_datos(self) -> None:
        sin_indice = self.por_tipo("sin_indice")
        self.assertEqual(len(sin_indice), 1)
        self.assertEqual(sin_indice[0]["payload"]["source_id"], "LEY_FORAL")
        self.assertIsNone(sin_indice[0]["boe_id"])
        self.assertEqual(sin_indice[0]["source_commit"], COMMIT_FORAL)
        self.assertTrue(sin_indice[0]["review_required"])

    def test_una_clave_repetida_se_informa(self) -> None:
        duplicados = self.por_tipo("duplicado")
        self.assertEqual(len(duplicados), 1)
        evento = duplicados[0]
        self.assertEqual(evento["payload"]["lineas"], [11, 15])
        self.assertTrue(evento["review_required"])
        self.assertEqual(evento["article"], "LEY_DUPLICADA#art-7")

    def test_el_evento_de_fuente_cuenta_preceptos_y_unidades(self) -> None:
        fuentes = {evento["payload"]["source_id"]: evento for evento in self.por_tipo("fuente")}
        self.assertEqual(fuentes["CCAA_CATALUNA"]["payload"]["preceptos"], 3)
        self.assertEqual(fuentes["CCAA_CATALUNA"]["payload"]["unidades"], 2)
        self.assertEqual(fuentes["LEY_FORAL"]["payload"]["estructura"], "sin_encabezados")
        self.assertTrue(fuentes["LEY_FORAL"]["review_required"])

    def test_sin_texto_se_conserva_la_huella(self) -> None:
        eventos = lg_inv_extrae.run(self.root, [], texto=False)
        for evento in eventos:
            payload = evento["payload"]
            if payload["tipo"] in ("precepto", "unidad"):
                self.assertIsNone(payload["texto"])
                self.assertEqual(len(payload["texto_sha256"]), 64)
                self.assertGreater(payload["caracteres"], 0)

    def test_la_salida_es_determinista(self) -> None:
        otro = lg_inv_extrae.run(self.root, [])
        self.assertEqual(json.dumps(self.eventos, sort_keys=True), json.dumps(otro, sort_keys=True))


class SeleccionTests(FixtureTestCase):
    def test_un_evento_de_entrada_limita_la_extraccion(self) -> None:
        entrada = [{"kind": "grafo", "article": "LEY_LARGA#art-54", "payload": {"cambio": "modificacion"}}]
        antes = json.dumps(entrada, sort_keys=True)
        eventos = lg_inv_extrae.run(self.root, entrada)
        self.assertEqual(json.dumps(entrada, sort_keys=True), antes)
        preceptos = [evento["article"] for evento in eventos if evento["payload"]["tipo"] == "precepto"]
        self.assertEqual(preceptos, ["LEY_LARGA#art-54"])
        self.assertEqual({evento["payload"]["tipo"] for evento in eventos}, {"fuente", "precepto", "unidad"})

    def test_pedir_un_apartado_extrae_el_articulo_entero(self) -> None:
        eventos = lg_inv_extrae.run(self.root, [{"article": "LEY_LARGA#art-54.2.b"}])
        preceptos = [evento["payload"]["key"] for evento in eventos if evento["payload"]["tipo"] == "precepto"]
        self.assertEqual(preceptos, ["art-54"])
        self.assertEqual(len([e for e in eventos if e["payload"]["tipo"] == "unidad"]), 7)

    def test_un_articulo_sin_fuente_se_busca_en_todas(self) -> None:
        eventos = lg_inv_extrae.run(self.root, [{"article": "art-56"}])
        articulos = [evento["article"] for evento in eventos if evento["payload"]["tipo"] == "precepto"]
        self.assertEqual(articulos, ["LEY_LARGA#art-56"])

    def test_un_precepto_que_no_existe_sale_como_no_extraido(self) -> None:
        eventos = lg_inv_extrae.run(self.root, [{"article": "LEY_LARGA#art-99"}])
        faltan = [evento for evento in eventos if evento["payload"]["tipo"] == "no_extraido"]
        self.assertEqual(len(faltan), 1)
        self.assertEqual(faltan[0]["article"], None)
        self.assertEqual(faltan[0]["payload"]["motivo"], "precepto_no_indexado")
        self.assertEqual(faltan[0]["payload"]["solicitado"], "LEY_LARGA#art-99")
        self.assertTrue(faltan[0]["review_required"])

    def test_una_fuente_que_no_esta_en_el_manifest_sale_como_tal(self) -> None:
        eventos = lg_inv_extrae.run(self.root, [{"article": "NO_EXISTE#art-1"}])
        faltan = [evento for evento in eventos if evento["payload"]["tipo"] == "no_extraido"]
        self.assertEqual([evento["payload"]["motivo"] for evento in faltan], ["fuente_no_fijada"])

    def test_un_precepto_que_el_registro_no_indexa_sale_con_su_motivo(self) -> None:
        eventos = lg_inv_extrae.run(self.root, [{"article": "LEY_FORAL#art-1"}])
        faltan = [evento for evento in eventos if evento["payload"]["tipo"] == "no_extraido"]
        self.assertEqual([evento["payload"]["motivo"] for evento in faltan], ["precepto_no_indexado"])

    def _run_contando_extract_source(self, entrada: list[dict]) -> tuple[list[dict], list[str]]:
        """Ejecuta `lg_inv_extrae.run` contando cada llamada real a `ni.extract_source`."""
        visitadas: list[str] = []
        original = lg_inv_extrae.ni.extract_source

        def wrapper(path: Path):
            visitadas.append(Path(path).relative_to(self.root).as_posix())
            return original(path)

        lg_inv_extrae.ni.extract_source = wrapper
        try:
            eventos = lg_inv_extrae.run(self.root, entrada)
        finally:
            lg_inv_extrae.ni.extract_source = original
        return eventos, visitadas

    def test_seleccion_una_norma_con_article_none_visita_solo_esa(self) -> None:
        entrada = [{"kind": "inv_integra", "article": None, "payload": {"source_id": "LEY_LARGA", "unit_path": []}}]
        eventos, visitadas = self._run_contando_extract_source(entrada)
        self.assertEqual(visitadas, ["sources/larga.md"])
        fuentes = {e["payload"]["source_id"] for e in eventos if e["payload"]["tipo"] == "fuente"}
        self.assertEqual(fuentes, {"LEY_LARGA"})

    def test_seleccion_dos_normas_con_article_none_visita_solo_esas_dos(self) -> None:
        entrada = [
            {"kind": "inv_integra", "article": None, "payload": {"source_id": "LEY_LARGA", "unit_path": []}},
            {"kind": "inv_integra", "article": None, "payload": {"source_id": "CCAA_CATALUNA", "unit_path": []}},
        ]
        eventos, visitadas = self._run_contando_extract_source(entrada)
        self.assertEqual(visitadas, ["sources/catalana.md", "sources/larga.md"])
        fuentes = {e["payload"]["source_id"] for e in eventos if e["payload"]["tipo"] == "fuente"}
        self.assertEqual(fuentes, {"LEY_LARGA", "CCAA_CATALUNA"})

    def test_seleccion_norma_desconocida_no_visita_ninguna_y_reporta_error(self) -> None:
        entrada = [{"kind": "inv_integra", "article": None, "payload": {"source_id": "NO_EXISTE", "unit_path": []}}]
        eventos, visitadas = self._run_contando_extract_source(entrada)
        self.assertEqual(visitadas, [])
        faltan = [e for e in eventos if e["payload"]["tipo"] == "no_extraido"]
        self.assertEqual(len(faltan), 1)
        self.assertEqual(faltan[0]["payload"]["solicitado"], "NO_EXISTE")
        self.assertEqual(faltan[0]["payload"]["motivo"], "fuente_no_fijada")
        self.assertTrue(faltan[0]["review_required"])

    def test_seleccion_mixta_visita_solo_solicitadas_y_reporta_desconocida(self) -> None:
        entrada = [
            {"kind": "inv_integra", "article": None, "payload": {"source_id": "LEY_LARGA", "unit_path": []}},
            {"kind": "grafo", "article": "CCAA_CATALUNA#art-684-2", "payload": {"source_id": "CCAA_CATALUNA"}},
            {"kind": "inv_integra", "article": None, "payload": {"source_id": "NO_EXISTE", "unit_path": []}},
        ]
        eventos, visitadas = self._run_contando_extract_source(entrada)
        self.assertEqual(visitadas, ["sources/catalana.md", "sources/larga.md"])
        preceptos_cat = [
            e["article"]
            for e in eventos
            if e["payload"]["tipo"] == "precepto" and e["payload"]["source_id"] == "CCAA_CATALUNA"
        ]
        self.assertEqual(preceptos_cat, ["CCAA_CATALUNA#art-684-2"])
        preceptos_larga = [
            e["article"]
            for e in eventos
            if e["payload"]["tipo"] == "precepto" and e["payload"]["source_id"] == "LEY_LARGA"
        ]
        self.assertGreater(len(preceptos_larga), 1)
        faltan = [e for e in eventos if e["payload"]["tipo"] == "no_extraido"]
        self.assertEqual([(f["payload"]["solicitado"], f["payload"]["motivo"]) for f in faltan], [("NO_EXISTE", "fuente_no_fijada")])

    def test_corpus_completo_explicito_visita_todas_las_normas(self) -> None:
        eventos_vacio, visitadas_vacio = self._run_contando_extract_source([])
        self.assertEqual(
            visitadas_vacio,
            ["sources/catalana.md", "sources/duplicada.md", "sources/foral.md", "sources/larga.md"],
        )
        self.assertEqual(
            {e["payload"]["source_id"] for e in eventos_vacio if e["payload"]["tipo"] == "fuente"},
            {"CCAA_CATALUNA", "LEY_DUPLICADA", "LEY_FORAL", "LEY_LARGA"},
        )
        # También con todas las semillas explícitas de las 4 fuentes.
        semillas = [
            {"kind": "inv_integra", "article": None, "payload": {"source_id": sid, "unit_path": []}}
            for sid in ("CCAA_CATALUNA", "LEY_DUPLICADA", "LEY_FORAL", "LEY_LARGA")
        ]
        _, visitadas_todas = self._run_contando_extract_source(semillas)
        self.assertEqual(visitadas_todas, visitadas_vacio)


class CliTests(FixtureTestCase):
    def ejecutar(self, *argumentos: str) -> tuple[int, str]:
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = lg_inv_extrae.main(["extraer", "--root", str(self.root), *argumentos])
        return codigo, salida.getvalue()

    def test_la_cli_resume_en_texto(self) -> None:
        codigo, texto = self.ejecutar("--summary")
        self.assertEqual(codigo, 0)
        self.assertIn("por tipo:", texto)
        self.assertIn("precepto", texto)

    def test_la_cli_emite_json_con_esquema_y_resumen(self) -> None:
        codigo, texto = self.ejecutar("--articulo", "CCAA_CATALUNA#art-684-2", "--sin-texto")
        self.assertEqual(codigo, 0)
        datos = json.loads(texto)
        self.assertEqual(datos["schema"], lg_inv_extrae.SCHEMA)
        self.assertEqual(datos["resumen"]["por_tipo"], {"fuente": 1, "precepto": 1})
        self.assertIsNone(datos["eventos"][1]["payload"]["texto"])

    def test_la_cli_sale_dos_si_falta_el_precepto_pedido(self) -> None:
        codigo, texto = self.ejecutar("--articulo", "CCAA_CATALUNA#art-684-9", "--summary")
        self.assertEqual(codigo, 2)
        self.assertIn("precepto_no_indexado", texto)

    def test_la_cli_escribe_el_informe_en_fichero(self) -> None:
        destino = self.root / "_target" / "informe.json"
        codigo, texto = self.ejecutar("--out", str(destino))
        self.assertEqual(codigo, 0)
        self.assertEqual(texto, "")
        datos = json.loads(destino.read_text(encoding="utf-8"))
        self.assertEqual(datos["schema"], lg_inv_extrae.SCHEMA)
        self.assertTrue(datos["eventos"])

    def test_la_cli_lee_eventos_de_entrada(self) -> None:
        entrada = self.root / "entrada.json"
        entrada.write_text(json.dumps([{"article": "LEY_LARGA#art-55"}]), encoding="utf-8")
        codigo, texto = self.ejecutar("--events", str(entrada), "--summary")
        self.assertEqual(codigo, 0)
        self.assertIn("preceptos por fuente: LEY_LARGA 1", texto)


# ------------------------------------------------------- fuentes fijadas del repo


CATALUNA_REAL = RAIZ / "sources" / "ccaa" / "2026" / "cataluna" / "BOE-A-2024-6951.md"
RGAT_REAL = RAIZ / "sources" / "lgt_58_2003" / "2026" / "BOE-A-2007-15984.md"
CATALUNA_PRE2027_REAL = (
    RAIZ / "sources" / "ccaa" / "2026" / "cataluna" / "pre2027" / "BOE-A-2024-6951.pre2027-0d3f84b70944.md"
)


def _hay_fuentes(*rutas: Path) -> bool:
    return all(ruta.exists() for ruta in rutas)


def _eventos_de(root: Path, *articulos: str) -> list[dict]:
    return lg_inv_extrae.run(root, [], articulos=list(articulos))


@unittest.skipUnless(_hay_fuentes(CATALUNA_REAL), "falta la fuente fijada de Cataluña")
class CatalunaFijadaTests(unittest.TestCase):
    """El caso que nombra el ticket sobre el texto fijado, no sobre una copia."""

    def test_684_1_y_684_2_son_preceptos_distintos_y_con_texto_distinto(self) -> None:
        extraccion = ni.extract_source(CATALUNA_REAL)
        claves = {precepto["key"] for precepto in extraccion.precepts}
        self.assertIn("art-684-1", claves)
        self.assertIn("art-684-2", claves)
        eventos = _eventos_de(RAIZ, "CCAA_CATALUNA#art-684-1", "CCAA_CATALUNA#art-684-2")
        preceptos = [e for e in eventos if e["payload"]["tipo"] == "precepto"]
        self.assertEqual([e["article"] for e in preceptos], ["CCAA_CATALUNA#art-684-1", "CCAA_CATALUNA#art-684-2"])
        primero, segundo = preceptos
        self.assertNotEqual(primero["payload"]["ancla"], segundo["payload"]["ancla"])
        self.assertNotEqual(primero["payload"]["texto_sha256"], segundo["payload"]["texto_sha256"])
        self.assertIn("declaración informativa notarial", primero["payload"]["texto"])
        self.assertIn("(Derogado)", segundo["payload"]["texto"])
        self.assertEqual(segundo["boe_id"], "BOE-A-2024-6951")

    def test_684_2_tiene_su_instantanea_pre2027_en_el_use_for(self) -> None:
        manifest = ni.read_json(RAIZ / "sources" / "MANIFEST.json")
        sources: dict[str, dict] = {}
        for entrada in manifest["norms"]:
            local = entrada.get("local_path")
            if not local:
                continue
            path = RAIZ / local
            extraccion = ni.extract_source(path)
            ficha = ni.describe_source(entrada, extraccion, local, _digest(path))
            sources[ficha["id"]] = ficha
        indice = ni.build_use_for_index(manifest, ni.build_alias_index(sources))
        self.assertEqual(indice["no_interpretados"], [])
        self.assertIn("CCAA_CATALUNA#art-684-2", indice["preceptos"])
        self.assertEqual(
            indice["preceptos"]["CCAA_CATALUNA#art-684-2"]["instantanea"], "CCAA_CATALUNA_PRE2027_A"
        )
        self.assertNotIn("CCAA_CATALUNA#art-684", indice["preceptos"])

    def test_las_huellas_del_cuerpo_coinciden_con_el_registro_en_toda_la_fuente(self) -> None:
        extraccion = ni.extract_source(CATALUNA_REAL)
        esperado = [(precepto["key"], precepto["sha256"]) for precepto in extraccion.precepts]
        eventos = [
            evento
            for evento in lg_inv_extrae.run(RAIZ, [])
            if evento["payload"]["tipo"] == "precepto"
            and evento["payload"]["source_id"] == "CCAA_CATALUNA"
        ]
        # Mismo orden y misma huella que el registro: el corte literal no puede divergir de él.
        self.assertEqual(
            [(evento["payload"]["key"], evento["payload"]["cuerpo_sha256"]) for evento in eventos],
            esperado,
        )

    def test_el_duplicado_de_la_fuente_se_informa_y_no_se_oculta(self) -> None:
        eventos = lg_inv_extrae.run(RAIZ, [])
        duplicados = [
            e for e in eventos if e["payload"]["tipo"] == "duplicado" and e["payload"]["source_id"] == "CCAA_CATALUNA"
        ]
        # La fuente fijada repite `Artículo 632-28`: se informa con sus dos líneas.
        self.assertEqual([e["payload"]["key"] for e in duplicados], ["art-632-28"])
        self.assertEqual(len(duplicados[0]["payload"]["lineas"]), 2)
        self.assertTrue(duplicados[0]["review_required"])

    def test_684_2_de_la_instantanea_pre2027_tiene_el_mismo_identificador(self) -> None:
        if not CATALUNA_PRE2027_REAL.exists():
            self.skipTest("falta la instantánea pre2027 de Cataluña")
        eventos = _eventos_de(RAIZ, "CCAA_CATALUNA_PRE2027_A#art-684-2")
        preceptos = [e for e in eventos if e["payload"]["tipo"] == "precepto"]
        self.assertEqual([e["article"] for e in preceptos], ["CCAA_CATALUNA_PRE2027_A#art-684-2"])
        self.assertEqual(preceptos[0]["source_commit"], "0d3f84b709448974634633c784ea17641536c6e6")


@unittest.skipUnless(_hay_fuentes(RGAT_REAL), "falta la fuente fijada del reglamento")
class Articulos54a57FijadosTests(unittest.TestCase):
    """Artículos 54 a 57 con `bis` y `ter`, y sus disposiciones, sobre el texto fijado."""

    def test_54_a_57_con_bis_y_ter_son_preceptos_distintos(self) -> None:
        extraccion = ni.extract_source(RGAT_REAL)
        claves = [precepto["key"] for precepto in extraccion.precepts]
        for esperada in ("art-54", "art-54-bis", "art-54-ter", "art-55", "art-56", "art-57"):
            self.assertIn(esperada, claves)
        seleccion = ["art-54", "art-54-bis", "art-54-ter", "art-55", "art-56", "art-57"]
        self.assertEqual(len(set(seleccion)), 6)
        eventos = _eventos_de(RAIZ, *[f"RGAT_1065_2007#{clave}" for clave in seleccion])
        articulos = [e["article"] for e in eventos if e["payload"]["tipo"] == "precepto"]
        self.assertEqual(articulos, [f"RGAT_1065_2007#{clave}" for clave in seleccion])

    def test_54_bis_trae_sus_apartados_y_letras(self) -> None:
        eventos = _eventos_de(RAIZ, "RGAT_1065_2007#art-54-bis")
        unidades = [e for e in eventos if e["payload"]["tipo"] == "unidad"]
        rutas = [unidad["payload"]["unit_path"] for unidad in unidades]
        self.assertIn(["1"], rutas)
        self.assertIn(["2", "a"], rutas)
        self.assertIn(["8", "d"], rutas)
        self.assertEqual(len(rutas), 20)
        ultima = unidades[-1]
        self.assertEqual(ultima["payload"]["unit_path"], ["8", "d"])
        self.assertNotIn("Se añade por", ultima["payload"]["texto"])

    def test_las_disposiciones_se_extraen_con_su_clave(self) -> None:
        extraccion = ni.extract_source(RGAT_REAL)
        claves = [precepto["key"] for precepto in extraccion.precepts]
        finales = [clave for clave in claves if clave.startswith("df-")]
        self.assertTrue(finales, "la fuente fijada debería tener disposiciones finales")
        eventos = _eventos_de(RAIZ, f"RGAT_1065_2007#{finales[0]}")
        preceptos = [e for e in eventos if e["payload"]["tipo"] == "precepto"]
        self.assertEqual(preceptos[0]["payload"]["key"], finales[0])
        self.assertEqual(preceptos[0]["payload"]["unit_path"], [])

    def test_la_jerarquia_del_articulo_54_sale_del_encabezado(self) -> None:
        eventos = _eventos_de(RAIZ, "RGAT_1065_2007#art-54")
        precepto = [e for e in eventos if e["payload"]["tipo"] == "precepto"][0]
        self.assertEqual(
            precepto["payload"]["jerarquia"][-2:],
            [
                "Sección 2.ª Obligaciones de presentar declaraciones informativas",
                "Subsección 6.ª Otras obligaciones de información",
            ],
        )
        self.assertIn("TÍTULO II. Las obligaciones tributarias formales", precepto["payload"]["jerarquia"])


if __name__ == "__main__":
    unittest.main()
