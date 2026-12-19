"""Tests de la medición de cobertura de `scripts/lg_backlog.py` (ronda 2 de LG19).

Se ejecutan sin red, sin Catala y sin tocar `sources/` ni `src/`: el repo de prueba se construye
en un directorio temporal con la forma de los ficheros reales (`sources/MANIFEST.json` con una
fuente base y una instantánea `pre2027`, fuentes de legalize-es con cabeceras `###### Artículo N.`,
módulos con bloques `catala-metadata`/`catala` y la tabla de `docs/COVERAGE.md`).

Lo que fijan, en el orden de los seis ejes que pide la ronda:

1. **Denominadores explícitos.** Los ejes de formalización suman siempre el denominador de
   unidades indexadas, en preceptos y en apartados, y las tasas publican numerador y denominador.
2. **Ninguna instantánea duplica unidades.** Una entrada `snapshot_of` no suma al denominador: su
   redacción se atribuye a la fuente base y el precepto se cuenta una sola vez.
3. **La mera mención no formaliza.** Prosa, `## Alcance`, tablas y tests dejan la unidad en `cita`;
   solo la mención dentro de un `scope` implementado la sube a `parcial` o `completa`.
4. **Completa frente a completa estricta.** Una cita ancha de artículo entero cuenta como
   `completa` (`precision: articulo`) pero queda fuera de la tasa conservadora
   (`completa_estricta_preceptos`), que solo admite evidencia de apartado.
5. **La exclusión justificada sale del denominador computable** y no tapa una formalización.
6. **La ambigüedad se mide aparte**: no formaliza, no excluye y no crea `completa`.
7. **La validación no se deduce de la formalización**: `auditado`/`validado_aeat` se leen de las
   filas de `COVERAGE.md`, `validado_aeat` no aparece si nadie lo declara y una fila `auditado`
   sobre un artículo solo citado se publica como inconsistencia, no como cobertura.
8. **Los rangos de `COVERAGE.md` se expanden** (`Arts. 4–6`), y una etiqueta multinorma no se
   atribuye a la norma más probable: se publica con su motivo.
9. **CLI y contrato**: `cobertura` imprime el JSON con su `schema`, `--nivel`, `--norma`,
   `--limite` y `--fail-under-completa` funcionan, los invariantes se publican y el resultado es
   determinista y no escribe nada.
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

import lg_backlog  # noqa: E402

COMMIT_BASE = "a" * 40
COMMIT_SNAPSHOT = "b" * 40

MANIFEST = {
    "source_repo": "https://example.invalid/legalize-es",
    "norms": [
        {
            "id": "LIRPF_35_2006",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/BOE-A-2006-20764.md",
            "sha256": "1" * 64,
            "commit": COMMIT_BASE,
        },
        {
            # Instantánea: su redacción manda para el art. 22, pero no suma una segunda unidad.
            "id": "LIRPF_35_2006_PRE2027_A",
            "boe_id": "BOE-A-2006-20764",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md",
            "sha256": "2" * 64,
            "commit": COMMIT_SNAPSHOT,
            "snapshot_of": "LIRPF_35_2006",
            "use_for": ["LIRPF art. 22"],
        },
        {
            "id": "RIRPF_439_2007",
            "boe_id": "BOE-A-2007-6820",
            "tax_year": 2026,
            "local_path": "sources/lirpf/2026/BOE-A-2007-6820.md",
            "sha256": "3" * 64,
            "commit": "c" * 40,
        },
    ],
}

SOURCE_LIRPF = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

###### Artículo 4. Ámbito de aplicación.

La presente Ley se aplica a los contribuyentes residentes.

###### Artículo 5. Artículo solo citado.

1\\. Texto del primer apartado del artículo 5.

2\\. Texto del segundo apartado del artículo 5.

###### Artículo 6. Artículo formalizado por apartado.

1\\. Texto del primer apartado del artículo 6.

2\\. Texto del segundo apartado del artículo 6.

###### Artículo 7. Artículo formalizado con cita ancha.

1\\. Texto del primer apartado del artículo 7.

2\\. Texto del segundo apartado del artículo 7.

###### Artículo 8. Artículo parcialmente formalizado.

1\\. Texto del primer apartado del artículo 8.

2\\. Texto del segundo apartado del artículo 8.

###### Artículo 9. Artículo con ambigüedad.

1\\. La Administración podrá requerir, en su caso, la documentación que estime.

###### Artículo 10. Artículo excluido.

1\\. Texto del artículo excluido del modelo.

###### Artículo 11. Artículo validado sin formalizar.

Texto del artículo 11.

###### Artículo 22. Rendimiento en especie.

1\\. Redacción del primer apartado que la instantánea `pre2027` sustituye.

2\\. Redacción del segundo apartado que la instantánea `pre2027` sustituye.
"""

