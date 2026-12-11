"""Testing diferencial entre `lean-ley-espanola` y el backend Python de Quod.

Qué hace
========

Cruza, caso a caso, lo que el repositorio Lean `PabloPC05/lean-ley-espanola` afirma de una
magnitud con lo que el motor de Quod calcula de verdad, ejecutando `_target/python` —el backend
Python que genera `clerk build`—. Cada comparación se clasifica en una de tres clases:

| Clase | Criterio | Qué significa |
| :--- | :--- | :--- |
| `EXACT_MATCH` | diferencia 0 céntimos | coincidencia al céntimo |
| `ROUNDING_DIFF` | diferencia ≤ 2 céntimos | truncamiento del repositorio frente al redondeo de Quod (o al revés): no es una divergencia jurídica |
| `LEGAL_DISCREPANCY` | diferencia > 2 céntimos | las dos lecturas del precepto no son la misma: hay que resolverla en un `docs/ADR/` |

El umbral de 2 céntimos no es arbitrario: es la desviación máxima que la IR mide entre la cuota
que publica cada tabla del repositorio y la que resulta de su propia aritmética
(`desviacion_maxima_centimos`), es decir, lo que cuesta arrastrar el truncamiento tramo a tramo.

Qué cubre
=========

- **Tablas**: la escala autonómica de Galicia y la de Madrid, tramo a tramo (base, anchura y
  tipo), contra el `ProgressiveScale` de Quod.
- **Cuotas**: la cuota íntegra autonómica de las dos escalas en bases que caen en cada tramo,
  contra la cuota que se deduce de la tabla del repositorio.
- **Mínimos**: el mínimo del contribuyente por edad (menos de 65, de 65 a 74 y 75 o más) y el
  mínimo por descendientes por orden, en las dos comunidades.
- **Las dos discrepancias jurídicas ya conocidas de Galicia**, que el cruce debe reproducir y
  dejar documentadas:
  - `W2-GA-03` — art. 5.Dos, incremento del 20 % por municipio pequeño: el repositorio lo
    excluye de los períodos 1 y 2 (360 €) y Quod lo aplica (432 €).
  - `W2-GA-04` — art. 5.Tres.2.b): el repositorio suma la cuantía inicial (250 € + 250 € ×
    hijos = 1.000 € para tres hijos) y Quod aplica la lectura de `docs/ADR/004` §1
    (250 € + 250 € × (hijos − 2) = 500 €).

Y comprueba, con la última prueba, que **no aparece ninguna discrepancia jurídica nueva** ni en
Madrid ni en las escalas y mínimos de las dos comunidades.

Cómo se ejecuta
===============

    # 1. el clon del repositorio Lean, fuera del árbol de trabajo
    LEAN=$(mktemp -d)
    git clone --depth 1 https://github.com/PabloPC05/lean-ley-espanola.git "$LEAN/lean-ley-espanola"

    # 2. el backend Python de Quod
    LD_LIBRARY_PATH= nix develop --command clerk build

    # 3. el diferencial
    QUOD_LEAN_REPO="$LEAN/lean-ley-espanola" python3 -m pytest tests/differential -v

Sin `QUOD_LEAN_REPO` o sin `_target/python` la suite se salta entera con `pytest.skip`, para no
romper el CI, que no clona el repositorio Lean ni compila los tres backends.
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
LEAN_REPO = os.environ.get("QUOD_LEAN_REPO", "")

sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "tests" / "fuzzing"))

import extract_lean_ir  # noqa: E402  (herramienta del pipeline, no un paquete instalado)

#: Tolerancia en céntimos por debajo de la cual una diferencia es de redondeo y no jurídica.
TOLERANCIA_CENTIMOS = 2

EXACT_MATCH = "EXACT_MATCH"
ROUNDING_DIFF = "ROUNDING_DIFF"
LEGAL_DISCREPANCY = "LEGAL_DISCREPANCY"

#: Fecha de devengo de todos los casos: el ejercicio que parametrizan las dos partes.
DEVENGO = (2026, 5, 15)

#: Bases de la escala que ejercitan cada tramo de las tablas de Galicia y de Madrid.
BASES = (
    0,
    12_985_35,
    13_362_22,
    19_004_63,
    21_068_60,
    30_000_00,
    35_200_00,
    60_000_00,
    100_000_00,
)

#: Las dos discrepancias jurídicas ya descubiertas en Galicia (W2-GA-03 y W2-GA-04).
DISCREPANCIAS_CONOCIDAS = frozenset(
    {
        "W2-GA-03 · art. 5.Dos: incremento del 20 % en los períodos 1 y 2 (parto múltiple)",
        "W2-GA-04 · art. 5.Tres.2.b): familia numerosa de tres hijos",
    }
)

if not LEAN_REPO:
    pytest.skip(
        "sin QUOD_LEAN_REPO: el diferencial necesita un clon de lean-ley-espanola "
        "(git clone --depth 1 https://github.com/PabloPC05/lean-ley-espanola.git)",
        allow_module_level=True,
    )
if not (Path(LEAN_REPO) / "LeyEspanola" / "Territorial").is_dir():
    pytest.skip(
        f"QUOD_LEAN_REPO={LEAN_REPO} no parece un clon de lean-ley-espanola",
        allow_module_level=True,
    )

import _bridge  # noqa: E402  (registra el backend Python de `clerk build`)

if not _bridge.target_available():
    pytest.skip(
        "falta `_target/python`: ejecuta "
        f"`{_bridge.build_command()}` antes del diferencial",
        allow_module_level=True,
    )

_bridge.bootstrap()

from catala_runtime import (  # noqa: E402  (depende del bootstrap)
    Array,
    Bool,
    Date,
    Integer,
    Money,
    Option,
    Unit,
)


# --------------------------------------------------------------------------------------
# Clasificación
# --------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Resultado:
    """Una comparación Lean × Quod y su clase."""

    caso: str
    lean_centimos: int
    quod_centimos: int

    @property
    def diferencia(self) -> int:
        return self.quod_centimos - self.lean_centimos

    @property
    def clase(self) -> str:
        if self.diferencia == 0:
            return EXACT_MATCH
        if abs(self.diferencia) <= TOLERANCIA_CENTIMOS:
            return ROUNDING_DIFF
        return LEGAL_DISCREPANCY

    def __str__(self) -> str:
        return (
            f"{self.caso}: lean {self.lean_centimos} · quod {self.quod_centimos} "
            f"· Δ {self.diferencia:+d} céntimos · {self.clase}"
        )


def clasificar(caso: str, lean_centimos: int, quod_centimos: int) -> str:
    """Clase de una comparación, sin construir el `Resultado`."""
    return Resultado(caso, lean_centimos, quod_centimos).clase


# --------------------------------------------------------------------------------------
# Repositorio Lean y escalas
# --------------------------------------------------------------------------------------

@pytest.fixture(scope="session")
def ir() -> dict:
    """IR de `lean-ley-espanola`, la misma que consume el Planner."""
    return extract_lean_ir.construir_ir(Path(LEAN_REPO))


@pytest.fixture(scope="session")
def escala(ir: dict):
    """Escala del repositorio por nombre de definición."""

    def buscar(definicion: str) -> dict:
        return next(e for e in ir["escalas"] if e["definicion"] == definicion)

    return buscar


@pytest.fixture(scope="session")
def parametros(ir: dict):
    """Parametrización del repositorio por nombre de definición."""

    def buscar(definicion: str) -> dict:
        return next(p for p in ir["parametros"] if p["definicion"] == definicion)

    return buscar


def importe(parametros: dict, campo: str) -> int:
    """Importe en céntimos de un campo de una parametrización del repositorio."""
    valor = parametros["campos"][campo]
    if isinstance(valor, dict) and "importe_centimos" in valor:
        return int(valor["importe_centimos"])
    raise AssertionError(f"{parametros['definicion']}.{campo} no es un importe: {valor!r}")


def lista_de_importes(parametros: dict, campo: str) -> list[int]:
    """Importes en céntimos de un campo que es una lista."""
    return [int(elemento["importe_centimos"]) for elemento in parametros["campos"][campo]]


def cuota_de_la_tabla(tramos: list[dict], base_centimos: int) -> int:
    """Cuota íntegra que publica la tabla del repositorio para `base_centimos`.

    Se toma la cuota acumulada que la tabla publica para el tramo que alcanza la base y se le
    suma el exceso al tipo de ese tramo, truncando al céntimo. Es la lectura del precepto —la
    tabla del BOE es el dato—; la suma tramo a tramo sin las cuotas publicadas
    (`extract_lean_ir.cuota_acumulada`) sirve para comprobar la tabla, no para cruzarla, porque
    acumula el error de truncamiento de cada tramo anterior.
    """
    if not tramos or base_centimos < tramos[0]["hasta_centimos"]:
        return 0
    alcanzado = tramos[0]
    for tramo in tramos:
        if tramo["hasta_centimos"] <= base_centimos:
            alcanzado = tramo
        else:
            break
    exceso = base_centimos - alcanzado["hasta_centimos"]
    return alcanzado["cuota_previa_centimos"] + exceso * alcanzado["tipo_pb"] // 10000


# --------------------------------------------------------------------------------------
# Llamadas al motor de Quod (`_target/python`)
# --------------------------------------------------------------------------------------

def fecha(anio: int, mes: int = 1, dia: int = 1) -> Date:
    return Date((anio, mes, dia))


def devengo() -> Date:
    return fecha(*DEVENGO)


def disability_none():
    fiscal_types = _bridge.ccaa_module("Fiscal_types")
    return fiscal_types.DisabilityLevel(fiscal_types.DisabilityLevel.Code.None__1, Unit())


def descendiente(anio_nacimiento: int):
    """`Minimo_personal.Descendant` que genera el mínimo por descendientes.

    Sin rentas, conviviendo con el contribuyente, sin declaración propia y sin prorrateo: el
    mínimo íntegro corresponde al contribuyente, que es lo que compara el repositorio.
    """
    minimo_personal = _bridge.ccaa_module("Minimo_personal")
    return minimo_personal.Descendant(
        descendant_birth_date=fecha(anio_nacimiento),
        disability_level=disability_none(),
        requires_assistance_or_reduced_mobility=Bool(False),
        lives_with_taxpayer=Bool(True),
        non_exempt_annual_income=Money(0),
        files_declaration=Bool(False),
        declaration_income=Money(0),
        adoption_or_foster_care_increase_period=Bool(False),
        death_date=Option(None),
        taxpayers_sharing_minimum=Integer(1),
    )


def quod_galicia_cuota(base_centimos: int) -> int:
    """Cuota íntegra de la escala autonómica de Galicia, sin mínimo que repartir."""
    galicia_scale = _bridge.ccaa_module("Galicia_scale")
    salida = galicia_scale.galicia_general_scale(
        galicia_scale.GaliciaGeneralScaleIn(
            general_taxable_base_in=Money(base_centimos),
            regional_personal_and_family_allowance_in=Money(0),
            regional_minimum_in_general_base_in=Money(0),
            food_annuities_to_children_in=Money(0),
            children_entitled_to_descendants_allowance_in=Bool(False),
        )
    )
    return int(salida.regional_general_gross_tax)


def quod_madrid_cuota(base_centimos: int) -> int:
    """Cuota íntegra de la escala autonómica de Madrid, sin mínimo que repartir."""
    madrid = _bridge.ccaa_module("Madrid_regional_gross_tax")
    salida = madrid.madrid_general_scale(
        madrid.MadridGeneralScaleIn(
            general_taxable_base_in=Money(base_centimos),
            minimum_in_general_base_in=Money(0),
            food_annuities_to_children_in=Money(0),
            children_entitled_to_descendants_allowance_in=Bool(False),
        )
    )
    # La escala madrileña devuelve su propia cuota de la base general.
    return int(salida.general_base_regional_gross_tax)


def quod_tramos(nombre_modulo: str, funcion: str) -> list[dict]:
    """Tramos que Quod aplica, leídos de la escala que devuelve el propio *scope*."""
    modulo = _bridge.ccaa_module(nombre_modulo)
    if nombre_modulo == "Galicia_scale":
        entrada = modulo.GaliciaGeneralScaleIn(
            general_taxable_base_in=Money(0),
            regional_personal_and_family_allowance_in=Money(0),
            regional_minimum_in_general_base_in=Money(0),
            food_annuities_to_children_in=Money(0),
            children_entitled_to_descendants_allowance_in=Bool(False),
        )
    else:
        entrada = modulo.MadridGeneralScaleIn(
            general_taxable_base_in=Money(0),
            minimum_in_general_base_in=Money(0),
            food_annuities_to_children_in=Money(0),
            children_entitled_to_descendants_allowance_in=Bool(False),
        )
    salida = getattr(modulo, funcion)(entrada)
    tramos = []
    for bracket in salida.regional_general_scale:
        anchura = bracket.bracket_width.value
        tramos.append(
            {
                "hasta_centimos": int(bracket.bracket_floor),
                "anchura_centimos": None if anchura is None else int(anchura),
                "tipo_pb": int(Fraction(bracket.applicable_rate) * 10000),
            }
        )
    return tramos


def quod_galicia_minimo_contribuyente(edad: int) -> int:
    galicia_minimum = _bridge.ccaa_module("Galicia_minimum")
    salida = galicia_minimum.galicia_taxpayer_allowance(
        galicia_minimum.GaliciaTaxpayerAllowanceIn(
            taxpayer_birth_date_in=fecha(DEVENGO[0] - edad),
            accrual_date_in=devengo(),
        )
    )
    return int(salida.regional_taxpayer_personal_allowance)


def quod_madrid_minimo_contribuyente(edad: int) -> int:
    madrid = _bridge.ccaa_module("Madrid_taxpayer_and_ascendants_minimum")
    salida = madrid.madrid_taxpayer_personal_allowance(
        madrid.MadridTaxpayerPersonalAllowanceIn(
            taxpayer_birth_date_in=fecha(DEVENGO[0] - edad),
            accrual_date_in=devengo(),
        )
    )
    return int(salida.regional_taxpayer_personal_allowance)


def quod_galicia_minimo_descendientes(numero: int, anio_nacimiento: int = 2005) -> int:
    galicia_minimum = _bridge.ccaa_module("Galicia_minimum")
    hijos = [descendiente(anio_nacimiento + 5 * (numero - orden)) for orden in range(1, numero + 1)]
    salida = galicia_minimum.galicia_descendants_allowance(
        galicia_minimum.GaliciaDescendantsAllowanceIn(
            accrual_date_in=devengo(),
            allowance_generating_descendants_in=Array(hijos),
        )
    )
    return int(salida.regional_descendants_allowance)


def quod_madrid_minimo_descendientes(numero: int, anio_nacimiento: int = 2005) -> int:
    madrid = _bridge.ccaa_module("Madrid_descendants_minimum")
    hijos = [descendiente(anio_nacimiento + 5 * (numero - orden)) for orden in range(1, numero + 1)]
    salida = madrid.madrid_descendants_allowance(
        madrid.MadridDescendantsAllowanceIn(
            accrual_date_in=devengo(),
            allowance_generating_descendants_in=Array(hijos),
        )
    )
    return int(salida.regional_descendants_allowance)


def quod_galicia_deduccion_nacimiento(
    periodos: int, parto_multiple: bool, poblacion: int, base_menos_minimos: int = 20_000_00
) -> int:
    """Art. 5.Dos del Decreto Legislativo 1/2011 (W2-GA-03)."""
    nacimiento = _bridge.ccaa_module("Galicia_birth_deduction")
    salida = nacimiento.galicia_birth_or_adoption_deduction(
        nacimiento.GaliciaBirthOrAdoptionDeductionIn(
            periods_since_birth_or_adoption_in=Integer(periodos),
            multiple_birth_in=Bool(parto_multiple),
            child_position_among_qualifying_children_in=Integer(1),
            tax_base_minus_personal_and_family_allowance_in=Money(base_menos_minimos),
            municipality_population_in=Integer(poblacion),
            municipality_from_merger_or_incorporation_in=Bool(False),
            taxpayers_sharing_deduction_in=Integer(1),
            child_disability_level_in=disability_none(),
        )
    )
    return int(salida.birth_or_adoption_deduction)


def quod_galicia_deduccion_familia_numerosa(hijos: int, categoria_especial: bool = False) -> int:
    """Art. 5.Tres del Decreto Legislativo 1/2011 (W2-GA-04)."""
    deducciones = _bridge.ccaa_module("Galicia_family_deductions")
    salida = deducciones.galicia_children_family_deduction(
        deducciones.GaliciaChildrenFamilyDeductionIn(
            descendants_generating_allowance_in=Integer(hijos),
            large_family_title_in=Bool(True),
            large_family_special_category_in=Bool(categoria_especial),
            qualifying_children_count_in=Integer(hijos),
            taxpayer_or_descendant_disability_at_least_65_in=Bool(False),
            taxpayers_sharing_deduction_in=Integer(1),
        )
    )
    return int(salida.large_family_deduction)


# --------------------------------------------------------------------------------------
# Tablas de las escalas
# --------------------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("nombre", "modulo", "funcion", "definicion"),
    [
        ("galicia", "Galicia_scale", "galicia_general_scale", "escalaAutonomicaGalicia"),
        ("madrid", "Madrid_regional_gross_tax", "madrid_general_scale", "escalaAutonomicaMadrid"),
    ],
)
def test_la_tabla_de_la_escala_coincide_tramo_a_tramo(
    escala, nombre, modulo, funcion, definicion
) -> None:
    """La tabla que aplica Quod es la del repositorio: misma base, misma anchura y mismo tipo."""
    del_repositorio = escala(definicion)["tramos"]
    de_quod = quod_tramos(modulo, funcion)

    assert [t["hasta_centimos"] for t in de_quod] == [
        t["hasta_centimos"] for t in del_repositorio
    ], nombre
    assert [t["tipo_pb"] for t in de_quod] == [t["tipo_pb"] for t in del_repositorio], nombre

    # La anchura del tramo es la distancia hasta el siguiente; el último es abierto.
    anchuras: list[int | None] = []
    for indice, tramo in enumerate(del_repositorio):
        siguiente = (
            del_repositorio[indice + 1]["hasta_centimos"]
            if indice + 1 < len(del_repositorio)
            else None
        )
        anchuras.append(None if siguiente is None else siguiente - tramo["hasta_centimos"])
    assert [t["anchura_centimos"] for t in de_quod] == anchuras, nombre

    # La desviación de la tabla es la firma del truncamiento: cabe en la tolerancia.
    assert escala(definicion)["desviacion_maxima_centimos"] <= TOLERANCIA_CENTIMOS, nombre


# --------------------------------------------------------------------------------------
# Cuotas de las escalas
# --------------------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("nombre", "quod", "definicion"),
    [
        ("galicia", quod_galicia_cuota, "escalaAutonomicaGalicia"),
        ("madrid", quod_madrid_cuota, "escalaAutonomicaMadrid"),
    ],
)
@pytest.mark.parametrize("base", BASES)
def test_la_cuota_de_la_escala_coincide(escala, nombre, quod, definicion, base) -> None:
    """La cuota íntegra autonómica coincide con la de la tabla del repositorio."""
    del_repositorio = cuota_de_la_tabla(escala(definicion)["tramos"], base)
    de_quod = quod(base)
    resultado = Resultado(f"{nombre} · base {base} céntimos", del_repositorio, de_quod)
    assert resultado.clase in (EXACT_MATCH, ROUNDING_DIFF), str(resultado)


# --------------------------------------------------------------------------------------
# Mínimos: contribuyente por edad y descendientes por orden
# --------------------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("nombre", "quod", "definicion"),
    [
        ("galicia", quod_galicia_minimo_contribuyente, "parametrosGalicia"),
        ("madrid", quod_madrid_minimo_contribuyente, "parametrosMadrid"),
    ],
)
@pytest.mark.parametrize("edad", [30, 66, 76])
def test_el_minimo_del_contribuyente_por_edad_coincide(
    parametros, nombre, quod, definicion, edad
) -> None:
    """Art. 4 bis.Uno gallego y art. 2 madrileño, con los incrementos por edad."""
    campos = parametros(definicion)
    esperado = importe(campos, "minimoContribuyente")
    if edad >= 65:
        esperado += importe(campos, "incrementoMayorDe65")
    if edad >= 75:
        esperado += importe(campos, "incrementoMayorDe75")

    resultado = Resultado(
        f"{nombre} · mínimo del contribuyente a los {edad} años", esperado, quod(edad)
    )
    assert resultado.clase == EXACT_MATCH, str(resultado)


@pytest.mark.parametrize(
    ("nombre", "quod", "definicion"),
    [
        ("galicia", quod_galicia_minimo_descendientes, "parametrosGalicia"),
        ("madrid", quod_madrid_minimo_descendientes, "parametrosMadrid"),
    ],
)
@pytest.mark.parametrize("numero", [1, 2, 3, 4])
def test_el_minimo_por_descendientes_por_orden_coincide(
    parametros, nombre, quod, definicion, numero
) -> None:
    """La cuantía de cada orden, acumulada hasta `numero` descendientes."""
    esperado = sum(lista_de_importes(parametros(definicion), "minimoPorDescendientesPorOrden")[:numero])
    resultado = Resultado(
        f"{nombre} · mínimo por {numero} descendientes", esperado, quod(numero)
    )
    assert resultado.clase == EXACT_MATCH, str(resultado)


@pytest.mark.parametrize(
    ("nombre", "quod", "definicion"),
    [
        ("galicia", quod_galicia_minimo_descendientes, "parametrosGalicia"),
        ("madrid", quod_madrid_minimo_descendientes, "parametrosMadrid"),
    ],
)
def test_el_aumento_por_menor_de_tres_anos_coincide(parametros, nombre, quod, definicion) -> None:
    """El aumento del art. 58.2 LIRPF que cada comunidad sustituye por su cuantía."""
    campos = parametros(definicion)
    esperado = (
        lista_de_importes(campos, "minimoPorDescendientesPorOrden")[0]
        + importe(campos, "incrementoMenorDeTres")
    )
    de_quod = quod(1, anio_nacimiento=DEVENGO[0] - 2)
    resultado = Resultado(f"{nombre} · descendiente menor de tres años", esperado, de_quod)
    assert resultado.clase == EXACT_MATCH, str(resultado)


# --------------------------------------------------------------------------------------
# Las dos discrepancias jurídicas conocidas de Galicia
# --------------------------------------------------------------------------------------

def test_w2_ga_03_discrepancia_juridica_del_incremento_del_veinte_por_ciento() -> None:
    """`W2-GA-03` · art. 5.Dos: ¿el incremento del 20 % alcanza a los períodos 1 y 2?

    El repositorio lo excluye de los dos períodos siguientes al nacimiento —el párrafo del
    incremento es el último del apartado 1 y la letra b) del apartado 2 no lo reproduce, que es
    también la lectura de la Axencia Tributaria de Galicia— y Quod lo aplica a todos los períodos
    (`increment_coefficient` no mira `periods_since_birth_or_adoption`). Con base imponible menos
    mínimos de 20.000 €, primer hijo y municipio de 4.000 habitantes, la diferencia son 72 €
    sobre 360 €: 432 € frente a 360 €.
    """
    del_repositorio = 360_00
    de_quod = quod_galicia_deduccion_nacimiento(periodos=1, parto_multiple=False, poblacion=4_000)
    resultado = Resultado(
        "W2-GA-03 · art. 5.Dos: incremento del 20 % en los períodos 1 y 2 (parto múltiple)",
        del_repositorio,
        de_quod,
    )

    assert resultado.clase == LEGAL_DISCREPANCY, str(resultado)
    assert (resultado.lean_centimos, resultado.quod_centimos) == (360_00, 432_00), str(resultado)

    # En el período del nacimiento las dos lecturas coinciden: la discrepancia está en el alcance
    # temporal del incremento, no en el incremento.
    assert quod_galicia_deduccion_nacimiento(
        periodos=0, parto_multiple=False, poblacion=4_000
    ) == resultado.lean_centimos * 12 // 10

    # La misma divergencia, en el tramo superior de la letra a), son 300 € frente a 360 €.
    tramo_superior = Resultado(
        "W2-GA-03 · art. 5.Dos en el tramo superior (25.000 €)",
        300_00,
        quod_galicia_deduccion_nacimiento(
            periodos=1, parto_multiple=False, poblacion=4_000, base_menos_minimos=25_000_00
        ),
    )
    assert (tramo_superior.lean_centimos, tramo_superior.quod_centimos) == (300_00, 360_00)
    assert tramo_superior.clase == LEGAL_DISCREPANCY

    # Sin incremento (municipio grande) no hay diferencia en ningún período: el desacuerdo es
    # del incremento, no de la cuantía base.
    assert clasificar(
        "W2-GA-03 · período 1 en municipio grande",
        300_00,
        quod_galicia_deduccion_nacimiento(
            periodos=1, parto_multiple=False, poblacion=20_000, base_menos_minimos=25_000_00
        ),
    ) == EXACT_MATCH


def test_w2_ga_04_discrepancia_juridica_de_la_familia_numerosa_de_tres_hijos() -> None:
    """`W2-GA-04` · art. 5.Tres.2.b): ¿250 € más 250 € por hijo, o 250 € por hijo?

    El repositorio lee «250 euros adicionales por cada hijo» como la cuantía de la letra a) más
    250 € por cada hijo (tres hijos, 1.000 €), y Quod aplica la decisión de `docs/ADR/004` §1:
    la cuantía de la letra a) más 250 € por cada hijo **que excede de dos** (tres hijos, 500 €).
    """
    del_repositorio = 250_00 + 250_00 * 3
    de_quod = quod_galicia_deduccion_familia_numerosa(hijos=3)
    resultado = Resultado(
        "W2-GA-04 · art. 5.Tres.2.b): familia numerosa de tres hijos",
        del_repositorio,
        de_quod,
    )

    assert resultado.clase == LEGAL_DISCREPANCY, str(resultado)
    assert (resultado.lean_centimos, resultado.quod_centimos) == (1_000_00, 500_00), str(resultado)


# --------------------------------------------------------------------------------------
# Barrido completo: ninguna discrepancia jurídica nueva
# --------------------------------------------------------------------------------------

def test_no_aparece_ninguna_discrepancia_juridica_nueva(parametros, escala) -> None:
    """Todas las comparaciones del cruce, clasificadas; solo las dos conocidas divergen.

    Este es el veredicto del diferencial: si una escala, un mínimo o un caso de Madrid empieza a
    separarse más de dos céntimos, la prueba falla y nombra el caso.
    """
    comparaciones: list[Resultado] = []

    for nombre, quod, definicion in (
        ("galicia", quod_galicia_cuota, "escalaAutonomicaGalicia"),
        ("madrid", quod_madrid_cuota, "escalaAutonomicaMadrid"),
    ):
        for base in BASES:
            comparaciones.append(
                Resultado(
                    f"{nombre} · cuota sobre base {base} céntimos",
                    cuota_de_la_tabla(escala(definicion)["tramos"], base),
                    quod(base),
                )
            )

    for nombre, contribuyente, descendientes, definicion in (
        (
            "galicia",
            quod_galicia_minimo_contribuyente,
            quod_galicia_minimo_descendientes,
            "parametrosGalicia",
        ),
        (
            "madrid",
            quod_madrid_minimo_contribuyente,
            quod_madrid_minimo_descendientes,
            "parametrosMadrid",
        ),
    ):
        campos = parametros(definicion)
        for edad in (30, 66, 76):
            esperado = importe(campos, "minimoContribuyente")
            if edad >= 65:
                esperado += importe(campos, "incrementoMayorDe65")
            if edad >= 75:
                esperado += importe(campos, "incrementoMayorDe75")
            comparaciones.append(
                Resultado(
                    f"{nombre} · mínimo del contribuyente a los {edad} años",
                    esperado,
                    contribuyente(edad),
                )
            )
        for numero in (1, 2, 3, 4):
            esperado = sum(
                lista_de_importes(campos, "minimoPorDescendientesPorOrden")[:numero]
            )
            comparaciones.append(
                Resultado(
                    f"{nombre} · mínimo por {numero} descendientes",
                    esperado,
                    descendientes(numero),
                )
            )

    comparaciones.append(
        Resultado(
            "W2-GA-03 · art. 5.Dos: incremento del 20 % en los períodos 1 y 2 (parto múltiple)",
            360_00,
            quod_galicia_deduccion_nacimiento(periodos=1, parto_multiple=False, poblacion=4_000),
        )
    )
    comparaciones.append(
        Resultado(
            "W2-GA-04 · art. 5.Tres.2.b): familia numerosa de tres hijos",
            250_00 + 250_00 * 3,
            quod_galicia_deduccion_familia_numerosa(hijos=3),
        )
    )

    juridicas = {
        comparacion.caso for comparacion in comparaciones if comparacion.clase == LEGAL_DISCREPANCY
    }
    assert juridicas == set(DISCREPANCIAS_CONOCIDAS), "\n".join(
        str(comparacion) for comparacion in comparaciones
    )

    # Ninguna diferencia de redondeo se sale del céntimo: donde no hay lectura distinta, el
    # truncamiento del repositorio y el redondeo de Quod están a la vista pero acotados.
    redondeos = [c for c in comparaciones if c.clase == ROUNDING_DIFF]
    assert all(abs(c.diferencia) <= TOLERANCIA_CENTIMOS for c in redondeos)
