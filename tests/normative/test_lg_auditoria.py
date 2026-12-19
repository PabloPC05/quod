"""Tests de `scripts/lg_auditoria.py` (auditoría de divergencias fuente ↔ Catala, línea LG19).

Se ejecutan sin red, sin Catala y sin tocar el repositorio: cada caso construye un repo mínimo de
mentira (`sources/MANIFEST.json`, una fuente fijada y un módulo) sobre el que se puede cambiar el
derecho o el código sin alterar `sources/` ni `src/`.

Lo que estos tests fijan:

1. **Contrato de la línea.** `run(root, events)` devuelve la misma lista que recibe, con eventos de
   ocho claves exactas y `null` donde no hay dato.
2. **Un error es una contradicción demostrada.** El operador del código que contradice el
   cuantificador del precepto, el tipo de un tramo que no está en la tabla y la tabla que no casa
   con la escala salen como `error`, con las dos evidencias (`ruta:línea`) delante.
3. **Un indicio no se disfraza de error.** Un importe que el módulo no escribe, una edad o un
   porcentaje que no casan en un artículo con varios supuestos, un plazo o una excepción sin
   modelar y un producto encadenado sobre `money` salen como `indicio` y piden revisión, no
   acusación.
4. **Las guardas que evitan el falso positivo.** El cuantificador de un importe no se hereda por el
   siguiente número de la frase; «durante al menos tres años» es un plazo y no una edad; las notas
   `<small>` de consolidación no son hechos del precepto; «Artículo 10 ter» no es el artículo 10;
   «exceda en un 10 por ciento» y `110%` son el mismo hecho; y «superior a 65 años» con `>= 65` es
   la convención del ADR 002.
5. **Cobertura por apartado.** Cada módulo deja un evento `cobertura` con el estado de cada
   apartado del precepto.
6. **Mutaciones.** Sobre un repo limpio (sin hallazgos) se aplica un defecto del vocabulario de
   `scripts/mutation_test.py` —`comparador`, `tasa`, `umbral`— y el auditor tiene que verlo; si el
   defecto no se ve, el hueco es del auditor.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import lg_auditoria  # noqa: E402

COMMIT = "c" * 40
BOE_LIRPF = "BOE-A-2006-20764"

CABECERA = """---
title: "Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas"
identifier: "BOE-A-2006-20764"
publication_date: "2006-11-29"
last_updated: "2026-11-25"
status: "in_force"
---

# Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas

##### PREÁMBULO

Texto del preámbulo que no pertenece a ningún precepto.
"""

ARTICULO_58 = """
###### Artículo 58. Mínimo por descendientes.

1\\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con
discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no supere los
8.000 euros de rentas anuales, excluidas las exentas, de:

2.400 euros anuales por el primero.

2\\. Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado 1
anterior se aumentará en 2.800 euros anuales, salvo que el descendiente no conviva con el
contribuyente.

> <small>Se modifica, con efectos desde el 1 de enero de 2027, por el art. 2.1 del Real
> Decreto-ley 9/2026, de 30 de septiembre.</small>
"""

ARTICULO_63 = """
###### Artículo 63. Escala general del impuesto.

1\\. La parte de la base liquidable general comprendida entre 0 y 12.450 euros tributará al 9,5 por
100; la comprendida entre 12.450 y 20.200 euros, al 12 por 100; y la que exceda de 20.200 euros, al
15 por 100.
"""

ARTICULO_60 = """
###### Artículo 60. Mínimo por discapacidad.

1\\. El mínimo por discapacidad del contribuyente será de 3.000 euros anuales cuando sea una persona
con discapacidad y 9.000 euros anuales cuando acredite un grado de discapacidad igual o superior al
65 por ciento.
"""

ARTICULO_10 = """
###### Artículo 10. Base imponible general.

1\\. La base imponible general será de 4.000 euros en el supuesto general.
"""

ARTICULO_10_TER = """
###### Artículo 10 ter. Base imponible en el supuesto especial.

1\\. En el supuesto especial la base imponible general será de 7.500 euros.
"""

MODULO_58 = """> Module Demo_descendants

# Ley 35/2006 (LIRPF) — Artículo 58. Mínimo por descendientes

###### Artículo 58. Mínimo por descendientes.

1\\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con
discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no supere los
8.000 euros de rentas anuales, excluidas las exentas, de:

2.400 euros anuales por el primero.

