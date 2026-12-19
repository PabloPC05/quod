"""Tests de `scripts/lg_inv_xml.py` (INV19 1/12: adaptador XML BOE → registros).

Sin red, sin Catala y sin `legalize`: se ejecutan con `python3 tests/normative/test_lg_inv_xml.py`.
Cubren tres cosas a la vez:

1. **El contrato común de la familia LG19**: `run(root, events) -> list[dict]` offline, evento con
   `kind`/`boe_id`/`article`/`tax_year`/`source_commit`/`evidence`/`review_required`/`payload`,
   `null` cuando falta el dato y ninguna excepción por una fuente ilegible.
2. **El adaptador**: XML del BOE → registros con bloque, versiones fechadas y `unit_path` de
   apartado/letra; los casos que el corpus de `sources/` no puede montar (centinela de vigencia
   indefinida, versión sin fecha de publicación, numeración reiniciada, bloque caducado).
3. **La comparación con el Markdown** y el límite real: el `MANIFEST` de Quod no fija ningún XML,
   así que hoy el adaptador solo puede decir «no hay fuente» — y eso también se comprueba.

El repo sintético reproduce la forma del XML consolidado del BOE
(`<response><data><metadatos/><texto><bloque><version><p>`) para no depender de una descarga.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

scripts_dir = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(scripts_dir))

import lg_inv_xml  # noqa: E402
import normative_impact as ni  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parents[2]
LIRPF = "BOE-A-2006-20764"
LIRPF_ID = "LIRPF_35_2006"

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

#: Gramática de `evidence` de `docs/lg_integracion.md`: lo que el integrador sabe verificar.
EVIDENCE_PATTERNS = (
    re.compile(r"^sources/[A-Za-z0-9_./-]+(?:#[\w.'-]+)?$"),
    re.compile(r"^commit:[0-9a-f]{40}$"),
    re.compile(r"^boe:[A-Z]{2,6}-[A-Za-z]-\d{4}-\d+$"),
    re.compile(r"^sha256:[0-9a-f]{64}$"),
    re.compile(r"^(?:src|docs|tests|scripts)/[A-Za-z0-9_./-]+$"),
)


# ----------------------------------------------------------------- XML sintético

def p(clase: str, texto: str) -> str:
    return f'<p class="{clase}">{texto}</p>'


def version(
    id_norma: str,
    *,
    publicacion: str | None = None,
    vigencia: str | None = None,
    parrafos: tuple[str, ...] = (),
    notas: tuple[str, ...] = (),
) -> str:
    atributos = [f'id_norma="{id_norma}"']
    if publicacion is not None:
        atributos.append(f'fecha_publicacion="{publicacion}"')
    if vigencia is not None:
        atributos.append(f'fecha_vigencia="{vigencia}"')
    cuerpo = "\n".join(parrafos)
    if notas:
        cuerpo += "\n<blockquote>" + "".join(
            f'<p class="nota_pie">{nota}</p>' for nota in notas
        ) + "</blockquote>"
    return f'<version {" ".join(atributos)}>\n{cuerpo}\n</version>'


def bloque(
    identificador: str,
    titulo: str,
    versiones: tuple[str, ...],
    *,
    tipo: str = "precepto",
    caducidad: str | None = None,
) -> str:
    atributo_caducidad = f' fecha_caducidad="{caducidad}"' if caducidad else ""
    return (
        f'<bloque id="{identificador}" tipo="{tipo}" titulo="{titulo}"{atributo_caducidad}>\n'
        + "\n".join(versiones)
        + "\n</bloque>"
    )


def xml_boe(
    bloques: tuple[str, ...],
    *,
    identificador: str = "BOE-A-2099-0001",
    publicacion: str | None = "20991129",
    vigencia: str | None = "21000101",
    disposicion: str | None = "20991120",
    actualizacion: str | None = "20991215",
) -> str:
    metadatos = [f"<identificador>{identificador}</identificador>"]
    metadatos.append("<titulo>Ley 1/2099, de prueba, del impuesto sintético.</titulo>")
    if disposicion:
        metadatos.append(f"<fecha_disposicion>{disposicion}</fecha_disposicion>")
    if publicacion:
        metadatos.append(f"<fecha_publicacion>{publicacion}</fecha_publicacion>")
    if vigencia:
        metadatos.append(f"<fecha_vigencia>{vigencia}</fecha_vigencia>")
    if actualizacion:
        metadatos.append(f"<fecha_actualizacion>{actualizacion}</fecha_actualizacion>")
    return (
        "<response><status><code>200</code></status><data>\n<metadatos>\n"
        + "\n".join(metadatos)
        + "\n</metadatos>\n<texto>\n"
        + "\n".join(bloques)
        + "\n</texto>\n</data></response>"
    )


FRONTMATTER = """---
title: "{title}"
identifier: "{identifier}"
publication_date: "{publication_date}"
last_updated: "{last_updated}"
status: "in_force"
enactment_date: "{enactment_date}"
entry_into_force: "{entry_into_force}"
---

# {title}
"""


def documento_markdown(
    *,
    identifier: str = "BOE-A-2099-0001",
    publicacion: str = "2099-11-29",
    actualizacion: str = "2099-12-15",
    disposicion: str = "2099-11-20",
    vigencia: str = "2100-01-01",
    cuerpo: str = "",
) -> str:
    cabecera = FRONTMATTER.format(
        title="Ley 1/2099, de prueba",
        identifier=identifier,
        publication_date=publicacion,
        last_updated=actualizacion,
        enactment_date=disposicion,
        entry_into_force=vigencia,
    )
    return cabecera + "\n" + cuerpo


CUERPO_ARTICULO = """###### Artículo 24. Rendimiento en caso de parentesco.

El rendimiento neto total no podrá ser inferior al que resulte de las reglas del artículo anterior.

