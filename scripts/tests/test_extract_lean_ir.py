"""Tests de `scripts/extract_lean_ir.py` (IR de `lean-ley-espanola` para los Planners).

Los casos montan un repositorio Lean mínimo en un directorio temporal, así que la suite no
necesita red, ni el clon de `PabloPC05/lean-ley-espanola`, ni `clerk`. El diferencial contra el
backend Python de Quod vive aparte, en `tests/differential/`.
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import extract_lean_ir  # noqa: E402

MODULO_IRPF = """\
/-!
# Capa paramétrica autonómica del IRPF

Formalizado:

* la escala autonómica y los mínimos de cada comunidad.

No formalizado:

- [Galicia 9] no formalizado: la deducción por inversión en vivienda habitual protegida exige
  comprobar la calificación de la vivienda contra el registro autonómico.
- [Madrid 4] no formalizado: el mínimo por discapacidad de familiares, porque el hecho gravado
  no lleva el grado de discapacidad del familiar.

Simplificaciones:

* Las cuantías se toman como datos.
  Caso: un contribuyente con 20.000 € de base paga 1.700 € con la escala de la tabla.
  Fuente: LIRPF art. 63 (BOE-A-2006-20764).
-/

/-- [Madrid 1] Escala autonómica de Madrid: cinco tramos del 8,50 % al 20,50 %.

| Base liquidable hasta (€) | Cuota íntegra (€) | Tipo (%) |
| --- | --- | --- |
| 0,00 | 0,00 | 8,50 | -/
def escalaAutonomicaMadrid : List TramoEscala :=
  [ ⟨euros 0, euros 0, 850⟩
  , ⟨eurosConCentimos 13362 22, eurosConCentimos 1135 79, 1070⟩
  , ⟨euros 19004, euros 1739, 1280⟩
  ]

/-- [Murcia 1.Cinco.5.a)] Escala de la deducción por renovables por base imponible: el umbral es
exclusivo salvo donde el texto dice «no supera».
Caso: con 34.999 € de base se aplica el 50 por 100 y con 35.000 € el 37,50 por 100.
Fuente: [Murcia 1.Cinco.5.a).1.º]. -/
def escalaDeduccionMurcia : List TramoPorBaseImponible :=
  [{ hasta := some (euros 35000), porcentajePB := some 5000 },
   { hasta := some (euros 45000), incluyeElUmbral := true, porcentajePB := some 3750 },
   { hasta := none, porcentajePB := none }]