```catala-metadata
declaration scope DemoDescendants:
  input non_exempt_annual_income content money
  input descendant_age content integer
  output descendants_allowance content money
```

```catala
scope DemoDescendants:
  label first_descendant_allowance_art_58_1
  definition descendants_allowance
  under condition non_exempt_annual_income <= $8,000 and descendant_age < 25
  consequence equals $2,400

  label over_income_art_58_1
  exception first_descendant_allowance_art_58_1
  definition descendants_allowance
  under condition non_exempt_annual_income > $8,000
  consequence equals $0

  # Art. 58.2: «menor de tres años» y el aumento de 2.800 euros, salvo que no conviva.
  label under_three_increase_art_58_2
  definition under_three_increases equals $2,800

  label no_cohabitation_art_58_2
  exception under_three_increase_art_58_2
  definition under_three_increases
  under condition descendant_age < 3 and not cohabits_with_taxpayer
  consequence equals $0
```
"""

ARTICULO_ESCALA = """
###### Artículo 63. Escala general del impuesto.

1\\. La escala general del impuesto es la siguiente:

| Base liquidable hasta euros | Cuota íntegra euros | Resto base liquidable hasta euros | Tipo aplicable porcentaje |
| ---: | ---: | ---: | ---: |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
"""

MODULO_63 = """> Module Demo_scale

# Ley 35/2006 (LIRPF) — Artículo 63. Escala general