SOURCE_LIRPF_SNAPSHOT = """# Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas

###### Artículo 22. Rendimiento en especie.

1\\. Redacción vigente en 2026 del primer apartado.

2\\. Redacción vigente en 2026 del segundo apartado.
"""

SOURCE_RIRPF = """# Real Decreto 439/2007, de 30 de marzo, del Reglamento del IRPF

###### Artículo 15. Rentas irregulares.

Se entiende por rentas notoriamente irregulares las siguientes.
"""

MODULE_DEMO = """> Module Demo

# Módulo de prueba

El art. 5 LIRPF se cita en la prosa sin modelarlo.

## Alcance del módulo

- `Demo` — art. 5 LIRPF: solo declarado.

```catala-metadata
declaration scope Demo:
  input gross content money
  output net content money
  # Art. 6.1 LIRPF: primer apartado.
```

```catala
scope Demo:
  # Art. 6.1 LIRPF: primer apartado.
  definition net equals gross

  # Art. 6.2 LIRPF: segundo apartado.
  definition other equals gross

  # Art. 7 LIRPF: cita ancha del artículo entero.
  output net content money
```

La definición del art. 8.1 LIRPF queda copiada.
"""

MODULE_PARTIAL = """> Module Partial

# Módulo parcial

```catala
scope Partial:
  # Art. 8.1 LIRPF: solo el primer apartado.
  definition net equals 0
```
"""

MODULE_EXCLUDED = """> Module Excluded

# Módulo con exclusión

El art. 10 LIRPF queda copiado pero no modelado.

El art. 11 LIRPF se cita aquí sin modelarlo.
"""

MODULE_AMBIGUOUS = """> Module Ambiguous

# Módulo ambiguo

El art. 9 LIRPF se menciona en la prosa; su fórmula es ambigua.
"""

MODULE_TEST = """> Module Test_demo

# Test de prueba

```catala
scope TestDemo:
  # Art. 5 LIRPF: el test cita, no formaliza.
  definition net equals 0
```
"""

COVERAGE = """# Matriz de cobertura normativa

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Art. 10 | Excluido | `src/lirpf/2026/excluded.catala_en.md` | `no_computacional` | 0 | Fuera del alcance |
| LIRPF | Arts. 6–8 | Bloque auditado | `src/lirpf/2026/demo.catala_en.md` | `auditado` | 2 | Bloque con tres artículos |
| LIRPF | Art. 6.1 | Apartado auditado | `src/lirpf/2026/demo.catala_en.md` | `auditado` | 1 | Validación por apartado |
| LIRPF | Art. 11 | Auditado sin formalizar | `src/lirpf/2026/excluded.catala_en.md` | `auditado` | 0 | Solo citado |
| LIRPF / RIRPF | Arts. 9–10 LIRPF; 15 RIRPF | Etiqueta multinorma | — | `auditado` | 0 | No se expande |
"""

MODULE_FILES = {
    "src/lirpf/2026/demo.catala_en.md": MODULE_DEMO,
    "src/lirpf/2026/partial.catala_en.md": MODULE_PARTIAL,
    "src/lirpf/2026/excluded.catala_en.md": MODULE_EXCLUDED,
    "src/lirpf/2026/ambiguous.catala_en.md": MODULE_AMBIGUOUS,
    "src/lirpf/tests/test_demo.catala_en.md": MODULE_TEST,
}

SOURCE_FILES = {
    "sources/lirpf/2026/BOE-A-2006-20764.md": SOURCE_LIRPF,
    "sources/lirpf/2026/pre2027/BOE-A-2006-20764.pre2027.md": SOURCE_LIRPF_SNAPSHOT,
    "sources/lirpf/2026/BOE-A-2007-6820.md": SOURCE_RIRPF,
}