/-- Bifurcaciones interpretativas de este módulo que el texto no resuelve. -/
structure Criterios where
  /-- [Galicia 5.Dos.1], párrafo final: ¿el incremento del 20 % por residir en un municipio de
  menos de 5.000 habitantes alcanza a los dos períodos siguientes al nacimiento?
  `false` (lectura adoptada): el párrafo es el último del apartado 1 y la letra b) del apartado 2
  no lo reproduce.
  Caso: municipio de 4.000 habitantes, parto múltiple y período segundo: 360 € y no 432 €.
  Fuente: Decreto Legislativo 1/2011, art. 5.Dos (BOE-A-2011-18161) y la Axencia Tributaria de
  Galicia (https://www.atriga.gal/es_ES/normativa).
  -/
  incrementoMunicipioPequenoEnPeriodosPosteriores : Bool := false
  /-- [Madrid 1] ¿La escala se aplica al céntimo? `true` (adoptado), porque el art. 63 LIRPF
  publica la cuota ya redondeada.
  Caso: base de 13.362,22 € en Madrid: la cuota del primer tramo es 1.135,79 €.
  Fuente: LIRPF art. 63. -/
  escalaAlCentimo : Bool := true

/-- [Madrid 1] Parámetros de Madrid para 2025. -/
def parametrosMadrid : ParametrosIRPFAutonomico :=
  { comunidad := .madrid
    ejercicio := 2025
    escalaGeneral := escalaAutonomicaMadrid
    minimoContribuyente := eurosConCentimos 5956 65
    incrementoMayorDe65 := LeyEspanola.IRPF.Minimos.incrementoMayorDe65
    minimoPorDescendientesPorOrden :=
      [ eurosConCentimos 2575 85, euros 4400 ]
    minimoDiscapacidadContribuyente65 := none
    deducciones :=
      [ { clase := .nacimientoOAdopcion, importePorUnidad := euros 721 } ] }

/-- [Galicia 4 bis.3] Parámetros de Galicia derivados de los de Madrid: solo cambian los mínimos
por ascendientes.
Caso: un ascendiente de 80 años suma 1.199 € más 1.460 €.
Fuente: [Galicia 4 bis] apartado 3 (BOE-A-2011-18161). -/
def parametrosGalicia : ParametrosIRPFAutonomico :=
  { parametrosMadrid with
    comunidad := .galicia
    minimoPorAscendientes := euros 1199 }
"""

MODULO_ITPAJD = """\
/-!
# Capa paramétrica autonómica del ITP y el AJD

Formalizado:

* el vocabulario de la capa autonómica y la aritmética de la escala.

Simplificaciones:

* Los tipos se toman como datos.
  Caso: un inmueble de 200.000 € en Madrid: 12.000 € de TPO.
  Fuente: LITPAJD arts. 11.1 y 31.2 (BOE-A-1993-25359).

Interpretaciones:

* La escala progresiva y la tarifa por escalones no son el mismo mecanismo.
  Caso: 1.000.000 € al 10 y 12 por 100 con el corte en 600.000 €: 108.000 € de escala y 120.000 €
  de escalón.
  Fuente: Ley 13/1997, art. 13.Cuatro (BOE-A-1998-8202).
  Véase https://sede.agenciatributaria.gob.es/Sede/itpajd.html para la comparativa.
-/

structure Criterios where
  /-- [Valencia 13] ¿El tope de valor del tipo reducido se comprueba sobre la base?
  `true` (adoptado): la LITPAJD sustituye el valor por la base liquidable.
  Caso: vivienda de 255.000 € con valor de referencia de 245.000 € y tope de 250.000 €: no aplica.
  Fuente: LITPAJD art. 10.2 (BOE-A-1993-25359). -/
  elTopeSeCompruebaSobreLaBase : Bool := true

structure Tramo where
  hasta : Centimos
  tipoPB : PuntosBasicos
  deriving Repr

/-- Galicia: 8 por 100 general en TPO de inmuebles y 1,5 por 100 en AJD notarial.
Fuente: Decreto Legislativo 1/2011 (BOE-A-2011-18161), arts. 14 y 15. -/
def galicia : ParametrosITPAJDAutonomico where
  comunidad := .galicia
  norma := "Decreto Legislativo 1/2011, art. 14 y art. 15"
  tipoGeneralTPO := .fijo 800
  tiposReducidosViviendaHabitual :=
    [{ colectivo := .joven, tipo := .fijo 300, valorMaximoDelInmueble := some (euros 240000),
       edadMaximaDelAdquirente := some 35 }]
  tipoGeneralAJD := 150
  tiposReducidosAJD := []

/-- Madrid: 6 por 100 general y 0,75 por 100 en AJD, sin tipos reducidos de vivienda. -/
def madrid : ParametrosITPAJDAutonomico where
  comunidad := .madrid
  tipoGeneralTPO := .fijo 600
  tiposReducidosViviendaHabitual := []
  tipoGeneralAJD := 75

/-- Supletorio del Estado para las comunidades sin norma propia. -/
def supletorioEstatal (c : ComunidadAutonoma) : ParametrosITPAJDAutonomico where
  comunidad := c
  tipoGeneralTPO := .fijo 600

/-- Tabla de la escala valenciana del art. 9, con la cuota acumulada publicada. -/
def escalaValenciana : List Tramo :=
  [ { hasta := euros 0, cuotaAcumulada := 0, tipoRestoPB := 25 },
    { hasta := eurosC 167129 45, cuotaAcumulada := eurosC 417 82, tipoRestoPB := 37 } ]
"""

MODULO_MINIMOS = """\
/-!
# Mínimos del IRPF estatal

Simplificaciones:

* Las cuantías son del texto estatal vigente.
  Caso: un contribuyente de 66 años suma 1.150 € al mínimo del contribuyente.
  Fuente: LIRPF art. 57.1 (BOE-A-2006-20764).
-/

/-- [LIRPF 57.1] Incremento del mínimo del contribuyente por edad superior a 65 años. -/
def incrementoMayorDe65 : Centimos := euros 1150
"""

MODULO_EXPRESION = """\
/-!
# Módulo con aritmética de cuantías

Dudas:

* La cuantía de Canarias se escribe como aritmética sobre el mínimo estatal y una tasa.
  Caso: con el mínimo estatal de 5.550 € y una tasa del 10 %: 6.105 €.
  Fuente: LIRPF art. 57 (BOE-A-2006-20764).
-/

structure Criterios where
  /-- [Canarias 18 bis] ¿La cuantía se calcula sobre el mínimo estatal?
  `true` (adoptado).
  Caso: mínimo estatal de 5.550 € y tasa del 10 %: 6.105 €.
  Fuente: LIRPF art. 57. -/
  sobreElMinimoEstatal : Bool := true

/-- Parámetros de Canarias con una cuantía escrita como expresión. -/
def parametrosCanarias : ParametrosIRPFAutonomico :=
  { comunidad := .canarias
    incrementoMayorDe65 :=
      diezPorCientoMas (LeyEspanola.IRPF.Minimos.importeGeneralArt57
          + LeyEspanola.IRPF.Minimos.incrementoMayorDe65)
        - LeyEspanola.IRPF.Minimos.importeGeneralArt57
    minimoContribuyente := euros 5606 }
"""

FICHEROS = {
    "LeyEspanola/Territorial/IRPFAutonomico.lean": MODULO_IRPF,
    "LeyEspanola/Territorial/ITPAJDAutonomico.lean": MODULO_ITPAJD,
    "LeyEspanola/Territorial/IRPFAutonomicoCanarias.lean": MODULO_EXPRESION,
    "LeyEspanola/IRPF/Minimos.lean": MODULO_MINIMOS,
}


def construir_repositorio(destino: Path) -> Path:
    """Escribe el repositorio Lean de prueba y devuelve su raíz."""
    for relativo, contenido in FICHEROS.items():
        ruta = destino / relativo
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(contenido, encoding="utf-8")
    return destino


class RepositorioDePrueba(unittest.TestCase):
    """Casos que parten de un clon mínimo de `lean-ley-espanola`."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._temporal = tempfile.TemporaryDirectory()
        cls.repo = construir_repositorio(Path(cls._temporal.name))
        cls.ir = extract_lean_ir.construir_ir(cls.repo)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._temporal.cleanup()

    # -- escalas ---------------------------------------------------------------------

    def test_escala_autonomica_con_tuplas(self) -> None:
        escala = self._escala("escalaAutonomicaMadrid")
        self.assertEqual(escala["ccaa"], "madrid")
        self.assertEqual(escala["tipo"], "List TramoEscala")
        self.assertEqual(escala["impuestos"], ["irpf"])
        self.assertEqual([t["hasta_centimos"] for t in escala["tramos"]], [0, 1336222, 1900400])
        self.assertEqual([t["cuota_previa_centimos"] for t in escala["tramos"]], [0, 113579, 173900])
        self.assertEqual([t["tipo_pb"] for t in escala["tramos"]], [850, 1070, 1280])
        self.assertEqual(escala["tramos"][1]["tipo"], "10.70")
        self.assertIn("[Madrid 1]", escala["cita"])

    def test_escala_con_registros_y_cuota_publicada(self) -> None:
        escala = self._escala("escalaValenciana")
        self.assertEqual(escala["tipo"], "List Tramo")
        self.assertEqual([t["hasta_centimos"] for t in escala["tramos"]], [0, 16712945])
        self.assertEqual([t["cuota_previa_centimos"] for t in escala["tramos"]], [0, 41782])
        self.assertEqual([t["tipo_pb"] for t in escala["tramos"]], [25, 37])
        # 16.712.945 céntimos al 0,25 % son 41.782,36 céntimos: la tabla publica 41.782.
        self.assertEqual(escala["desviacion_maxima_centimos"], 0)

    def test_escala_por_base_imponible_con_tramos_opcionales(self) -> None:
        """Murcia escalona la deducción por base imponible con umbral y porcentaje opcionales."""
        escala = self._escala("escalaDeduccionMurcia")
        self.assertEqual(escala["tipo"], "List TramoPorBaseImponible")
        self.assertEqual(
            [t["hasta_centimos"] for t in escala["tramos"]], [3500000, 4500000, None]
        )
        self.assertEqual([t["tipo_pb"] for t in escala["tramos"]], [5000, 3750, None])
        self.assertEqual(escala["tramos"][0]["tipo"], "50.00")
        self.assertIsNone(escala["tramos"][2]["tipo"])
        # El umbral inclusivo del segundo tramo es «no supera los 35.000 euros».
        self.assertTrue(escala["tramos"][1]["incluye_el_umbral"])
        self.assertNotIn("incluye_el_umbral", escala["tramos"][0])
        # La tabla no publica cuotas: no hay desviación que medir.
        self.assertIsNone(escala["desviacion_maxima_centimos"])
        self.assertIn("[Murcia 1.Cinco.5.a)]", escala["cita"])

    def test_desviacion_detecta_la_cuota_truncada(self) -> None:
        tramos = [
            {"hasta_centimos": 0, "cuota_previa_centimos": 0, "tipo_pb": 900},
            {"hasta_centimos": 1000000, "cuota_previa_centimos": 90003, "tipo_pb": 1000},
        ]
        # 1.000.000 al 9 % son 90.000 céntimos; la tabla publica 90.003 (desviación de 3).
        self.assertEqual(extract_lean_ir._desviacion_maxima(tramos), 3)

    # -- parametrizaciones -----------------------------------------------------------

    def test_parametros_registro_irpf(self) -> None:
        parametros = self._parametros("parametrosMadrid")
        self.assertEqual(parametros["forma"], ":=")
        self.assertEqual(parametros["impuesto"], "irpf")
        self.assertEqual(parametros["comunidad"], "madrid")
        self.assertEqual(parametros["ejercicio"], 2025)
        campos = parametros["campos"]
        self.assertEqual(campos["minimoContribuyente"], {"importe_centimos": 595665})
        self.assertEqual(
            campos["incrementoMayorDe65"],
            {"referencia": "LeyEspanola.IRPF.Minimos.incrementoMayorDe65"},
        )
        self.assertEqual(
            campos["minimoPorDescendientesPorOrden"],
            [{"importe_centimos": 257585}, {"importe_centimos": 440000}],
        )
        self.assertEqual(campos["minimoDiscapacidadContribuyente65"], {"definido": False})
        self.assertEqual(
            campos["deducciones"][0]["clase"], {"constructor": "nacimientoOAdopcion"}
        )
        self.assertIn("LeyEspanola.IRPF.Minimos.incrementoMayorDe65", parametros["referencias"])

    def test_parametros_actualizacion_de_registro(self) -> None:
        parametros = self._parametros("parametrosGalicia")
        self.assertEqual(parametros["comunidad"], "galicia")
        self.assertEqual(parametros["campos"]["hereda_de"], "parametrosMadrid")
        self.assertEqual(parametros["campos"]["minimoPorAscendientes"], {"importe_centimos": 119900})
        self.assertIn("parametrosMadrid", parametros["referencias"])

    def test_parametros_where_itpajd(self) -> None:
        parametros = self._parametros("galicia")
        self.assertEqual(parametros["forma"], "where")
        self.assertEqual(parametros["impuesto"], "itpajd")
        self.assertEqual(parametros["comunidad"], "galicia")
        campos = parametros["campos"]
        self.assertEqual(campos["tipoGeneralTPO"], {"aplicacion": ".fijo", "args": [800]})
        self.assertEqual(campos["tipoGeneralAJD"], 150)
        self.assertEqual(campos["norma"], "Decreto Legislativo 1/2011, art. 14 y art. 15")
        reducido = campos["tiposReducidosViviendaHabitual"][0]
        self.assertEqual(reducido["colectivo"], {"constructor": "joven"})
        self.assertEqual(
            reducido["valorMaximoDelInmueble"],
            {"definido": True, "valor": {"importe_centimos": 24000000}},
        )
        self.assertEqual(reducido["edadMaximaDelAdquirente"], {"definido": True, "valor": 35})

    def test_parametros_where_no_confunde_la_funcion_con_la_instancia(self) -> None:
        definiciones = [p["definicion"] for p in self.ir["parametros"]]
        self.assertIn("madrid", definiciones)
        self.assertNotIn("supletorioEstatal", definiciones)

    def test_parametros_con_expresion_conserva_la_formula(self) -> None:
        parametros = self._parametros("parametrosCanarias")
        self.assertEqual(parametros["comunidad"], "canarias")
        expresion = parametros["campos"]["incrementoMayorDe65"]["expresion"]
        self.assertIn("diezPorCientoMas", expresion)
        self.assertIn("incrementoMayorDe65", expresion)
        self.assertEqual(parametros["campos"]["minimoContribuyente"], {"importe_centimos": 560600})

    def test_parametros_llevan_su_docstring(self) -> None:
        parametros = self._parametros("parametrosGalicia")
        self.assertIn("solo cambian los mínimos", parametros["docstring"]["texto"])
        self.assertIn("1.199 € más 1.460 €", parametros["docstring"]["caso"])
        self.assertIn("BOE-A-2011-18161", parametros["docstring"]["fuente"])

    # -- criterios y notas -----------------------------------------------------------

    def test_criterios_con_caso_fuente_y_url(self) -> None:
        criterio = self._criterio("incrementoMunicipioPequenoEnPeriodosPosteriores")
        self.assertEqual(criterio["defecto"], "false")
        self.assertEqual(criterio["tipo_lean"], "Bool")
        self.assertIn("períodos siguientes al nacimiento", criterio["interpretacion"])
        self.assertIn("parto múltiple", criterio["caso"])
        self.assertIn("art. 5.Dos", criterio["fuente"])
        self.assertEqual(criterio["citas"], ["Galicia 5.Dos.1"])
        self.assertIn("galicia", criterio["ccaa_mencionadas"])
        self.assertIn(
            "https://www.atriga.gal/es_ES/normativa", criterio["urls"]
        )
        self.assertEqual(criterio["impuestos"], ["irpf"])

    def test_criterios_de_itpajd(self) -> None:
        criterio = self._criterio("elTopeSeCompruebaSobreLaBase")
        self.assertEqual(criterio["impuestos"], ["itpajd"])
        self.assertEqual(criterio["citas"], ["Valencia 13"])

    def test_notas_con_prefijo(self) -> None:
        notas = [n for n in self.ir["notas"] if n["tipo"] == "Interpretación"]
        self.assertTrue(notas)
        escala = next(n for n in notas if "escala progresiva" in n["texto"])
        self.assertIn("tarifa por escalones", escala["texto"])
        self.assertIn("108.000 €", escala["caso"])
        self.assertIn("Ley 13/1997", escala["fuente"])
        self.assertIn("https://sede.agenciatributaria.gob.es/Sede/itpajd.html", escala["urls"])

    def test_notas_de_lista_del_docstring_de_modulo(self) -> None:
        simplificaciones = [n for n in self.ir["notas"] if n["tipo"] == "Simplificación"]
        self.assertGreaterEqual(len(simplificaciones), 3)
        galicia = next(n for n in simplificaciones if "cuantías se toman como datos" in n["texto"])
        self.assertEqual(galicia["declaracion"], "(docstring de módulo)")
        self.assertTrue(galicia["caso"])
        self.assertTrue(galicia["fuente"])

        dudas = [n for n in self.ir["notas"] if n["tipo"] == "Duda"]
        self.assertTrue(any("aritmética" in n["texto"] for n in dudas))

    def test_notas_no_arrastran_la_lista_de_no_formalizado(self) -> None:
        for nota in self.ir["notas"]:
            self.assertNotIn("no formalizado:", nota["texto"])
            self.assertFalse(nota["texto"].lstrip().startswith("-"))

    # -- mapa de artículos -----------------------------------------------------------

    def test_no_formalizado_con_motivo(self) -> None:
        motivos = {
            entrada["citas"][0]: entrada["motivo"] for entrada in self.ir["no_formalizado"]
        }
        self.assertIn("Galicia 9", motivos)
        self.assertIn("registro autonómico", motivos["Galicia 9"])
        self.assertIn("Madrid 4", motivos)

    def test_mapa_de_articulos(self) -> None:
        mapa = self.ir["mapa_articulos"]
        self.assertIn("Galicia 9", mapa["no_formalizado"])
        # La cita del criterio entra en el mapa: el repositorio la declara formalizada ahí, no
        # en una nota del docstring.
        self.assertIn("Galicia 5.Dos.1", mapa["formalizado"])
        self.assertTrue(
            all(":" in ubicacion for ubicaciones in mapa["formalizado"].values() for ubicacion in ubicaciones)
        )
        self.assertIn("Valencia 13", mapa["formalizado"])

    # -- resumen y determinismo ------------------------------------------------------

    def test_resumen_cuenta_por_impuesto(self) -> None:
        resumen = self.ir["resumen"]
        self.assertEqual(resumen["escalas"], 3)
        self.assertEqual(resumen["parametrizaciones"], 5)
        self.assertEqual(resumen["parametrizaciones_por_impuesto"]["irpf"], 3)
        self.assertEqual(resumen["parametrizaciones_por_impuesto"]["itpajd"], 2)
        self.assertEqual(resumen["ccaa_irpf"], 3)
        self.assertEqual(resumen["criterios"], 4)
        self.assertGreaterEqual(resumen["notas"], 5)
        self.assertEqual(resumen["modulos"], len(FICHEROS))

    def test_dos_ejecuciones_dan_el_mismo_json(self) -> None:
        primero = json.dumps(self.ir, ensure_ascii=False, indent=2, sort_keys=True)
        segundo = json.dumps(
            extract_lean_ir.construir_ir(self.repo), ensure_ascii=False, indent=2, sort_keys=True
        )
        self.assertEqual(primero, segundo)
        self.assertNotIn(str(self.repo), primero)

    # -- avisos para el Planner ------------------------------------------------------

    def test_avisos_por_comunidad(self) -> None:
        avisos = extract_lean_ir.avisos_planner(self.ir, ccaa="galicia")
        self.assertTrue(avisos["avisos"])
        for aviso in avisos["avisos"]:
            self.assertTrue(
                aviso["ccaa"] == "galicia" or "galicia" in aviso["ccaa_mencionadas"],
                aviso,
            )
        self.assertIn(
            "incrementoMunicipioPequenoEnPeriodosPosteriores",
            [aviso["campo"] for aviso in avisos["avisos"]],
        )
        self.assertEqual(
            [p["definicion"] for p in avisos["parametrizaciones"]], ["parametrosGalicia", "galicia"]
        )

    def test_avisos_por_impuesto(self) -> None:
        avisos = extract_lean_ir.avisos_planner(self.ir, impuesto="itpajd")
        self.assertTrue(avisos["avisos"])
        for aviso in avisos["avisos"]:
            self.assertIn("itpajd", aviso["impuestos"])
        self.assertEqual(
            sorted(p["definicion"] for p in avisos["parametrizaciones"]), ["galicia", "madrid"]
        )

    def test_avisos_sin_filtro_llevan_el_aviso_de_fuente_no_legal(self) -> None:
        avisos = extract_lean_ir.avisos_planner(self.ir)
        self.assertIn("No son fuente legal", avisos["meta"]["aviso"])
        self.assertIsNone(avisos["filtro"]["ccaa"])

    # -- utilidades ------------------------------------------------------------------

    def test_comunidad_de_identificador(self) -> None:
        casos = {
            "escalaAutonomicaCastillaYLeon": "castilla_y_leon",
            "escalaAutonomicaCastillaLaMancha": "castilla_la_mancha",
            "parametrosValencia": "comunitat_valenciana",
            "valencianaSucesiones": "comunitat_valenciana",
            "incrementoMayorDe65": None,
            "parametrosBalears": "illes_balears",
            "parametrosIPRioja": "la_rioja",
        }
        for identificador, esperado in casos.items():
            with self.subTest(identificador=identificador):
                self.assertEqual(
                    extract_lean_ir.comunidad_de_identificador(identificador), esperado
                )

    def test_citas_de_descarta_siglas_y_conserva_la_comunidad(self) -> None:
        texto = (
            "Caso: [La Rioja 32.3] y [Castilla y León 12] frente a [AEAT] y [LIRPF 74.1.2.º]; "
            "véase https://www.atriga.gal/[ATRIGA]."
        )
        self.assertEqual(
            extract_lean_ir.citas_de(texto),
            ["La Rioja 32.3", "Castilla y León 12", "LIRPF 74.1.2.º"],
        )

    def test_importes_de_las_cuatro_formas(self) -> None:
        self.assertEqual(extract_lean_ir.centimos_de({"importe_centimos": 123}), 123)
        self.assertIsNone(extract_lean_ir.centimos_de(850))
        valor = extract_lean_ir.normalizar(
            extract_lean_ir.Analizador(
                "[euros 1, eurosConCentimos 2 34, eurosC 5 6, eurosInt -7]"
            ).valor()
        )
        self.assertEqual(
            valor,
            [
                {"importe_centimos": 100},
                {"importe_centimos": 234},
                {"importe_centimos": 506},
                {"importe_centimos": -700},
            ],
        )

    def _escala(self, definicion: str) -> dict:
        return next(e for e in self.ir["escalas"] if e["definicion"] == definicion)

    def _parametros(self, definicion: str) -> dict:
        return next(p for p in self.ir["parametros"] if p["definicion"] == definicion)

    def _criterio(self, campo: str) -> dict:
        return next(c for c in self.ir["criterios"] if c["campo"] == campo)


class InterfazDeLineaDeOrdenes(unittest.TestCase):
    """La CLI: escritura del JSON, filtros y errores de uso."""

    def setUp(self) -> None:
        self._temporal = tempfile.TemporaryDirectory()
        self.base = Path(self._temporal.name)
        self.repo = construir_repositorio(self.base / "lean")
        self.salida = self.base / "ir" / "lean_ir.json"

    def tearDown(self) -> None:
        self._temporal.cleanup()

    def test_escribe_la_ir_en_el_fichero_de_salida(self) -> None:
        with redirect_stderr(io.StringIO()):
            codigo = extract_lean_ir.main(
                ["--lean-repo", str(self.repo), "--out", str(self.salida)]
            )
        self.assertEqual(codigo, 0)
        ir = json.loads(self.salida.read_text(encoding="utf-8"))
        self.assertEqual(ir["meta"]["herramienta"], "scripts/extract_lean_ir.py")
        self.assertEqual(ir["meta"]["origen"], "PabloPC05/lean-ley-espanola")

    def test_sin_out_escribe_la_ir_en_la_salida_estandar(self) -> None:
        salida = io.StringIO()
        with redirect_stdout(salida), redirect_stderr(io.StringIO()):
            codigo = extract_lean_ir.main(["--lean-repo", str(self.repo)])
        self.assertEqual(codigo, 0)
        ir = json.loads(salida.getvalue())
        self.assertEqual(ir["resumen"]["escalas"], 3)

    def test_planner_hints_por_comunidad(self) -> None:
        salida = io.StringIO()
        with redirect_stdout(salida):
            codigo = extract_lean_ir.main(
                ["--lean-repo", str(self.repo), "--planner-hints", "--ccaa", "galicia"]
            )
        self.assertEqual(codigo, 0)
        avisos = json.loads(salida.getvalue())
        self.assertEqual(avisos["filtro"]["ccaa"], "galicia")
        self.assertTrue(avisos["avisos"])

    def test_planner_hints_por_impuesto_en_fichero(self) -> None:
        salida = self.base / "pistas.json"
        codigo = extract_lean_ir.main(
            [
                "--lean-repo",
                str(self.repo),
                "--planner-hints",
                "--tax",
                "itpajd",
                "--out",
                str(salida),
            ]
        )
        self.assertEqual(codigo, 0)
        avisos = json.loads(salida.read_text(encoding="utf-8"))
        self.assertEqual(avisos["filtro"]["impuesto"], "itpajd")

    def test_ccaa_y_tax_son_excluyentes(self) -> None:
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as contexto:
            extract_lean_ir.main(
                [
                    "--lean-repo",
                    str(self.repo),
                    "--planner-hints",
                    "--ccaa",
                    "galicia",
                    "--tax",
                    "itpajd",
                ]
            )
        self.assertEqual(contexto.exception.code, 2)

    def test_ccaa_sin_planner_hints_es_un_error(self) -> None:
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as contexto:
            extract_lean_ir.main(["--lean-repo", str(self.repo), "--ccaa", "galicia"])
        self.assertEqual(contexto.exception.code, 2)

    def test_directorio_que_no_es_el_repositorio(self) -> None:
        vacio = self.base / "vacio"
        vacio.mkdir()
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as contexto:
            extract_lean_ir.main(["--lean-repo", str(vacio)])
        self.assertEqual(contexto.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