```catala
scope DemoScale:
  definition scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]
```
"""


class Fixture:
    """Repo mínimo de mentira con un módulo y una fuente fijada."""

    def __init__(self, raiz: Path) -> None:
        self.raiz = raiz
        self.fuente = raiz / "sources" / "lirpf_35_2006" / "2026" / f"{BOE_LIRPF}.md"

    def escribir(self, ruta: str, contenido: str) -> Path:
        destino = self.raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(contenido, encoding="utf-8")
        return destino

    def manifiesto(self, normas: list[dict] | None = None) -> None:
        datos = {
            "source_repo": "https://github.com/legalize-dev/legalize-es",
            "pinned_commit": COMMIT,
            "norms": normas
            or [
                {
                    "id": "LIRPF_35_2006",
                    "boe_id": BOE_LIRPF,
                    "tax_year": 2026,
                    "local_path": f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md",
                    "commit": COMMIT,
                }
            ],
        }
        self.escribir("sources/MANIFEST.json", json.dumps(datos, ensure_ascii=False))

    def fuente_lirpf(self, *articulos: str) -> None:
        self.escribir(
            f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md", CABECERA + "".join(articulos)
        )

    def modulo(self, contenido: str, ruta: str = "src/lirpf/2026/demo.catala_en.md") -> None:
        self.escribir(ruta, contenido)

    def auditar(self) -> list[dict]:
        return lg_auditoria.auditar(self.raiz)


class BaseAuditoria(unittest.TestCase):
    def setUp(self) -> None:
        self._temporal = tempfile.TemporaryDirectory()
        self.fixture = Fixture(Path(self._temporal.name))
        self.fixture.manifiesto()

    def tearDown(self) -> None:
        self._temporal.cleanup()

    # -- utilidades ------------------------------------------------------
    def clases(self, eventos: list[dict], severidad: str | None = None) -> list[str]:
        return [
            evento["payload"].get("clase")
            for evento in eventos
            if evento["payload"].get("tipo") == "hallazgo"
            and (severidad is None or evento["payload"].get("severidad") == severidad)
        ]

    def hallazgo(self, eventos: list[dict], clase: str) -> dict:
        encontrados = [
            evento for evento in eventos
            if evento["payload"].get("tipo") == "hallazgo"
            and evento["payload"].get("clase") == clase
        ]
        self.assertTrue(encontrados, f"no hay ningún hallazgo {clase}: {self.clases(eventos)}")
        return encontrados[0]

    def sin_hallazgos(self, eventos: list[dict], clases: tuple[str, ...] = ()) -> None:
        prohibidas = set(clases) or {
            clase
            for clase in lg_auditoria.CLASES
            if clase not in {"cobertura", "resumen", "articulo_sin_codigo"}
        }
        vistas = set(self.clases(eventos)) & prohibidas
        self.assertEqual(vistas, set(), f"hallazgos inesperados: {sorted(vistas)}")


class TestContrato(BaseAuditoria):
    def test_run_devuelve_la_misma_lista_y_anade_eventos(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        events: list[dict] = []
        devueltos = lg_auditoria.run(self.fixture.raiz, events)
        self.assertIs(devueltos, events)
        self.assertTrue(events)

    def test_cada_evento_tiene_las_ocho_claves_del_contrato(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58, ARTICULO_63)
        self.fixture.modulo(MODULO_58)
        self.fixture.modulo(MODULO_63, "src/lirpf/2026/escala.catala_en.md")
        for evento in self.fixture.auditar():
            self.assertEqual(
                set(evento),
                {
                    "kind",
                    "boe_id",
                    "article",
                    "tax_year",
                    "source_commit",
                    "evidence",
                    "review_required",
                    "payload",
                },
            )
            self.assertEqual(evento["kind"], "auditoria")
            self.assertIsInstance(evento["payload"], dict)
            self.assertIsInstance(evento["evidence"], list)
            self.assertIsInstance(evento["review_required"], bool)
            self.assertTrue(all(isinstance(x, str) for x in evento["evidence"]))
            if evento["tax_year"] is not None:
                self.assertIsInstance(evento["tax_year"], int)

    def test_los_hallazgos_llevan_el_boe_id_y_el_commit_de_la_fuente(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58.replace("<= $8,000", "< $8,000"))
        evento = self.hallazgo(self.fixture.auditar(), "limite_inclusivo_contradicho")
        self.assertEqual(evento["boe_id"], BOE_LIRPF)
        self.assertEqual(evento["source_commit"], COMMIT)
        self.assertEqual(evento["tax_year"], 2026)
        self.assertEqual(evento["article"], "58")

    def test_sin_manifiesto_los_datos_que_faltan_son_null(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        (self.fixture.raiz / "sources" / "MANIFEST.json").unlink()
        eventos = self.fixture.auditar()
        self.assertTrue(eventos)
        for evento in eventos:
            self.assertIsNone(evento["boe_id"])
            self.assertIsNone(evento["source_commit"])
            self.assertIsNone(evento["tax_year"])
            self.assertIsNone(evento["article"])

    def test_la_evidencia_lleva_fichero_y_linea_de_las_dos_partes(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58.replace("<= $8,000", "< $8,000"))
        evento = self.hallazgo(self.fixture.auditar(), "limite_inclusivo_contradicho")
        self.assertTrue(any(e.startswith(f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md:") for e in evento["evidence"]))
        self.assertTrue(any(e.startswith("src/lirpf/2026/demo.catala_en.md:") for e in evento["evidence"]))

    def test_es_determinista(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58, ARTICULO_63)
        self.fixture.modulo(MODULO_58.replace("<= $8,000", "< $8,000"))
        uno = json.dumps(self.fixture.auditar(), ensure_ascii=False, sort_keys=True)
        dos = json.dumps(self.fixture.auditar(), ensure_ascii=False, sort_keys=True)
        self.assertEqual(uno, dos)

    def test_los_tests_del_repositorio_no_se_auditan(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58, "src/lirpf/tests/test_demo.catala_en.md")
        eventos = self.fixture.auditar()
        self.assertEqual(self.clases(eventos), [])


class TestReposo(BaseAuditoria):
    """Un módulo que copia el precepto y lo modela no produce hallazgos."""

    def test_modulo_conciliado(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        eventos = self.fixture.auditar()
        self.sin_hallazgos(eventos, ("limite_inclusivo_contradicho", "limite_sin_modelar"))
        self.assertEqual(self.clases(eventos, "error"), [])

    def test_la_cobertura_cuenta_los_apartados_del_precepto(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        eventos = self.fixture.auditar()
        coberturas = [e for e in eventos if e["payload"].get("tipo") == "cobertura"]
        self.assertEqual(len(coberturas), 1)
        apartados = coberturas[0]["payload"]["apartados"]
        self.assertTrue(apartados)
        claves = {apartado["apartado"] for apartado in apartados}
        self.assertIn("1", claves)
        self.assertIn("2", claves)
        for apartado in apartados:
            self.assertIn(apartado["estado"], {"conciliado", "parcial", "sin_respaldo", "sin_hechos"})
            self.assertLessEqual(apartado["conciliados"], apartado["hechos"])


class TestLimitesInclusivos(BaseAuditoria):
    def test_inclusivo_del_boe_con_operador_estricto_es_error(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58.replace("<= $8,000", "< $8,000"))
        evento = self.hallazgo(self.fixture.auditar(), "limite_inclusivo_contradicho")
        self.assertEqual(evento["payload"]["severidad"], "error")
        self.assertTrue(evento["review_required"])
        self.assertEqual(evento["payload"]["valores"]["fuente"], "<= 8000")
        self.assertEqual(evento["payload"]["valores"]["catala"], "< 8000")

    def test_la_lectura_negada_es_compatible(self) -> None:
        # `> $8,000` como condición de exclusión y `<= $8,000` como condición de inclusión son la
        # misma frontera: el módulo puede escribir cualquiera de las dos.
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        eventos = self.fixture.auditar()
        self.assertNotIn("limite_inclusivo_contradicho", self.clases(eventos))

    def test_exclusivo_del_boe_con_operador_inclusivo_es_error(self) -> None:
        self.fixture.fuente_lirpf(
            """