def build_repo(base: Path) -> Path:
    """Escribe el repo mínimo de prueba y devuelve su raíz."""
    files = {
        "sources/MANIFEST.json": json.dumps(MANIFEST, ensure_ascii=False, indent=2),
        "docs/COVERAGE.md": COVERAGE,
        **SOURCE_FILES,
        **MODULE_FILES,
    }
    for relative, content in files.items():
        path = base / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return base


class CoberturaTestCase(unittest.TestCase):
    """Base con un repo temporal nuevo por test."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = build_repo(Path(self._tmp.name))
        self.metricas = lg_backlog.cobertura(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def norma(self, norm_id: str) -> dict:
        for fila in self.metricas["por_norma"]:
            if fila["norm_id"] == norm_id:
                return fila
        self.fail(f"falta la norma {norm_id} en por_norma")

    def articulo(self, norm_id: str, identifier: str) -> dict:
        detalle = lg_backlog.cobertura(self.root, nivel="articulo")
        for fila in detalle["detalle"]["por_articulo"]:
            if fila["norm_id"] == norm_id and fila["id"] == identifier:
                return fila
        self.fail(f"falta el artículo {norm_id}#{identifier} en el detalle")

    def inconsistencia(self, identifier: str, metricas: dict | None = None) -> dict:
        for item in (metricas or self.metricas)["inconsistencias"]:
            if item["id"] == identifier:
                return item
        self.fail(f"falta la inconsistencia {identifier}")

    def cli(self, *argv: str) -> tuple[int, str, str]:
        salida, error = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(error):
            codigo = lg_backlog.main(list(argv))
        return codigo, salida.getvalue(), error.getvalue()


class DenominadorTests(CoberturaTestCase):
    def test_los_ejes_suman_el_denominador(self) -> None:
        # 3 normas fijadas − 1 instantánea = 2 fuentes en el denominador.
        self.assertEqual(self.metricas["denominadores"]["normas_fijadas"], 3)
        self.assertEqual(self.metricas["denominadores"]["normas_en_el_denominador"], 2)
        preceptos = self.metricas["denominadores"]["preceptos"]
        # LIRPF indexa 9 artículos (4 a 11 y 22) y RIRPF 1 (15); la instantánea no suma unidades.
        self.assertEqual(preceptos, 9 + 1)
        por_eje = self.metricas["formalizacion"]["por_eje"]
        self.assertEqual(sum(por_eje.values()), preceptos)
        self.assertEqual(
            self.metricas["denominadores"]["unidades_por_nivel"]["articulo"], preceptos
        )

    def test_apartados_suman_su_denominador(self) -> None:
        detalle = lg_backlog.cobertura(self.root, nivel="apartado")
        apartados = detalle["denominadores"]["apartados"]
        filas = detalle["detalle"]["por_apartado"]
        self.assertEqual(len(filas), apartados)
        ejes = {eje: 0 for eje in lg_backlog.COBERTURA_EJES}
        for fila in filas:
            ejes[fila["eje"]] += 1
        total_por_eje = {
            eje: sum(norma["apartados_por_eje"][eje] for norma in detalle["por_norma"])
            for eje in lg_backlog.COBERTURA_EJES
        }
        self.assertEqual(ejes, total_por_eje)
        self.assertEqual(sum(ejes.values()), apartados)

    def test_tasas_llevan_numerador_y_denominador(self) -> None:
        for nombre, tasa in self.metricas["tasas"].items():
            self.assertIn("numerador", tasa, nombre)
            self.assertIn("denominador", tasa, nombre)
            self.assertIn("denominador_id", tasa, nombre)
            self.assertIn("valor", tasa, nombre)
            if tasa["denominador"]:
                self.assertAlmostEqual(
                    tasa["valor"], round(tasa["numerador"] / tasa["denominador"], 4)
                )
            else:
                self.assertIsNone(tasa["valor"])

    def test_invariantes_en_verde(self) -> None:
        for invariante in self.metricas["invariantes"]:
            self.assertTrue(invariante["ok"], f"{invariante['id']}: {invariante['detalle']}")

    def test_por_norma_suma_lo_global(self) -> None:
        for eje in lg_backlog.COBERTURA_EJES:
            self.assertEqual(
                sum(fila["por_eje"][eje] for fila in self.metricas["por_norma"]),
                self.metricas["formalizacion"]["por_eje"][eje],
            )


class InstantaneaTests(CoberturaTestCase):
    def test_la_instantanea_no_suma_al_denominador(self) -> None:
        fuentes = {fuente["id"]: fuente for fuente in self.metricas["fuentes"]}
        instantanea = fuentes["LIRPF_35_2006_PRE2027_A"]
        self.assertEqual(instantanea["rol"], "snapshot")
        self.assertFalse(instantanea["suma_al_denominador"])
        self.assertEqual(instantanea["preceptos_indexados"], 0)
        self.assertEqual(instantanea["motivo"], "snapshot_no_suma")
        self.assertEqual(
            self.metricas["denominadores"]["instantaneas_no_contadas"], 1
        )

    def test_precepto_de_la_instantanea_cuenta_una_vez(self) -> None:
        detalle = lg_backlog.cobertura(self.root, nivel="articulo")
        claves = [
            (fila["norm_id"], fila["id"]) for fila in detalle["detalle"]["por_articulo"]
        ]
        self.assertEqual(claves.count(("LIRPF_35_2006", "art-22")), 1)
        art22 = self.articulo("LIRPF_35_2006", "art-22")
        # La redacción vigente sale de la instantánea, pero la unidad es la de la fuente base.
        self.assertEqual(art22["source_entry"], "LIRPF_35_2006_PRE2027_A")

    def test_duplicados_evitados_con_evidencia(self) -> None:
        self.assertEqual(self.metricas["denominadores"]["duplicados_evitados"], 1)
        instantanea = self.metricas["instantaneas"][0]
        self.assertEqual(
            instantanea["preceptos_atribuidos"], ["LIRPF_35_2006#art-22"]
        )
        self.assertFalse(instantanea["suma_al_denominador"])


class CitaFormalizacionTests(CoberturaTestCase):
    def test_la_prosa_no_formaliza(self) -> None:
        fila = self.articulo("LIRPF_35_2006", "art-5")
        self.assertEqual(fila["eje"], lg_backlog.COB_CITA)
        self.assertEqual(fila["estado_inventario"], "declarado_sin_formalizar")
        self.assertEqual(fila["apartados_formalizados"], 0)
        self.assertEqual(fila["apartados_faltantes"], ["1", "2"])
        self.assertTrue(fila["evidencia"])

    def test_el_test_no_formaliza(self) -> None:
        # Un test cita y ejercita: la mención cuenta como cita, nunca como formalización.
        fila = self.articulo("LIRPF_35_2006", "art-5")
        self.assertEqual(fila["eje"], lg_backlog.COB_CITA)
        self.assertTrue(
            [item for item in fila["evidencia"] if item.startswith("src/lirpf/tests/")],
            "la mención del test debe figurar como cita",
        )
        detalle = lg_backlog.cobertura(self.root, nivel="apartado")
        apartados = [
            apartado
            for apartado in detalle["detalle"]["por_apartado"]
            if (apartado["norm_id"], apartado["precepto"]) == ("LIRPF_35_2006", "art-5")
        ]
        self.assertTrue(apartados)
        for apartado in apartados:
            self.assertNotEqual(apartado["estado"], "formalizado")
            self.assertEqual(apartado["evidencia"], [])

    def test_completa_exige_todos_los_apartados(self) -> None:
        fila = self.articulo("LIRPF_35_2006", "art-6")
        self.assertEqual(fila["eje"], lg_backlog.COB_COMPLETA)
        self.assertEqual(fila["precision"], "apartado")
        self.assertEqual(fila["apartados_formalizados"], 2)
        self.assertEqual(fila["apartados_faltantes"], [])

    def test_parcial_deja_el_apartado_que_falta(self) -> None:
        fila = self.articulo("LIRPF_35_2006", "art-8")
        self.assertEqual(fila["eje"], lg_backlog.COB_PARCIAL)
        self.assertEqual(fila["apartados_formalizados"], 1)
        self.assertEqual(fila["apartados_faltantes"], ["2"])

    def test_completa_estricta_excluye_la_cita_ancha(self) -> None:
        ancha = self.articulo("LIRPF_35_2006", "art-7")
        self.assertEqual(ancha["eje"], lg_backlog.COB_COMPLETA)
        self.assertEqual(ancha["precision"], "articulo")
        tasas = self.metricas["tasas"]
        # completa = art. 6 (apartado) + art. 7 (ancha); estricta solo el 6.
        self.assertEqual(tasas["completa_preceptos"]["numerador"], 2)
        self.assertEqual(tasas["completa_estricta_preceptos"]["numerador"], 1)
        self.assertLess(
            tasas["completa_estricta_preceptos"]["valor"],
            tasas["completa_preceptos_computables"]["valor"],
        )
        precision = self.metricas["formalizacion"]["precision"]["completa"]
        self.assertEqual(precision, {"apartado": 1, "articulo": 1, "mixto": 0})

    def test_la_cita_ancha_se_publica_como_inconsistencia(self) -> None:
        inconsistencia = self.inconsistencia("formalizacion_por_cita_ancha")
        self.assertEqual(inconsistencia["total"], 1)
        self.assertEqual(inconsistencia["ejemplos"][0]["id"], "art-7")
        self.assertTrue(inconsistencia["ejemplos"][0]["evidencia"])

    def test_evidencia_en_formato_fichero_linea(self) -> None:
        patron = re.compile(r"^[^:]+:\d+$")
        detalle = lg_backlog.cobertura(self.root, nivel="articulo")
        for fila in detalle["detalle"]["por_articulo"]:
            if fila["eje"] in (lg_backlog.COB_COMPLETA, lg_backlog.COB_PARCIAL):
                self.assertTrue(fila["evidencia"], fila["id"])
                for item in fila["evidencia"]:
                    self.assertRegex(item, patron)


class ExclusionTests(CoberturaTestCase):
    def test_no_computacional_es_exclusion_y_sale_del_computable(self) -> None:
        fila = self.articulo("LIRPF_35_2006", "art-10")
        self.assertEqual(fila["eje"], lg_backlog.COB_EXCLUSION)
        self.assertEqual(
            self.metricas["formalizacion"]["por_eje"][lg_backlog.COB_EXCLUSION], 1
        )
        self.assertEqual(
            self.metricas["denominadores"]["preceptos_computables"],
            self.metricas["denominadores"]["preceptos"] - 1,
        )

    def test_la_exclusion_no_tapa_una_formalizacion(self) -> None:
        # El art. 8 está formalizado en el 8.1 y citado; el eje no es exclusión.
        fila = self.articulo("LIRPF_35_2006", "art-8")
        self.assertEqual(fila["eje"], lg_backlog.COB_PARCIAL)
        self.assertEqual(fila["apartados_excluidos"], 0)


class AmbiguedadTests(CoberturaTestCase):
    def test_la_ambiguedad_se_mide_aparte(self) -> None:
        ambiguedad = self.metricas["ambiguedad"]
        self.assertGreaterEqual(ambiguedad["preceptos"], 1)
        self.assertEqual(ambiguedad["por_eje"][lg_backlog.COB_CITA], 1)
        self.assertNotIn(lg_backlog.COB_COMPLETA, ambiguedad["por_eje"])
        self.assertIn("no formaliza", ambiguedad["regla"])

    def test_la_ambiguedad_no_crea_completa(self) -> None:
        fila = self.articulo("LIRPF_35_2006", "art-9")
        self.assertTrue(fila["ambiguedad"])
        self.assertEqual(fila["eje"], lg_backlog.COB_CITA)
        self.assertNotEqual(fila["eje"], lg_backlog.COB_COMPLETA)


class ValidacionTests(CoberturaTestCase):
    def test_validado_aeat_no_se_infiere(self) -> None:
        validacion = self.metricas["validacion"]
        self.assertNotIn("validado_aeat", validacion["por_estado"])
        self.assertEqual(validacion["tasa_validado_aeat"]["numerador"], 0)
        self.assertIsNotNone(validacion["tasa_validado_aeat"]["valor"])

    def test_validacion_y_formalizacion_son_ejes_distintos(self) -> None:
        fila = self.articulo("LIRPF_35_2006", "art-11")
        self.assertEqual(fila["eje"], lg_backlog.COB_CITA)
        self.assertEqual(fila["validacion"]["estado"], "auditado")
        inconsistencia = self.inconsistencia("validacion_sin_formalizacion")
        self.assertGreaterEqual(inconsistencia["total"], 1)
        ids = {ejemplo["id"] for ejemplo in inconsistencia["ejemplos"]}
        self.assertIn("art-11", ids)

    def test_golden_aeat_se_lee_de_la_fila(self) -> None:
        golden = self.metricas["validacion"]["golden_aeat"]
        self.assertEqual(golden["casos_declarados"], 3)
        self.assertEqual(golden["unidades_con_golden"], 3)
        fila = self.articulo("LIRPF_35_2006", "art-6")
        # Dos filas tocan el art. 6: manda el recuento mayor, no la suma.
        self.assertEqual(fila["validacion"]["golden"], 2)

    def test_rango_de_coverage_se_expande(self) -> None:
        for identifier in ("art-6", "art-7", "art-8"):
            fila = self.articulo("LIRPF_35_2006", identifier)
            self.assertEqual(fila["validacion"]["estado"], "auditado", identifier)
        self.assertGreaterEqual(self.metricas["validacion"]["rangos_expandidos"], 1)

    def test_etiqueta_multinorma_no_se_atribuye(self) -> None:
        # La fila de dos normas no resuelve a ningún precepto: se publica con su motivo en lugar
        # de repartir sus artículos a la norma más probable.
        motivos = self.metricas["validacion"]["etiquetas_multinorma"]
        self.assertTrue(any("multinorma" in motivo for motivo in motivos))
        sin_unidades = [
            fila
            for fila in self.metricas["validacion"]["filas_sin_unidades"]
            if "multinorma" in fila["motivo"]
        ]
        self.assertTrue(sin_unidades)
        self.assertTrue(sin_unidades[0]["etiqueta"].startswith("Arts. 9–10 LIRPF"))
        detalle = lg_backlog.cobertura(self.root, nivel="articulo")
        rirpf = [
            fila
            for fila in detalle["detalle"]["por_articulo"]
            if fila["norm_id"] == "RIRPF_439_2007"
        ]
        self.assertEqual(len(rirpf), 1)
        self.assertIsNone(rirpf[0]["validacion"])

    def test_validacion_por_apartado(self) -> None:
        # `Art. 6.1` valida ese apartado y solo ese: el 6.2 queda sin declaración.
        self.assertEqual(self.metricas["validacion"]["apartados_declarados"], 1)
        detalle = lg_backlog.cobertura(self.root, nivel="apartado")
        apartados = {
            (fila["norm_id"], fila["precepto"], fila["apartado"]): fila
            for fila in detalle["detalle"]["por_apartado"]
        }
        self.assertEqual(
            apartados[("LIRPF_35_2006", "art-6", "1")]["validacion"], "auditado"
        )
        self.assertIsNone(apartados[("LIRPF_35_2006", "art-6", "2")]["validacion"])


class EvidenciaCruzadaTests(CoberturaTestCase):
    """La evidencia de un artículo estatal no puede vivir solo en módulos autonómicos."""

    def test_evidencia_de_otra_area_se_publica(self) -> None:
        module = """> Module Regional_reference