1. Cuando el rendimiento se ponga de manifiesto por parentesco se aplicará lo siguiente:

a) La reducción será del treinta por ciento.

> <small>Se modifica, con efectos desde el 1 de enero de 2101, por el art. 6.3.1 del Real Decreto-ley 29/2099, de 6 octubre.</small>
"""


class RepoSintetico:
    """Árbol mínimo con la forma de `sources/`: `MANIFEST` + fuentes fijadas."""

    def __init__(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="lg_inv_xml_"))
        (self.root / "sources").mkdir(parents=True, exist_ok=True)

    def escribir(self, relpath: str, contenido: str) -> Path:
        ruta = self.root / relpath
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(contenido, encoding="utf-8")
        return ruta

    def manifestar(self, entradas: list[dict], pinned_commit: str | None = None) -> None:
        for entrada in entradas:
            ruta = self.root / entrada["local_path"]
            if ruta.is_file():
                entrada.setdefault("sha256", ni.sha256_bytes(ruta.read_bytes()))
                entrada.setdefault("bytes", len(ruta.read_bytes()))
        payload = {
            "source_repo": "https://github.com/legalize-dev/legalize-es",
            "pinned_commit": pinned_commit,
            "norms": entradas,
        }
        (self.root / "sources" / "MANIFEST.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8"
        )

    def limpiar(self) -> None:
        shutil.rmtree(self.root, ignore_errors=True)


def evento(
    *,
    boe_id: str | None = "BOE-A-2099-0001",
    article: str | None = "art-24",
    tax_year: int | None = 2100,
    payload: dict | None = None,
    **extra: object,
) -> dict:
    return {
        "kind": "inv_xml",
        "boe_id": boe_id,
        "article": article,
        "tax_year": tax_year,
        "source_commit": None,
        "evidence": [],
        "review_required": False,
        "payload": dict(payload or {}),
        **extra,
    }


# --------------------------------------------------------------------- contrato


class ContratoLG19(unittest.TestCase):
    """El evento de salida cumple el contrato de `docs/lg_integracion.md`."""

    def setUp(self) -> None:
        self.repo = RepoSintetico()
        self.xml = xml_boe(
            (
                bloque(
                    "a24",
                    "Artículo 24. Rendimiento en caso de parentesco.",
                    (
                        version(
                            "BOE-A-2015-0001",
                            publicacion="20151120",
                            vigencia="20160101",
                            parrafos=(
                                p("articulo", "Artículo 24. Rendimiento en caso de parentesco."),
                                p("parrafo", "1. Redacción vigente durante 2026."),
                            ),
                        ),
                    ),
                ),
            )
        )
        self.repo.escribir("sources/ley/2099/BOE-A-2099-0001.xml", self.xml)
        self.repo.manifestar(
            [
                {
                    "id": "LEY_SINTETICA_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/ley/2099/BOE-A-2099-0001.xml",
                    "legalize_path": "es/xx/BOE-A-2099-0001.xml",
                    "tax_year": 2016,
                    "commit": "a" * 40,
                }
            ]
        )

    def tearDown(self) -> None:
        self.repo.limpiar()

    def test_ocho_claves_y_tipos(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2026)])
        self.assertEqual(len(salida), 1)
        salida_evento = salida[0]
        self.assertEqual(set(salida_evento), CONTRACT_KEYS)
        self.assertEqual(salida_evento["kind"], "inv_xml")
        self.assertEqual(salida_evento["boe_id"], "BOE-A-2099-0001")
        self.assertEqual(salida_evento["article"], "art-24")
        self.assertEqual(salida_evento["tax_year"], 2026)
        self.assertIsInstance(salida_evento["source_commit"], str)
        self.assertRegex(salida_evento["source_commit"], r"^[0-9a-f]{40}$")
        self.assertIsInstance(salida_evento["evidence"], list)
        self.assertIsInstance(salida_evento["review_required"], bool)
        self.assertIsInstance(salida_evento["payload"], dict)

    def test_payload_tiene_source_id_y_unit_path(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2026)])[0]
        payload = salida["payload"]
        self.assertEqual(payload["source_id"], "LEY_SINTETICA_XML")
        self.assertEqual(payload["unit_path"], [])
        self.assertEqual(payload["schema"], "quod.lg.inv_xml/1")
        self.assertIn("bloque", payload)
        self.assertIn("fechas", payload)
        self.assertIn("trazabilidad", payload)

    def test_evidencia_en_la_gramatica_del_integrador(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2026)])[0]
        self.assertTrue(salida["evidence"])
        for item in salida["evidence"]:
            self.assertTrue(
                any(patron.match(item) for patron in EVIDENCE_PATTERNS),
                f"evidencia fuera de gramática: {item!r}",
            )
        self.assertIn("sources/ley/2099/BOE-A-2099-0001.xml#art-24", salida["evidence"])

    def test_boe_id_fuera_del_manifest(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(boe_id="BOE-A-2000-1")])[0]
        self.assertTrue(salida["review_required"])
        motivos = [aviso["motivo"] for aviso in salida["payload"]["avisos"]]
        self.assertIn("boe_id_fuera_del_manifest", motivos)
        self.assertIsNone(salida["source_commit"])
        self.assertEqual(salida["evidence"], [])

    def test_evento_sin_boe_id(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(boe_id=None)])[0]
        self.assertTrue(salida["review_required"])
        self.assertIsNone(salida["boe_id"])
        self.assertIn("sin_boe_id", [aviso["motivo"] for aviso in salida["payload"]["avisos"]])

    def test_no_muta_la_entrada(self) -> None:
        eventos = [evento(tax_year=2026, payload={"modo": "inventario", "unit_path": ["1"]})]
        copia = json.loads(json.dumps(eventos))
        lg_inv_xml.run(self.repo.root, eventos)
        self.assertEqual(eventos, copia)

    def test_determinista(self) -> None:
        eventos = [evento(tax_year=2026), evento(article="da-61", tax_year=2026)]
        primera = lg_inv_xml.run(self.repo.root, eventos)
        segunda = lg_inv_xml.run(self.repo.root, eventos)
        self.assertEqual(primera, segunda)

    def test_lista_vacia(self) -> None:
        self.assertEqual(lg_inv_xml.run(self.repo.root, []), [])

    def test_evento_no_dict_se_ignora(self) -> None:
        self.assertEqual(lg_inv_xml.run(self.repo.root, ["no soy un evento"]), [])


# --------------------------------------------------------------------- adaptador


class AdaptadorXml(unittest.TestCase):
    """XML del BOE → registros con bloque, fechas y trazabilidad."""

    XML = xml_boe(
        (
            bloque(
                "a24",
                "Artículo 24. Rendimiento en caso de parentesco.",
                (
                    version(
                        "BOE-A-2015-0001",
                        publicacion="20151120",
                        vigencia="20260101",
                        parrafos=(
                            p("articulo", "Artículo 24. Rendimiento en caso de parentesco."),
                            p("parrafo", "El rendimiento neto total no podrá ser inferior."),
                            p("parrafo", "1. Regla primera."),
                            p("parrafo_2", "a) Letra a."),
                            p("parrafo_2", "b) Letra b."),
                            p("parrafo", "2. Regla segunda."),
                        ),
                        notas=(
                            "Se modifica, con efectos desde el 1 de enero de 2101, por el art. 6.3.1 "
                            "del Real Decreto-ley 29/2099, de 6 de octubre.",
                        ),
                    ),
                ),
            ),
        )
    )

    def test_registro_con_bloque_fechas_y_trazabilidad(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(self.XML)
        self.assertEqual(documento.boe_id, "BOE-A-2099-0001")
        self.assertEqual([bloque.article for bloque in documento.bloques], ["art-24"])
        filas = lg_inv_xml.registros(documento)
        self.assertEqual(
            [fila["unidad"]["ruta"] for fila in filas],
            [[], ["1"], ["1", "a"], ["1", "b"], ["2"]],
        )
        primera = filas[1]
        self.assertEqual(primera["bloque"]["id"], "a24")
        self.assertEqual(primera["bloque"]["tipo"], "precepto")
        self.assertEqual(primera["version"]["publicacion"], "2015-11-20")
        self.assertEqual(primera["version"]["vigencia"], "2026-01-01")
        self.assertEqual(primera["version"]["en_vigor_desde"], "2026-01-01")
        self.assertEqual(primera["version"]["id_norma"], "BOE-A-2015-0001")
        self.assertRegex(primera["unidad"]["huella"], r"^[0-9a-f]{64}$")

    def test_notas_con_fecha_de_efectos(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(self.XML)
        version_xml = documento.bloques[0].versiones[0]
        self.assertEqual(len(version_xml.notas), 1)
        self.assertEqual(version_xml.notas[0]["fecha"], "2101-01-01")
        self.assertEqual(version_xml.notas[0]["clase"], "reforma")

    def test_centinela_de_vigencia_indefinida(self) -> None:
        self.assertIsNone(lg_inv_xml.fecha_boe("99999999"))
        xml = xml_boe(
            (
                bloque(
                    "a1",
                    "Artículo 1. Objeto.",
                    (
                        version(
                            "BOE-A-2099-0001",
                            publicacion="20991129",
                            vigencia="99999999",
                            parrafos=(p("parrafo", "1. Objeto."),),
                        ),
                    ),
                ),
            )
        )
        documento = lg_inv_xml.parse_texto_xml(xml)
        version_xml = documento.bloques[0].versiones[0]
        self.assertIsNone(version_xml.vigencia)
        self.assertEqual(version_xml.en_vigor_desde, "2099-11-29")

    def test_version_sin_fecha_de_publicacion_se_conserva(self) -> None:
        xml = xml_boe(
            (
                bloque(
                    "a1",
                    "Artículo 1. Objeto.",
                    (
                        version(
                            "BOE-A-2099-0001",
                            vigencia="21000101",
                            parrafos=(p("parrafo", "1. Objeto."),),
                        ),
                    ),
                ),
            )
        )
        documento = lg_inv_xml.parse_texto_xml(xml)
        self.assertEqual(len(documento.bloques[0].versiones), 1)
        self.assertIsNone(documento.bloques[0].versiones[0].publicacion)
        motivos = [aviso["motivo"] for aviso in documento.avisos]
        self.assertIn("version_sin_fecha_de_publicacion", motivos)

    def test_xml_ilegible_no_lanza(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(b"<response><data><texto>")
        self.assertEqual(documento.bloques, [])
        self.assertEqual(documento.avisos[0]["motivo"], "xml_ilegible")

    def test_xml_sin_bloques_avisa(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(xml_boe(()))
        self.assertEqual(documento.bloques, [])
        self.assertIn("sin_bloques", [aviso["motivo"] for aviso in documento.avisos])

    def test_espacio_de_nombres(self) -> None:
        xml = (
            '<response xmlns:b="https://www.boe.es/ns">'
            "<data><texto>"
            '<b:bloque id="a1" tipo="precepto" titulo="Artículo 1. Objeto.">'
            '<b:version id_norma="BOE-A-2099-0001" fecha_publicacion="20991129" '
            'fecha_vigencia="21000101">'
            '<b:p class="parrafo">1. Objeto.</b:p>'
            "</b:version></b:bloque></texto></data></response>"
        )
        documento = lg_inv_xml.parse_texto_xml(xml)
        self.assertEqual(len(documento.bloques), 1)
        self.assertEqual(documento.bloques[0].article, "art-1")

    def test_bloque_no_precepto_no_tiene_precepto(self) -> None:
        xml = xml_boe(
            (
                bloque(
                    "tpreliminar",
                    "TÍTULO PRELIMINAR",
                    (version("BOE-A-2099-0001", publicacion="20991129", parrafos=(p("titulo", "TÍTULO PRELIMINAR"),)),),
                    tipo="encabezado",
                ),
            )
        )
        documento = lg_inv_xml.parse_texto_xml(xml)
        self.assertIsNone(documento.bloques[0].article)

    def test_precepto_desde_el_id_del_bloque(self) -> None:
        self.assertEqual(lg_inv_xml._article_desde_id_de_bloque("a24", "precepto"), "art-24")
        self.assertEqual(lg_inv_xml._article_desde_id_de_bloque("da61", "precepto"), "da-61")
        self.assertIsNone(lg_inv_xml._article_desde_id_de_bloque("a1", "encabezado"))

    def test_normalizacion_del_article(self) -> None:
        casos = {
            "art-24": "art-24",
            "art-24-bis": "art-24-bis",
            "art. 24": "art-24",
            "Artículo 24": "art-24",
            "art 24 bis": "art-24-bis",
            "DA 61": "da-61",
            "DF única": "df-unico",
            "dd-?": "dd-?",
            "a24": "art-24",
            "anexo I": None,
            "": None,
            None: None,
        }
        for entrada, esperado in casos.items():
            self.assertEqual(lg_inv_xml._normalizar_article(entrada), esperado, entrada)

    def test_disposicion_sin_ordinal_es_reparable(self) -> None:
        """La clave sin ordinal (`dd-?`) que produce LG19 se puede volver a pedir."""
        xml = xml_boe(
            (
                bloque(
                    "dd1",
                    "Disposición derogatoria.",
                    (
                        version(
                            "BOE-A-2099-0001",
                            publicacion="20991129",
                            parrafos=(p("parrafo", "Queda derogada la Ley de 1 de enero de 2078."),),
                        ),
                    ),
                ),
            )
        )
        documento = lg_inv_xml.parse_texto_xml(xml)
        self.assertEqual([bloque.article for bloque in documento.bloques], ["dd-?"])
        seleccion = lg_inv_xml.seleccionar(documento, "dd-?", "2100-12-31")
        self.assertIsNotNone(seleccion.bloque)
        self.assertIsNotNone(seleccion.version)


# ---------------------------------------------------------------------- unidades


class Unidades(unittest.TestCase):
    """`unit_path`: apartados y letras del texto, nunca de la clase CSS."""

    def _unidades(self, parrafos: tuple[str, ...]) -> tuple[tuple[str, ...], ...]:
        documento = lg_inv_xml.parse_texto_xml(
            xml_boe(
                (
                    bloque(
                        "a24",
                        "Artículo 24. Rendimiento.",
                        (version("BOE-A-2099-0001", publicacion="20991129", parrafos=parrafos),),
                    ),
                )
            )
        )
        return tuple(
            fila["unidad"]["ruta"] for fila in lg_inv_xml.registros(documento)
        )

    def test_apartados_y_letras(self) -> None:
        self.assertEqual(
            self._unidades(
                (
                    p("parrafo", "1. Primero."),
                    p("parrafo_2", "a) Letra a."),
                    p("parrafo_2", "b) Letra b."),
                    p("parrafo", "2. Segundo."),
                )
            ),
            (["1"], ["1", "a"], ["1", "b"], ["2"]),
        )

    def test_articulo_sin_numerar(self) -> None:
        self.assertEqual(
            self._unidades((p("parrafo", "El rendimiento neto total no podrá ser inferior."),)),
            ([],),
        )

    def test_letras_sin_apartado(self) -> None:
        self.assertEqual(
            self._unidades(
                (p("parrafo", "a) Supuesto primero."), p("parrafo", "b) Supuesto segundo."))
            ),
            (["a"], ["b"]),
        )

    def test_letra_con_prima(self) -> None:
        self.assertEqual(
            self._unidades(
                (
                    p("parrafo", "1. Regla."),
                    p("parrafo_2", "a) Letra a."),
                    p("parrafo_3", "a') Subletra de a."),
                )
            ),
            (["1"], ["1", "a"], ["1", "a'"]),
        )

    def test_parrafo_sin_marca_sigue_en_su_unidad(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(
            xml_boe(
                (
                    bloque(
                        "a1",
                        "Artículo 1. Objeto.",
                        (
                            version(
                                "BOE-A-2099-0001",
                                publicacion="20991129",
                                parrafos=(
                                    p("parrafo", "1. Regla primera."),
                                    p("sangrado", "Continuación de la regla primera."),
                                ),
                            ),
                        ),
                    ),
                )
            )
        )
        filas = lg_inv_xml.registros(documento)
        self.assertEqual([fila["unidad"]["ruta"] for fila in filas], [["1"]])
        self.assertEqual(filas[0]["unidad"]["parrafos"], 2)

    def test_cita_no_abre_unidad(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(
            xml_boe(
                (
                    bloque(
                        "a1",
                        "Artículo 1. Objeto.",
                        (
                            version(
                                "BOE-A-2099-0001",
                                publicacion="20991129",
                                parrafos=(
                                    p("parrafo", "1. Regla primera."),
                                    "<blockquote><p class=\"parrafo\">2. Texto citado que no es "
                                    "unidad del artículo.</p></blockquote>",
                                ),
                            ),
                        ),
                    ),
                )
            )
        )
        self.assertEqual(
            [fila["unidad"]["ruta"] for fila in lg_inv_xml.registros(documento)], [["1"]]
        )

    def test_numeracion_reiniciada_avisa(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(
            xml_boe(
                (
                    bloque(
                        "a1",
                        "Artículo 1. Objeto.",
                        (
                            version(
                                "BOE-A-2099-0001",
                                publicacion="20991129",
                                parrafos=(
                                    p("parrafo", "3. Tercero."),
                                    p("parrafo", "1. Otra vez primero."),
                                ),
                            ),
                        ),
                    ),
                )
            )
        )
        avisos = [aviso["motivo"] for fila in lg_inv_xml.registros(documento) for aviso in fila["avisos"]]
        self.assertIn("numeracion_reiniciada", avisos)

    def test_numero_de_cuatro_cifras_no_es_apartado(self) -> None:
        self.assertEqual(
            self._unidades((p("parrafo", "2015. No es un apartado."),)), ([],)
        )

    def test_tabla_no_es_unidad(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(
            xml_boe(
                (
                    bloque(
                        "a1",
                        "Artículo 1. Objeto.",
                        (
                            version(
                                "BOE-A-2099-0001",
                                publicacion="20991129",
                                parrafos=(p("parrafo", "1. Regla."), "<table><tr><td>x</td></tr></table>"),
                            ),
                        ),
                    ),
                )
            )
        )
        self.assertIn(
            "elemento_sin_unidad", [aviso["motivo"] for aviso in documento.avisos]
        )
        self.assertEqual(
            [fila["unidad"]["ruta"] for fila in lg_inv_xml.registros(documento)], [["1"]]
        )

    def test_referencias_explicitas_del_ancla(self) -> None:
        documento = lg_inv_xml.parse_texto_xml(
            xml_boe(
                (
                    bloque(
                        "a1",
                        "Artículo 1. Objeto.",
                        (
                            version(
                                "BOE-A-2099-0001",
                                publicacion="20991129",
                                parrafos=(
                                    p(
                                        "parrafo",
                                        '1. Véase la <a class="refPost" '
                                        'referencia="BOE-A-2099-9999">letra a) del artículo 20</a>.',
                                    ),
                                ),
                            ),
                        ),
                    ),
                )
            )
        )
        filas = lg_inv_xml.registros(documento)
        self.assertEqual(filas[0]["unidad"]["referencias"], ["BOE-A-2099-9999"])


# ------------------------------------------------------------ fechas y selección

XML_DOS_REDACCIONES = xml_boe(
    (
        bloque(
            "a24",
            "Artículo 24. Rendimiento en caso de parentesco.",
            (
                version(
                    "BOE-A-2015-0001",
                    publicacion="20151120",
                    vigencia="20160101",
                    parrafos=(
                        p("articulo", "Artículo 24. Rendimiento en caso de parentesco."),
                        p("parrafo", "El rendimiento neto total no podrá ser inferior."),
                        p("parrafo", "1. Redacción vigente durante 2026."),
                    ),
                ),
                version(
                    "BOE-A-2026-9999",
                    publicacion="20261126",
                    vigencia="20270101",
                    parrafos=(
                        p("articulo", "Artículo 24. Rendimiento en caso de parentesco."),
                        p("parrafo", "El rendimiento neto total no podrá ser inferior."),
                        p("parrafo", "1. Redacción con efectos 2027."),
                    ),
                ),
            ),
        ),
    ),
    publicacion="20151120",
    vigencia="20160101",
)


MD_ACORDE = documento_markdown(
    publicacion="2015-11-20", vigencia="2016-01-01", cuerpo=CUERPO_ARTICULO
)


class FechasYSeleccion(unittest.TestCase):
    """La vigencia decide, no la publicación: es el defecto que INV19 audita."""

    def setUp(self) -> None:
        self.repo = RepoSintetico()
        self.repo.escribir("sources/L.xml", XML_DOS_REDACCIONES)
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.xml",
                    "tax_year": 2026,
                    "commit": "a" * 40,
                }
            ]
        )

    def tearDown(self) -> None:
        self.repo.limpiar()

    def test_publicada_en_2026_con_efectos_2027_no_rige_en_2026(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2026)])[0]
        payload = salida["payload"]
        self.assertEqual(payload["devengo"], "2026-12-31")
        self.assertEqual(payload["version"]["id_norma"], "BOE-A-2015-0001")
        self.assertEqual(payload["fechas"]["en_vigor_desde"], "2016-01-01")
        self.assertFalse(payload["seleccion"]["coinciden"])
        self.assertEqual(
            payload["seleccion"]["motivo"], "lectura_por_publicacion_distinta"
        )
        self.assertTrue(salida["review_required"])

    def test_en_2027_rige_la_nueva(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2027)])[0]
        payload = salida["payload"]
        self.assertEqual(payload["version"]["id_norma"], "BOE-A-2026-9999")
        self.assertTrue(payload["seleccion"]["coinciden"])
        self.assertIsNone(payload["seleccion"]["motivo"])
        self.assertFalse(salida["review_required"])

    def test_as_of_manda_sobre_el_cierre_del_ejercicio(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"as_of": "2027-06-30"})]
        )[0]
        self.assertEqual(salida["payload"]["devengo"], "2027-06-30")
        self.assertEqual(salida["payload"]["version"]["id_norma"], "BOE-A-2026-9999")

    def test_as_of_ilegible_cae_al_cierre_del_ejercicio(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"as_of": "2026-13-45"})]
        )[0]
        self.assertEqual(salida["payload"]["devengo"], "2026-12-31")

    def test_sin_ejercicio_pide_revision(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=None)])[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["seleccion"]["motivo"], "sin_fecha_de_consulta")
        self.assertIsNone(salida["tax_year"])

    def test_articulo_ausente(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(article="art-99")])[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["seleccion"]["motivo"], "articulo_ausente_en_el_xml")
        self.assertIsNone(salida["payload"]["version"])

    def test_articulo_no_indicado(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento(article=None)])[0]
        self.assertTrue(salida["review_required"])
        self.assertIn(
            "articulo_no_indicado", [aviso["motivo"] for aviso in salida["payload"]["avisos"]]
        )

    def test_unidad_pedida_inexistente(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"unit_path": ["9"]})]
        )[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["unidad"]["ruta"], [])
        self.assertIn(
            "unidad_ausente_en_la_version",
            [aviso["motivo"] for aviso in salida["payload"]["avisos"]],
        )

    def test_unidad_pedida_como_cadena(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"unit_path": "1"})]
        )[0]
        self.assertEqual(salida["payload"]["unit_path"], ["1"])
        self.assertEqual(salida["payload"]["unidad"]["ruta"], ["1"])
        self.assertEqual(salida["payload"]["unidad"]["parrafos"], 1)

    def test_modo_desconocido_avisa(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"modo": "adivinar"})]
        )[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["modo"], "registro")
        self.assertIn(
            "modo_desconocido",
            [aviso["motivo"] for aviso in salida["payload"]["avisos"]],
        )

    def test_bloque_caducado_antes_del_devengo(self) -> None:
        self.repo.escribir(
            "sources/caducada.xml",
            xml_boe(
                (
                    bloque(
                        "a24",
                        "Artículo 24. Derogado.",
                        (
                            version(
                                "BOE-A-2015-0001",
                                publicacion="20151120",
                                vigencia="20160101",
                                parrafos=(p("parrafo", "1. Texto derogado."),),
                            ),
                        ),
                        caducidad="20200101",
                    ),
                )
            ),
        )
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.xml",
                    "commit": "a" * 40,
                },
                {
                    "id": "LEY_CADUCADA",
                    "boe_id": "BOE-A-2099-0002",
                    "local_path": "sources/caducada.xml",
                    "commit": "b" * 40,
                },
            ]
        )
        # El XML fijado de la norma es `L.xml`; para leer el caducado se pide por `payload.xml`.
        salida = lg_inv_xml.run(
            self.repo.root,
            [
                evento(
                    boe_id="BOE-A-2099-0002",
                    tax_year=2026,
                    payload={"xml": "sources/caducada.xml"},
                )
            ],
        )[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(
            salida["payload"]["seleccion"]["motivo"], "bloque_caducado_antes_del_devengo"
        )
        self.assertIsNone(salida["payload"]["version"])

    def test_derogacion_materializada_como_version(self) -> None:
        self.repo.escribir(
            "sources/derogada.xml",
            xml_boe(
                (
                    bloque(
                        "a24",
                        "Artículo 24. Derogado.",
                        (
                            version(
                                "BOE-A-2015-0001",
                                publicacion="20151120",
                                vigencia="20160101",
                                parrafos=(p("parrafo", "1. Texto vivo."),),
                            ),
                            version(
                                "BOE-A-2020-1111",
                                publicacion="20200102",
                                vigencia="20200101",
                                parrafos=(p("parrafo", "(Derogado)"),),
                            ),
                        ),
                        caducidad="20200101",
                    ),
                )
            ),
        )
        salida = lg_inv_xml.run(
            self.repo.root,
            [
                evento(
                    boe_id="BOE-A-2099-0001",
                    tax_year=2026,
                    payload={"xml": "sources/derogada.xml"},
                )
            ],
        )[0]
        self.assertEqual(salida["payload"]["version"]["id_norma"], "BOE-A-2020-1111")
        self.assertEqual(salida["payload"]["fechas"]["caducidad"], "2020-01-01")

    def test_solo_redaccion_posterior_al_devengo(self) -> None:
        self.repo.escribir(
            "sources/futura.xml",
            xml_boe(
                (
                    bloque(
                        "a24",
                        "Artículo 24. Futuro.",
                        (
                            version(
                                "BOE-A-2026-9999",
                                publicacion="20261126",
                                vigencia="20270101",
                                parrafos=(p("parrafo", "1. Texto de 2027."),),
                            ),
                        ),
                    ),
                )
            ),
        )
        salida = lg_inv_xml.run(
            self.repo.root,
            [
                evento(
                    tax_year=2026,
                    payload={"xml": "sources/futura.xml"},
                )
            ],
        )[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(
            salida["payload"]["seleccion"]["motivo"], "solo_redaccion_posterior_al_devengo"
        )
        self.assertIsNone(salida["payload"]["version"])


# ------------------------------------------------------------ fuente y corpus


class FuenteYCorpus(unittest.TestCase):
    """De dónde lee y qué dice cuando no hay de dónde."""

    def setUp(self) -> None:
        self.repo = RepoSintetico()

    def tearDown(self) -> None:
        self.repo.limpiar()

    def test_sin_xml_fijado_es_el_caso_del_corpus_real(self) -> None:
        self.repo.escribir(
            "sources/L.md", documento_markdown(cuerpo=CUERPO_ARTICULO)
        )
        self.repo.manifestar(
            [
                {
                    "id": "LEY_MD",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.md",
                    "tax_year": 2100,
                    "commit": "b" * 40,
                }
            ]
        )
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2026)])[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["motivo"], "sin_fuente_xml_fijada")
        self.assertEqual(salida["payload"]["source_id"], "LEY_MD")
        self.assertIn("sources/L.md#art-24", salida["evidence"])
        self.assertEqual(salida["payload"]["bloques"], 0)
        self.assertEqual(salida["payload"]["registros"], 0)

    def test_xml_fuera_del_corpus_no_se_abre(self) -> None:
        self.repo.escribir("sources/L.md", documento_markdown())
        self.repo.escribir("privado.xml", xml_boe(()))
        self.repo.manifestar(
            [
                {
                    "id": "LEY_MD",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.md",
                    "commit": "b" * 40,
                }
            ]
        )
        for ruta in ("privado.xml", "../privado.xml", "sources/../../etc/passwd"):
            salida = lg_inv_xml.run(
                self.repo.root, [evento(payload={"xml": ruta})]
            )[0]
            self.assertTrue(salida["review_required"], ruta)
            self.assertIn(
                "xml_fuera_del_corpus",
                [aviso["motivo"] for aviso in salida["payload"]["avisos"]],
                ruta,
            )

    def test_xml_fijado_ausente(self) -> None:
        self.repo.escribir("sources/L.md", documento_markdown())
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/no-existe.xml",
                    "commit": "a" * 40,
                    "sha256": "0" * 64,
                }
            ]
        )
        salida = lg_inv_xml.run(self.repo.root, [evento()])[0]
        self.assertTrue(salida["review_required"])
        self.assertIn(
            "xml_fijado_ausente",
            [aviso["motivo"] for aviso in salida["payload"]["avisos"]],
        )

    def test_xml_no_fijado_pero_legible(self) -> None:
        """Un XML de `sources/` fuera del `MANIFEST` se lee y se dice que no está fijado."""
        self.repo.escribir("sources/suelto.xml", XML_DOS_REDACCIONES)
        self.repo.escribir("sources/L.md", documento_markdown())
        self.repo.manifestar(
            [
                {
                    "id": "LEY_MD",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.md",
                    "commit": "b" * 40,
                }
            ]
        )
        salida = lg_inv_xml.run(
            self.repo.root,
            [evento(tax_year=2026, payload={"xml": "sources/suelto.xml"})],
        )[0]
        self.assertFalse(salida["payload"]["trazabilidad"]["fijada"])
        self.assertEqual(
            salida["payload"]["trazabilidad"]["local_path"], "sources/suelto.xml"
        )
        self.assertIn("sources/suelto.xml#art-24", salida["evidence"])
        self.assertEqual(salida["payload"]["version"]["id_norma"], "BOE-A-2015-0001")
        # El `.md` fijado no es la fuente: su commit no se presta al registro del XML suelto.
        self.assertIsNone(salida["source_commit"])

    def test_commit_invalido_es_null(self) -> None:
        self.repo.escribir("sources/L.xml", XML_DOS_REDACCIONES)
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.xml",
                    "commit": "abc",
                }
            ]
        )
        salida = lg_inv_xml.run(self.repo.root, [evento(tax_year=2026)])[0]
        self.assertIsNone(salida["source_commit"])
        self.assertFalse([item for item in salida["evidence"] if item.startswith("commit:")])

    def test_manifest_ausente_no_lanza(self) -> None:
        salida = lg_inv_xml.run(self.repo.root, [evento()])[0]
        self.assertTrue(salida["review_required"])
        self.assertIn(
            "boe_id_fuera_del_manifest",
            [aviso["motivo"] for aviso in salida["payload"]["avisos"]],
        )


class CorpusReal(unittest.TestCase):
    """El corpus fijado de Quod: solo Markdown, y el módulo lo dice en vez de suponer."""

    def test_el_manifest_real_no_fija_ningun_xml(self) -> None:
        manifest = json.loads((REAL_ROOT / "sources" / "MANIFEST.json").read_text(encoding="utf-8"))
        xml = [
            entrada["local_path"]
            for entrada in manifest["norms"]
            if str(entrada.get("local_path", "")).endswith(".xml")
        ]
        self.assertEqual(xml, [], "si eso cambia, el adaptador ya tiene de dónde leer")

    def test_lirpf_art_24_sin_xml_pide_revision(self) -> None:
        salida = lg_inv_xml.run(REAL_ROOT, [evento(boe_id=LIRPF, tax_year=2026)])[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["motivo"], "sin_fuente_xml_fijada")
        self.assertEqual(salida["payload"]["source_id"], LIRPF_ID)
        self.assertIn(
            "sources/lirpf_35_2006/2026/BOE-A-2006-20764.md#art-24", salida["evidence"]
        )
        self.assertEqual(salida["source_commit"], "688dc2066620c95c604b1d2673bcc8e1b8c5386b")
        self.assertEqual(salida["payload"]["seleccion"]["motivo"], "sin_documento_xml")

    def test_lirpf_art_24_en_markdown(self) -> None:
        salida = lg_inv_xml.run(
            REAL_ROOT, [evento(boe_id=LIRPF, tax_year=2026, payload={"modo": "markdown"})]
        )[0]
        markdown = salida["payload"]["markdown"]
        self.assertTrue(markdown["disponible"])
        self.assertEqual(markdown["publicacion"], "2006-11-29")
        self.assertEqual(markdown["vigencia_de_la_norma"], "2007-01-01")
        self.assertEqual(markdown["actualizacion"], "2027-01-01")
        self.assertEqual(markdown["precepto"]["key"], "art-24")
        self.assertIsInstance(markdown["precepto"]["linea"], int)
        self.assertRegex(markdown["precepto"]["huella"], r"^[0-9a-f]{64}$")
        self.assertGreater(markdown["preceptos_indizados"], 100)
        self.assertGreaterEqual(len(markdown["notas"]), 1)
        self.assertTrue(markdown["notas"][0]["fecha"])

    def test_lirpf_comparar_sin_xml_avisa(self) -> None:
        salida = lg_inv_xml.run(
            REAL_ROOT, [evento(boe_id=LIRPF, tax_year=2026, payload={"modo": "comparar"})]
        )[0]
        motivos = [aviso["motivo"] for aviso in salida["payload"]["avisos"]]
        self.assertIn("sin_fuente_xml_fijada", motivos)
        self.assertNotIn("comparacion", salida["payload"])


# --------------------------------------------------------- inventario/comparar


class InventarioYComparacion(unittest.TestCase):
    """El inventario por unidad y la tabla XML ↔ Markdown sobre el mismo texto."""

    def setUp(self) -> None:
        self.repo = RepoSintetico()
        self.repo.escribir("sources/L.xml", XML_DOS_REDACCIONES)
        self.repo.escribir("sources/L.md", MD_ACORDE)
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.xml",
                    "tax_year": 2026,
                    "commit": "a" * 40,
                },
                {
                    "id": "LEY_MD",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.md",
                    "tax_year": 2026,
                    "commit": "b" * 40,
                },
            ]
        )

    def tearDown(self) -> None:
        self.repo.limpiar()

    def test_inventario_una_por_unidad(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"modo": "inventario"})]
        )
        self.assertEqual(len(salida), 2)
        self.assertEqual([item["payload"]["unit_path"] for item in salida], [[], ["1"]])
        for item in salida:
            self.assertEqual(item["article"], "art-24")
            self.assertEqual(item["payload"]["source_id"], "LEY_XML")
            self.assertEqual(item["payload"]["bloque"]["id"], "a24")

    def test_comparacion_campos_y_coincidencias(self) -> None:
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"modo": "comparar"})]
        )[0]
        comparacion = salida["payload"]["comparacion"]
        campos = {fila["campo"]: fila for fila in comparacion["filas"]}
        self.assertEqual(set(campos), set(lg_inv_xml.CAMPOS_COMPARADOS))
        self.assertTrue(campos["identificador"]["coincide"])
        self.assertTrue(campos["publicacion"]["coincide"])
        self.assertTrue(campos["precepto"]["coincide"])
        self.assertEqual(campos["fecha_de_la_redaccion"]["disponible_en"], ["xml"])
        self.assertFalse(campos["fecha_de_la_redaccion"]["comparable"])
        self.assertIsNone(campos["fecha_de_la_redaccion"]["coincide"])
        self.assertIn("apartados", campos["inventario_de_unidades"]["motivo"])
        resumen = comparacion["resumen"]
        self.assertEqual(resumen["campos"], len(lg_inv_xml.CAMPOS_COMPARADOS))
        self.assertGreater(resumen["solo_xml"], 0)
        self.assertGreater(resumen["en_ambos"], 0)
        self.assertEqual(resumen["divergen"], [])

    def test_comparacion_detecta_divergencia_de_fechas(self) -> None:
        self.repo.escribir(
            "sources/L.md",
            documento_markdown(
                publicacion="2015-11-30", vigencia="2016-01-01", cuerpo=CUERPO_ARTICULO
            ),
        )
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.xml",
                    "commit": "a" * 40,
                },
                {
                    "id": "LEY_MD",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.md",
                    "commit": "b" * 40,
                },
            ]
        )
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"modo": "comparar"})]
        )[0]
        resumen = salida["payload"]["comparacion"]["resumen"]
        self.assertIn("publicacion", resumen["divergen"])

    def test_markdown_sin_xml_fijado(self) -> None:
        self.repo.escribir("sources/M.md", documento_markdown(cuerpo=CUERPO_ARTICULO))
        self.repo.manifestar(
            [
                {
                    "id": "LEY_MD",
                    "boe_id": "BOE-A-2099-0009",
                    "local_path": "sources/M.md",
                    "commit": "b" * 40,
                }
            ]
        )
        salida = lg_inv_xml.run(
            self.repo.root,
            [evento(boe_id="BOE-A-2099-0009", tax_year=2026, payload={"modo": "markdown"})],
        )[0]
        self.assertTrue(salida["review_required"])
        self.assertEqual(salida["payload"]["markdown"]["precepto"]["key"], "art-24")
        self.assertIsNone(salida["payload"]["version"])

    def test_comparar_sin_markdown(self) -> None:
        self.repo.manifestar(
            [
                {
                    "id": "LEY_XML",
                    "boe_id": "BOE-A-2099-0001",
                    "local_path": "sources/L.xml",
                    "commit": "a" * 40,
                }
            ]
        )
        salida = lg_inv_xml.run(
            self.repo.root, [evento(tax_year=2026, payload={"modo": "comparar"})]
        )[0]
        motivos = [aviso["motivo"] for aviso in salida["payload"]["avisos"]]
        self.assertIn("sin_fuente_markdown_fijada", motivos)
        self.assertNotIn("comparacion", salida["payload"])


# -------------------------------------------------------------------------- CLI


class Cli(unittest.TestCase):
    """La CLI imprime eventos del contrato y sus códigos de salida son los documentados."""

    SCRIPT = str(REAL_ROOT / "scripts" / "lg_inv_xml.py")

    def _run(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, self.SCRIPT, *args],
            capture_output=True,
            text=True,
            timeout=120,
        )

    def test_cases(self) -> None:
        resultado = self._run("--cases")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        payload = json.loads(resultado.stdout)
        self.assertEqual(payload["kind"], "inv_xml")
        self.assertGreaterEqual(len(payload["casos"]), 5)

    def test_event_y_check(self) -> None:
        consulta = json.dumps(evento(boe_id=LIRPF, tax_year=2026))
        resultado = self._run("--event", consulta, "--check")
        self.assertEqual(resultado.returncode, 1)
        salida = json.loads(resultado.stdout)
        self.assertEqual(salida[0]["kind"], "inv_xml")
        self.assertTrue(salida[0]["review_required"])

    def test_sin_check_sale_cero(self) -> None:
        consulta = json.dumps(evento(boe_id=LIRPF, tax_year=2026))
        resultado = self._run("--event", consulta)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)

    def test_eventos_por_stdin(self) -> None:
        consulta = json.dumps({"events": [evento(boe_id=LIRPF, tax_year=2026)]})
        resultado = subprocess.run(
            [sys.executable, self.SCRIPT, "--events", "-", "--pretty"],
            input=consulta,
            capture_output=True,
            text=True,
            timeout=120,
        )
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertTrue(json.loads(resultado.stdout))
        self.assertIn("\n  {", resultado.stdout)

    def test_json_ilegible_sale_dos(self) -> None:
        resultado = self._run("--event", "{no es json")
        self.assertEqual(resultado.returncode, 2)

    def test_sin_argumentos_sale_dos(self) -> None:
        self.assertEqual(self._run().returncode, 2)


if __name__ == "__main__":
    unittest.main()