###### Artículo 58. Mínimo por descendientes.

1\\. El mínimo por descendientes será de 2.400 euros anuales cuando el descendiente tenga rentas
anuales superiores a 8.000 euros.
"""
        )
        self.fixture.modulo(
            """> Module Demo_descendants

# Ley 35/2006 (LIRPF) — Artículo 58

```catala
scope DemoDescendants:
  label allowance_art_58
  definition descendants_allowance
  under condition non_exempt_annual_income >= $8,000
  consequence equals $2,400
```
"""
        )
        evento = self.hallazgo(self.fixture.auditar(), "limite_inclusivo_contradicho")
        self.assertEqual(evento["payload"]["valores"]["fuente"], "> 8000")
        self.assertEqual(evento["payload"]["valores"]["catala"], ">= 8000")

    def test_un_importe_sin_cuantificador_no_se_juzga(self) -> None:
        # «2.400 euros anuales» no es un límite: el «superiores a 8.000» anterior califica al 8.000.
        self.fixture.fuente_lirpf(ARTICULO_58)
        hechos = lg_auditoria.hechos_de_articulo(
            lg_auditoria.indexar_fuente(
                lg_auditoria.NormaFuente(
                    id="LIRPF_35_2006",
                    boe_id=BOE_LIRPF,
                    tax_year=2026,
                    local_path=f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md",
                    commit=COMMIT,
                ),
                self.fixture.raiz,
            )["art-58"]
        )
        importes = {h.valor: h.cuantificador for h in hechos if h.clase == "importe"}
        self.assertEqual(importes.get(lg_auditoria.Decimal(8000)), "le")
        self.assertIsNone(importes.get(lg_auditoria.Decimal(2400)))
        self.assertIsNone(importes.get(lg_auditoria.Decimal(2800)))

    def test_el_mismo_importe_con_dos_cuantificadores_no_se_juzga(self) -> None:
        ambigua = ARTICULO_58 + """
###### Artículo 59. Supuesto con el mismo importe y otro cuantificador.

1\\. El mínimo será de 8.000 euros cuando la renta del contribuyente sea superior a 8.000 euros.
"""
        self.fixture.fuente_lirpf(ambigua)
        self.fixture.modulo(
            MODULO_58.replace("<= $8,000", "< $8,000")
            + "\n###### Artículo 59. Supuesto con el mismo importe y otro cuantificador.\n"
        )
        self.assertNotIn("limite_inclusivo_contradicho", self.clases(self.fixture.auditar()))


class TestImportesYTasas(BaseAuditoria):
    def test_importe_no_modelado(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58.replace("$2,400", "$2,500"))
        evento = self.hallazgo(self.fixture.auditar(), "importe_no_modelado")
        self.assertEqual(evento["payload"]["valores"]["fuente"], "2400")
        self.assertEqual(evento["payload"]["severidad"], "indicio")

    def test_importe_sin_respaldo_es_un_hallazgo_por_modulo(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58.replace("$2,400", "$2,500"))
        eventos = self.fixture.auditar()
        sin_respaldo = [e for e in eventos if e["payload"].get("clase") == "importe_sin_respaldo"]
        self.assertEqual(len(sin_respaldo), 1)
        self.assertIn("2500", sin_respaldo[0]["payload"]["valores"]["catala"])

    def test_los_importes_triviales_del_codigo_no_son_cuantias(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(
            MODULO_58.replace("consequence equals $2,400", "consequence equals $1.00 * (decimal of $2,400.00)")
        )
        self.assertNotIn("importe_sin_respaldo", self.clases(self.fixture.auditar()))

    def test_porcentaje_divergente_es_indicio_con_las_dos_evidencias(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_60)
        self.fixture.modulo(
            """> Module Demo_disability