# Módulo autonómico que cita el artículo estatal en el cuerpo de un scope

```catala
scope Regional:
  # Art. 11 LIRPF: cita dentro de un scope del módulo autonómico.
  definition net equals 0
```
"""
        path = self.root / "src/ccaa/2026/prueba/prueba.catala_en.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(module, encoding="utf-8")
        metricas = lg_backlog.cobertura(self.root)
        cruzada = self.inconsistencia("evidencia_de_otra_area", metricas)
        self.assertGreaterEqual(cruzada["total"], 1)
        ids = {ejemplo["id"] for ejemplo in cruzada["ejemplos"]}
        self.assertIn("art-11", ids)
        ejemplo = next(
            ejemplo for ejemplo in cruzada["ejemplos"] if ejemplo["id"] == "art-11"
        )
        self.assertTrue(ejemplo["evidencia"][0].startswith("src/ccaa/"))
        # La medición no reasigna la unidad: la publica con su evidencia.
        art11 = self.articulo("LIRPF_35_2006", "art-11")
        self.assertEqual(art11["eje"], lg_backlog.COB_COMPLETA)


class CliTests(CoberturaTestCase):
    def test_cli_imprime_metricas(self) -> None:
        codigo, salida, _ = self.cli("cobertura", "--root", str(self.root))
        self.assertEqual(codigo, 0)
        datos = json.loads(salida)
        self.assertEqual(datos["schema"], "quod.lg.cobertura/1")
        self.assertIn("denominadores", datos)
        self.assertIn("limites", datos)
        self.assertEqual(datos["detalle"]["nivel"], "norma")
        self.assertNotIn("por_articulo", datos["detalle"])

    def test_cli_niveles_y_filtro(self) -> None:
        codigo, salida, _ = self.cli(
            "cobertura", "--root", str(self.root), "--nivel", "todo"
        )
        self.assertEqual(codigo, 0)
        datos = json.loads(salida)
        self.assertIn("por_articulo", datos["detalle"])
        self.assertIn("por_apartado", datos["detalle"])
        codigo, salida, _ = self.cli(
            "cobertura", "--root", str(self.root), "--norma", "RIRPF_439_2007"
        )
        self.assertEqual(codigo, 0)
        datos = json.loads(salida)
        self.assertEqual([fila["norm_id"] for fila in datos["por_norma"]], ["RIRPF_439_2007"])

    def test_cli_limite_marca_truncado(self) -> None:
        codigo, salida, _ = self.cli(
            "cobertura", "--root", str(self.root), "--nivel", "articulo", "--limite", "2"
        )
        self.assertEqual(codigo, 0)
        datos = json.loads(salida)
        self.assertEqual(len(datos["detalle"]["por_articulo"]), 2)
        self.assertTrue(datos["detalle"]["truncado"])
        self.assertEqual(datos["denominadores"]["preceptos"], 10)

    def test_cli_falla_bajo_el_umbral(self) -> None:
        codigo, _, error = self.cli(
            "cobertura", "--root", str(self.root), "--fail-under-completa", "0.99"
        )
        self.assertEqual(codigo, 1)
        self.assertIn("umbral", error)

    def test_cli_umbral_cumplido(self) -> None:
        codigo, _, _ = self.cli(
            "cobertura", "--root", str(self.root), "--fail-under-completa", "0.01"
        )
        self.assertEqual(codigo, 0)

    def test_cli_nivel_desconocido(self) -> None:
        with self.assertRaises(SystemExit):
            with contextlib.redirect_stderr(io.StringIO()):
                lg_backlog.main(
                    ["cobertura", "--root", str(self.root), "--nivel", "provincia"]
                )


class ContratoTests(CoberturaTestCase):
    def test_determinista(self) -> None:
        primera = lg_backlog.cobertura(self.root, nivel="todo")
        segunda = lg_backlog.cobertura(self.root, nivel="todo")
        self.assertEqual(primera, segunda)
        self.assertEqual(
            primera["huella"]["medicion"], segunda["huella"]["medicion"]
        )
        self.assertEqual(primera["huella"]["fuentes"], segunda["huella"]["fuentes"])

    def test_huella_cambia_con_la_fuente(self) -> None:
        antes = self.metricas["huella"]["fuentes"]
        manifest = json.loads(
            (self.root / "sources/MANIFEST.json").read_text(encoding="utf-8")
        )
        manifest["norms"][2]["sha256"] = "9" * 64
        (self.root / "sources/MANIFEST.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        despues = lg_backlog.cobertura(self.root)["huella"]["fuentes"]
        self.assertNotEqual(antes, despues)

    def test_no_escribe_nada(self) -> None:
        antes = sorted(
            path.relative_to(self.root).as_posix() for path in self.root.rglob("*")
        )
        lg_backlog.cobertura(self.root, nivel="todo")
        despues = sorted(
            path.relative_to(self.root).as_posix() for path in self.root.rglob("*")
        )
        self.assertEqual(antes, despues)

    def test_limites_explican_instantaneas_y_cita_ancha(self) -> None:
        limites = " ".join(self.metricas["limites"])
        self.assertIn("instantánea", limites)
        self.assertIn("completa_estricta_preceptos", limites)
        self.assertIn("ambigüedad", limites)

    def test_el_contrato_de_eventos_no_cambia(self) -> None:
        eventos = lg_backlog.run(self.root)
        self.assertIsInstance(eventos, list)
        for evento in eventos:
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

    def test_repo_sin_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as vacio:
            metricas = lg_backlog.cobertura(Path(vacio))
            self.assertEqual(metricas["schema"], "quod.lg.cobertura/1")
            self.assertEqual(metricas["denominadores"]["preceptos"], 0)
            self.assertIsNone(metricas["tasas"]["completa_preceptos"]["valor"])
            self.assertTrue(metricas["limites"])
            for invariante in metricas["invariantes"]:
                self.assertTrue(
                    invariante["ok"], f"{invariante['id']}: {invariante['detalle']}"
                )


if __name__ == "__main__":
    unittest.main()