# Ley 35/2006 (LIRPF) — Artículo 60

```catala
scope DemoDisability:
  definition disability_minimum equals $3,000.00 * 70%
```
"""
        )
        evento = self.hallazgo(self.fixture.auditar(), "porcentaje_divergente")
        self.assertEqual(evento["payload"]["severidad"], "indicio")
        self.assertEqual(evento["payload"]["valores"]["fuente"], "65")
        self.assertEqual(len(evento["evidence"]), 2)

    def test_la_referencia_del_cien_por_cien_es_el_mismo_hecho(self) -> None:
        self.fixture.fuente_lirpf(
            """
###### Artículo 103. Clases de prorrata.

1\\. La prorrata especial será aplicable cuando el montante de las cuotas deducibles exceda en un
10 por ciento o más del que resultaría por aplicación de la prorrata especial.
"""
        )
        self.fixture.modulo(
            """> Module Demo_prorrata

# Ley 37/1992 (LIVA) — Artículo 103

```catala
scope DemoProrrata:
  definition general_exceeds_special equals
    general_total > special_total
      and (decimal of general_total) >= (decimal of special_total) * 110%
```
"""
        )
        eventos = self.fixture.auditar()
        self.assertNotIn("porcentaje_divergente", self.clases(eventos))

    def test_escala_divergente_cuando_el_tipo_del_tramo_no_casa(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_ESCALA)
        self.fixture.modulo(MODULO_63.replace("applicable_rate: 15%", "applicable_rate: 16%"))
        evento = self.hallazgo(self.fixture.auditar(), "escala_divergente")
        self.assertEqual(evento["payload"]["severidad"], "error")
        self.assertEqual(evento["payload"]["valores"]["fuente"], "15")
        self.assertEqual(evento["payload"]["valores"]["catala"], "16")

    def test_escala_conciliada_no_produce_hallazgo(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_ESCALA)
        self.fixture.modulo(MODULO_63)
        eventos = self.fixture.auditar()
        self.assertNotIn("escala_divergente", self.clases(eventos))
        self.assertNotIn("tasa_sin_respaldo", self.clases(eventos))

    def test_escala_con_otro_numero_de_tramos_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_ESCALA)
        self.fixture.modulo(
            MODULO_63.replace(
                "    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Absent -- applicable_rate: 15% }\n",
                "",
            )
        )
        evento = self.hallazgo(self.fixture.auditar(), "escala_tramos_distintos")
        self.assertEqual(evento["payload"]["severidad"], "indicio")
        self.assertEqual(evento["payload"]["valores"]["unidad"], "tramos")

    def test_tasa_de_un_tramo_que_no_esta_en_el_boe_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_ESCALA)
        self.fixture.modulo(
            MODULO_63.replace(
                "-- applicable_rate: 15% }",
                "-- applicable_rate: 40% }",
            )
        )
        evento = self.hallazgo(self.fixture.auditar(), "tasa_sin_respaldo")
        self.assertEqual(evento["payload"]["severidad"], "indicio")
        self.assertIn("40", evento["payload"]["valores"]["catala"])


class TestEdades(BaseAuditoria):
    def test_la_convencion_del_adr_002_no_se_denuncia(self) -> None:
        self.fixture.fuente_lirpf(
            """
###### Artículo 57. Mínimo del contribuyente.

1\\. El mínimo del contribuyente será de 5.550 euros anuales.

2\\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150
euros anuales.
"""
        )
        self.fixture.modulo(
            """> Module Demo_age

# Ley 35/2006 (LIRPF) — Artículo 57

```catala
scope DemoAge:
  definition taxpayer_personal_allowance equals $5,550.00

  label over_65_increase_art_57_2
  definition taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,550.00 + $1,150.00
```
"""
        )
        eventos = self.fixture.auditar()
        self.assertNotIn("edad_lectura_estricta", self.clases(eventos))
        self.assertNotIn("umbral_edad_contradicho", self.clases(eventos))

    def test_la_lectura_estricta_de_una_edad_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(
            """
###### Artículo 57. Mínimo del contribuyente.

1\\. El mínimo del contribuyente será de 5.550 euros anuales.

2\\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150
euros anuales.
"""
        )
        self.fixture.modulo(
            """> Module Demo_age

# Ley 35/2006 (LIRPF) — Artículo 57

```catala
scope DemoAge:
  definition taxpayer_personal_allowance equals $5,550.00

  label over_65_increase_art_57_2
  definition taxpayer_personal_allowance
  under condition taxpayer_age > 65
  consequence equals $5,550.00 + $1,150.00
```
"""
        )
        evento = self.hallazgo(self.fixture.auditar(), "edad_lectura_estricta")
        self.assertEqual(evento["payload"]["severidad"], "indicio")

    def test_un_plazo_de_permanencia_no_es_una_edad(self) -> None:
        self.fixture.fuente_lirpf(
            """
###### Artículo 68. Deducción por alquiler.

1\\. El inmueble deberá haber estado arrendado durante al menos tres años y la deducción será de
1.000 euros.
"""
        )
        self.fixture.modulo(
            """> Module Demo_lease

# Ley 35/2006 (LIRPF) — Artículo 68

```catala
scope DemoLease:
  definition deduction amounts equals $1,000.00
```
"""
        )
        eventos = self.fixture.auditar()
        self.assertNotIn("edad_no_modelada", self.clases(eventos))
        self.assertNotIn("edad_divergente", self.clases(eventos))


class TestFechasYNotas(BaseAuditoria):
    def test_las_notas_de_consolidacion_no_son_hechos(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        hechos = lg_auditoria.hechos_de_articulo(
            lg_auditoria.indexar_fuente(
                lg_auditoria.NormaFuente(
                    id="LIRPF_35_2006",
                    boe_id=BOE_LIRPF,
                    tax_year=2026,
                    local_path=f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md",
                    commit=COMMIT,
                ),
                self.fixture.raiz,
            )["art-58"]
        )
        self.assertEqual([h for h in hechos if h.clase == "fecha"], [])

    def test_una_fecha_del_codigo_sin_respaldo_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(
            MODULO_58.replace(
                "consequence equals $2,400",
                "consequence equals $2,400\n\n  definition accrual_date equals |2026-01-01|",
            )
        )
        evento = self.hallazgo(self.fixture.auditar(), "fecha_sin_respaldo")
        self.assertEqual(evento["payload"]["severidad"], "indicio")


class TestArticulos(BaseAuditoria):
    def test_el_ordinal_del_articulo_forma_parte_de_la_clave(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_10, ARTICULO_10_TER)
        self.fixture.modulo(
            """> Module Demo_base

# Ley 35/2006 (LIRPF) — Artículo 10

```catala
scope DemoBase:
  definition general_tax_base equals $4,000.00
```
"""
        )
        eventos = self.fixture.auditar()
        self.assertEqual(self.clases(eventos, "error"), [])
        # 7.500 euros es del art. 10 ter y no puede aparecer como importe del art. 10.
        for evento in eventos:
            if evento["payload"].get("tipo") == "hallazgo":
                self.assertNotIn("7500", json.dumps(evento["payload"]["valores"]))

    def test_un_articulo_declarado_sin_codigo_es_info(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58, ARTICULO_60)
        self.fixture.modulo(
            """> Module Demo_partial

# Ley 35/2006 (LIRPF) — Artículo 58

```catala
scope DemoPart:
  definition allowance equals $2,400.00
```

###### Artículo 60. Mínimo por discapacidad.

1\\. El mínimo por discapacidad del contribuyente será de 3.000 euros anuales.
"""
        )
        eventos = self.fixture.auditar()
        info = self.hallazgo(eventos, "articulo_sin_codigo")
        self.assertEqual(info["payload"]["severidad"], "info")
        self.assertFalse(info["review_required"])
        self.assertEqual(info["article"], "60")

    def test_una_cita_sin_fuente_fijada_no_rompe(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(
            """> Module Demo_other

# Ley 1/1999 — Artículo 4

```catala
scope DemoOther:
  definition amount equals $1,000.00
```
"""
        )
        eventos = self.fixture.auditar()
        info = self.hallazgo(eventos, "cita_sin_fuente")
        self.assertIsNone(info["boe_id"])
        self.assertFalse(info["review_required"])

    def test_la_instantanea_pre2027_rige_el_precepto(self) -> None:
        self.fixture.manifiesto(
            [
                {
                    "id": "LIRPF_35_2006",
                    "boe_id": BOE_LIRPF,
                    "tax_year": 2026,
                    "local_path": f"sources/lirpf_35_2006/2026/{BOE_LIRPF}.md",
                    "commit": COMMIT,
                },
                {
                    "id": "LIRPF_35_2006_PRE2027_A",
                    "boe_id": BOE_LIRPF,
                    "tax_year": 2026,
                    "local_path": "sources/lirpf_35_2006/2026/pre2027/anticipada.md",
                    "commit": COMMIT,
                    "snapshot_of": "LIRPF_35_2006",
                    "use_for": ["LIRPF art. 24"],
                },
            ]
        )
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.escribir(
            "sources/lirpf_35_2006/2026/pre2027/anticipada.md",
            """
###### Artículo 24. Base liquidable del ahorro.

1\\. El tipo de gravamen será del 5 por ciento en el ejercicio.
""",
        )
        self.fixture.modulo(
            """> Module Demo_savings

# Ley 35/2006 (LIRPF) — Artículo 24

```catala
scope DemoSavings:
  definition savings_rate equals 5%
```
"""
        )
        eventos = self.fixture.auditar()
        self.assertEqual(self.clases(eventos, "error"), [])
        self.assertNotIn("porcentaje_divergente", self.clases(eventos))


class TestPlazosYExcepciones(BaseAuditoria):
    def test_un_plazo_sin_modelar_en_un_apartado_modelado_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(
            """
###### Artículo 70. Plazo del régimen.

1\\. El régimen se aplicará durante los cinco períodos impositivos siguientes y la deducción será
de 2.000 euros.
"""
        )
        self.fixture.modulo(
            """> Module Demo_term

# Ley 35/2006 (LIRPF) — Artículo 70

```catala
scope DemoTerm:
  definition deduction equals $2,000.00
```
"""
        )
        evento = self.hallazgo(self.fixture.auditar(), "plazo_no_modelado")
        self.assertEqual(evento["payload"]["valores"]["fuente"], "5 perÍodos impositivos".replace("Í", "í"))

    def test_una_excepcion_del_boe_sin_label_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        # Sin ningún `exception` en el módulo: el «salvo» del apartado 2 y la exclusión del 1 se
        # quedan sin etiqueta.
        self.fixture.modulo(
            MODULO_58.replace(
                "  label over_income_art_58_1\n  exception first_descendant_allowance_art_58_1\n", ""
            ).replace(
                "  label no_cohabitation_art_58_2\n  exception under_three_increase_art_58_2\n", ""
            )
        )
        eventos = self.fixture.auditar()
        self.assertIn("excepcion_no_modelada", self.clases(eventos))

    def test_una_excepcion_modelada_no_produce_hallazgo(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        eventos = self.fixture.auditar()
        self.assertNotIn("excepcion_no_modelada", self.clases(eventos))


class TestRedondeos(BaseAuditoria):
    def test_dos_productos_de_nivel_superior_sobre_money_es_indicio(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(
            MODULO_58.replace(
                "consequence equals $2,400",
                "consequence equals $2,400.00 * cohabitation_share * 85%",
            )
        )
        evento = self.hallazgo(self.fixture.auditar(), "redondeo_encadenado")
        self.assertEqual(evento["payload"]["severidad"], "indicio")

    def test_la_conversion_unica_en_decimal_no_es_redondeo_doble(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(
            MODULO_58.replace(
                "consequence equals $2,400",
                "consequence equals $1.00 * ((decimal of $2,400.00) * 85%)",
            )
        )
        eventos = self.fixture.auditar()
        self.assertNotIn("redondeo_encadenado", self.clases(eventos))


class TestMutaciones(BaseAuditoria):
    """Mutaciones del vocabulario de `scripts/mutation_test.py` sobre un repo limpio.

    La línea base se mide primero: si el módulo sin mutar ya produce un error, la tanda no
    demuestra nada y el test falla antes de mutar.
    """

    MUTACIONES = (
        # (nombre del operador, texto original, texto mutado, clase que tiene que aparecer)
        (
            "comparador",
            "non_exempt_annual_income <= $8,000",
            "non_exempt_annual_income < $8,000",
            "limite_inclusivo_contradicho",
        ),
        (
            "umbral",
            "consequence equals $2,400",
            "consequence equals $2,401",
            "importe_no_modelado",
        ),
        ("tasa", "applicable_rate: 12%", "applicable_rate: 13%", "escala_divergente"),
    )

    def test_la_linea_base_esta_limpia(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58, ARTICULO_ESCALA)
        self.fixture.modulo(MODULO_58)
        self.fixture.modulo(MODULO_63, "src/lirpf/2026/escala.catala_en.md")
        self.assertEqual(self.clases(self.fixture.auditar(), "error"), [])

    def test_cada_mutacion_se_detecta(self) -> None:
        for operador, original, mutado, clase in self.MUTACIONES:
            with self.subTest(operador=operador):
                self.setUp()
                try:
                    self.fixture.fuente_lirpf(ARTICULO_58, ARTICULO_ESCALA)
                    self.fixture.modulo(MODULO_58)
                    self.fixture.modulo(MODULO_63, "src/lirpf/2026/escala.catala_en.md")
                    self.assertEqual(self.clases(self.fixture.auditar(), "error"), [])
                    (self.fixture.raiz / "src/lirpf/2026/demo.catala_en.md").write_text(
                        MODULO_58.replace(original, mutado), encoding="utf-8"
                    )
                    (self.fixture.raiz / "src/lirpf/2026/escala.catala_en.md").write_text(
                        MODULO_63.replace(original, mutado), encoding="utf-8"
                    )
                    eventos = self.fixture.auditar()
                    self.assertIn(clase, self.clases(eventos), self.clases(eventos))
                finally:
                    self.tearDown()


class TestCli(BaseAuditoria):
    def preparar(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58.replace("<= $8,000", "< $8,000"))

    def test_json_es_una_lista_de_eventos(self) -> None:
        self.preparar()
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            codigo = lg_auditoria.main(["--root", str(self.fixture.raiz), "--json"])
        self.assertEqual(codigo, 1)
        eventos = json.loads(buffer.getvalue())
        self.assertIsInstance(eventos, list)
        self.assertTrue(any(e["payload"].get("clase") == "limite_inclusivo_contradicho" for e in eventos))

    def test_fail_on_indicio_cambia_el_codigo_de_salida(self) -> None:
        self.preparar()
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            codigo_error = lg_auditoria.main(
                ["--root", str(self.fixture.raiz), "--json", "--fail-on", "error"]
            )
        with redirect_stdout(io.StringIO()):
            codigo_none = lg_auditoria.main(
                ["--root", str(self.fixture.raiz), "--json", "--fail-on", "none"]
            )
        self.assertEqual(codigo_error, 1)
        self.assertEqual(codigo_none, 0)

    def test_un_modulo_limpio_sale_en_cero(self) -> None:
        self.fixture.fuente_lirpf(ARTICULO_58)
        self.fixture.modulo(MODULO_58)
        import io
        from contextlib import redirect_stdout

        with redirect_stdout(io.StringIO()):
            codigo = lg_auditoria.main(["--root", str(self.fixture.raiz), "--json"])
        self.assertEqual(codigo, 0)

    def test_una_raiz_inexistente_sale_en_dos(self) -> None:
        import io
        from contextlib import redirect_stderr

        with redirect_stderr(io.StringIO()):
            codigo = lg_auditoria.main(["--root", str(self.fixture.raiz / "no_existe")])
        self.assertEqual(codigo, 2)

    def test_el_filtro_por_clase_y_por_severidad(self) -> None:
        self.preparar()
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            lg_auditoria.main(
                [
                    "--root",
                    str(self.fixture.raiz),
                    "--json",
                    "--clase",
                    "limite_inclusivo_contradicho",
                    "--severidad",
                    "error",
                    "--fail-on",
                    "none",
                ]
            )
        eventos = json.loads(buffer.getvalue())
        hallazgos = [e for e in eventos if e["payload"].get("tipo") == "hallazgo"]
        self.assertTrue(hallazgos)
        self.assertTrue(
            all(e["payload"]["clase"] == "limite_inclusivo_contradicho" for e in hallazgos)
        )

    def test_salida_de_texto(self) -> None:
        self.preparar()
        import io
        from contextlib import redirect_stdout

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            lg_auditoria.main(["--root", str(self.fixture.raiz), "--fail-on", "none"])
        salida = buffer.getvalue()
        self.assertIn("[ERROR] limite_inclusivo_contradicho", salida)
        self.assertIn("Total:", salida)


if __name__ == "__main__":
    unittest.main()
