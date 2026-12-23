"""Puente `ctypes` al backend C de `clerk build` (Oleada 3, `engine/bridge.py`).

Lo que se comprueba, y por qué vale:

1. **Contra el golden de la AEAT.** `Employment_net.NetEmploymentIncome` ejecutado desde Python sobre
   `_target/c` devuelve los 838,00 € del caso práctico del capítulo 3 del Manual 2025, con la
   reducción del art. 18 entrando por su contrato (W1-02 → W1-03) y no tecleada en el test:
   20.300 − 3.060 − 9.100 − 7.302.
2. **Paridad con el backend de Python.** El mismo *scope* y el mismo perfil dan la misma cifra por
   `_target/python` y por `_target/c`. Es la única forma de afirmar que el puente ejecuta el modelo
   y no una lectura distinta de los mismos bytes.
3. **Perfil completo en C.** `evaluate()` recorre la cadena del Modelo 100 (`Modelo100StateReturn`)
   y el cierre autonómico gallego sobre el `.so` y devuelve el mismo `Assessment`, con evidencia
   `backend="c"`, que el backend de Python.
4. **Firma leída del compilador.** La lista de entradas del *scope* sale del `.h` generado; una
   entrada desconocida o ausente se rechaza con su nombre, sin ejecutar nada.

Estos casos son sintéticos y **no decisionales**: no cierran cobertura ni acreditan exactitud fiscal.
"""

from __future__ import annotations

import ctypes
import os
import shutil
import subprocess
import sys
from datetime import date

import pytest

import bridge
import vertical_catala as vc
import vertical_facts as facts
import vertical_irpf as irpf
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional]


def _missing_c_backend() -> str:
    if not bridge.available("lirpf_2026"):
        return (
            "hace falta el backend C: `LD_LIBRARY_PATH= nix develop --command "
            f"scripts/clerk_slot.sh clerk build && make -C _target/c` ({bridge.build_command()})"
        )
    return ""


requires_c = pytest.mark.skipif(bool(_missing_c_backend()), reason=_missing_c_backend())


def _net_employment(kind: str = "c"):  # noqa: ANN001 - helper de dos backends
    """Ejecuta `NetEmploymentIncome` con las cifras del caso práctico del Manual 2025."""
    backend = bridge if kind == "c" else vc
    package = "lirpf_2026"
    return backend.run(
        "Employment_net",
        "NetEmploymentIncome",
        package,
        gross_employment_income=backend.money(20_300_00),
        irregular_work_reduction=backend.money(3_060_00),
        deductible_employment_expenses=backend.money(9_100_00),
        employment_income_reduction=backend.money(7_302_00),
    )


# --------------------------------------------------------------------------- #
# Análisis de la firma generada (sin backend)
# --------------------------------------------------------------------------- #


def test_struct_body_joins_wrapped_statements() -> None:
    header = """
typedef struct EmploymentNet__NetEmploymentIncome_in {
  CATALA_MONEY
  EmploymentNet__gross_employment_income_in;
  CATALA_BOOL EmploymentNet__active_worker_in;
} EmploymentNet__NetEmploymentIncome_in;
"""
    statements = bridge._struct_body(header, "EmploymentNet__NetEmploymentIncome_in")
    assert statements == [
        "CATALA_MONEY EmploymentNet__gross_employment_income_in",
        "CATALA_BOOL EmploymentNet__active_worker_in",
    ]


def test_classify_splits_type_and_name() -> None:
    assert bridge._classify("CATALA_MONEY EmploymentNet__gross_employment_income_in") == (
        "EmploymentNet__gross_employment_income_in",
        "CATALA_MONEY",
    )
    assert bridge._classify(
        "const FiscalTypes__DisabilityLevel * EmploymentNet__disability_level_in"
    ) == ("EmploymentNet__disability_level_in", "const FiscalTypes__DisabilityLevel *")


def test_kind_maps_the_types_of_the_compiler() -> None:
    assert bridge._kind("CATALA_MONEY") == "money"
    assert bridge._kind("CATALA_BOOL") == "boolean"
    assert bridge._kind("CATALA_INT") == "integer"
    assert bridge._kind("CATALA_DEC") == "decimal"
    assert bridge._kind("CATALA_DATE") == "date"
    assert bridge._kind("const CATALA_ARRAY(CATALA_MONEY)") == "array:money"
    assert bridge._kind("const CATALA_OPTION(CATALA_INT)") == "option:integer"
    assert bridge._kind("const FiscalTypes__ForalTerritory*") == (
        "enum:FiscalTypes__ForalTerritory"
    )
    assert bridge._kind("void*").startswith("unsupported:")


def test_lgss_headers_expose_recursive_struct_array_kinds() -> None:
    assert bridge._kind(
        "const CATALA_ARRAY(SsRetaContribution__SsRetaBracket*)", "lgss_2026"
    ) == "array:struct:SsRetaContribution__SsRetaBracket"
    assert bridge._kind(
        "const CATALA_ARRAY(SsContributionQuota__SsContingencyRate*)", "lgss_2026"
    ) == "array:struct:SsContributionQuota__SsContingencyRate"


def test_is_pointer_rejects_a_struct_by_value() -> None:
    assert bridge._is_pointer("CATALA_MONEY")
    assert bridge._is_pointer("const CATALA_ARRAY(CATALA_MONEY)")
    assert bridge._is_pointer("const FiscalTypes__DisabilityLevel*")
    assert not bridge._is_pointer("FiscalTypes__DisabilityLevel")


def test_mangle_and_snake_follow_the_compiler() -> None:
    assert bridge._mangle("Employment_net") == "EmploymentNet"
    assert bridge._mangle("Filing_obligation_and_modelo100") == "FilingObligationAndModelo100"
    assert bridge._snake("NetEmploymentIncome") == "net_employment_income"


def test_enum_labels_come_from_the_catala_source() -> None:
    enum = bridge.EnumType("Fiscal_types", "DisabilityLevel")
    assert enum.labels() == ("None", "Between33And65", "AtLeast65")


def test_unknown_enum_is_rejected() -> None:
    with pytest.raises(bridge.ScopeError, match="no declara la enumeración"):
        bridge.EnumType("Fiscal_types", "NoExiste").labels()


def test_enum_value_needs_a_declared_label() -> None:
    enum = bridge.EnumType("Fiscal_types", "DisabilityLevel")
    with pytest.raises(bridge.ScopeError, match="no tiene la variante"):
        bridge.enum(enum, "Disabled")


# --------------------------------------------------------------------------- #
# Valores del runtime (hace falta `libcatala.so`)
# --------------------------------------------------------------------------- #


@requires_c
def test_money_and_decimal_roundtrip_through_the_runtime() -> None:
    result = _net_employment("c")
    assert int(result.net_employment_income) == 838_00

    # La fracción exacta del runtime, sin `float`: 15/100 se lee tal cual.
    amount = bridge.decimal("0.15")
    assert amount.pointer
    text = bridge._mpq_text(amount.pointer)
    assert text in ("3/20", "15/100")


@requires_c
def test_option_none_is_the_runtime_global() -> None:
    absent = bridge.option(None)
    some = bridge.option(bridge.money(1))
    assert absent.pointer != some.pointer
    assert ctypes.addressof(ctypes.c_int.in_dll(bridge.runtime_library(), "catala_none")) == (
        absent.pointer
    )


@requires_c
def test_array_keeps_its_elements_alive() -> None:
    values = [bridge.money(100), bridge.money(200)]
    wrapped = bridge.array(values)
    struct = bridge._Array.from_address(wrapped.pointer)
    assert struct.size == 2
    assert len(wrapped.keepalive) == 3  # la estructura, el vector y los valores


# --------------------------------------------------------------------------- #
# Ejecución de un *scope* sobre el `.so`
# --------------------------------------------------------------------------- #


@requires_c
def test_scope_spec_comes_from_the_generated_header() -> None:
    spec = bridge.scope_spec("Employment_net", "NetEmploymentIncome")
    assert spec.function == "EmploymentNet__net_employment_income"
    assert spec.input_names == (
        "gross_employment_income",
        "irregular_work_reduction",
        "deductible_employment_expenses",
        "employment_income_reduction",
    )
    assert spec.outputs == (("net_employment_income", "money"),)


@requires_c
def test_net_employment_income_reproduces_the_aeat_golden_case() -> None:
    assert int(_net_employment("c").net_employment_income) == 838_00


@requires_c
def test_unknown_input_is_rejected_with_its_name() -> None:
    with pytest.raises(bridge.ScopeError, match="entradas desconocidas: overtime"):
        bridge.run(
            "Employment_net",
            "NetEmploymentIncome",
            "lirpf_2026",
            gross_employment_income=bridge.money(1),
            irregular_work_reduction=bridge.money(0),
            deductible_employment_expenses=bridge.money(0),
            employment_income_reduction=bridge.money(0),
            overtime=bridge.money(0),
        )


@requires_c
def test_missing_input_is_rejected_with_its_name() -> None:
    with pytest.raises(bridge.ScopeError, match="faltan entradas"):
        bridge.run(
            "Employment_net",
            "NetEmploymentIncome",
            "lirpf_2026",
            gross_employment_income=bridge.money(1),
        )


@requires_c
def test_enum_output_is_read_by_label() -> None:
    result = bridge.run(
        "Business_direct_estimation",
        "DirectEstimationEligibility",
        "lirpf_2026",
        real_estate_leasing=bridge.boolean(False),
        full_time_employee_for_leasing=bridge.boolean(False),
        objectively_estimated=bridge.boolean(True),
        net_turnover_previous_year=bridge.money(10_000_00),
        renounces_simplified_modality=bridge.boolean(False),
        normal_modality_used_for_any_activity=bridge.boolean(False),
    )
    assert result.estimation_method == "Objective"
    assert result.direct_estimation_modality == "Normal"
    assert result.simplified_modality_applies.value is False


def test_lirpf_package_for_year_fails_closed() -> None:
    assert bridge.lirpf_package_for_year(2025) == "lirpf_2025"
    assert bridge.lirpf_package_for_year(2026) == "lirpf_2026"
    assert vc.lirpf_package_for_year(2025) == "lirpf_2025"
    assert vc.lirpf_package_for_year(2026) == "lirpf_2026"
    with pytest.raises(ValueError, match="ejercicio IRPF no soportado"):
        bridge.lirpf_package_for_year(2024)
    with pytest.raises(ValueError, match="ejercicio IRPF no soportado"):
        vc.lirpf_package_for_year(2027)


@requires_c
@requires_backend
def test_2025_savings_scale_runs_in_python_and_c() -> None:
    package = vc.lirpf_package_for_year(2025)
    inputs_python = {
        "savings_taxable_base": vc.money(30_000_000),
        "minimum_in_savings_base": vc.money(0),
    }
    inputs_c = {
        "savings_taxable_base": bridge.money(30_000_000),
        "minimum_in_savings_base": bridge.money(0),
    }
    python_result = vc.run("State_gross_tax_2025", "StateSavingsScale2025", package, **inputs_python)
    c_result = bridge.run("State_gross_tax_2025", "StateSavingsScale2025", package, **inputs_c)
    assert int(python_result.savings_base_gross_tax) == 3_594_000
    assert int(c_result.savings_base_gross_tax) == 3_594_000


@requires_c
@requires_backend
def test_enum_input_gives_the_same_result_in_both_backends() -> None:
    """Misma entrada con una enumeración (`disability_level`) por los dos caminos."""
    money_inputs = dict(
        gross_employment_income=20_300_00,
        irregular_work_reduction=3_060_00,
        social_security_contributions=3_600_00,
        passive_rights_deductions=0,
        orphan_school_contributions=0,
        union_fees=0,
        professional_college_fees=0,
        legal_defence_expenses=0,
    )
    boolean_inputs = dict(
        active_worker=True,
        requires_assistance_or_reduced_mobility=False,
        unemployed_registered_at_employment_office=False,
        relocation_requires_change_of_residence=False,
    )
    c_result = bridge.run(
        "Employment_net",
        "DeductibleEmploymentExpenses",
        "lirpf_2026",
        disability_level=bridge.enum(
            getattr(bridge.module("Fiscal_types", "lirpf_2026"), "DisabilityLevel"),
            "Between33And65",
        ),
        relocation_period_offset=bridge.option(None),
        **{name: bridge.money(value) for name, value in money_inputs.items()},
        **{name: bridge.boolean(value) for name, value in boolean_inputs.items()},
    )
    python_result = vc.run(
        "Employment_net",
        "DeductibleEmploymentExpenses",
        "lirpf_2026",
        disability_level=vc.enum(
            getattr(vc.module("Fiscal_types", "lirpf_2026"), "DisabilityLevel"), "Between33And65"
        ),
        relocation_period_offset=vc.option(None),
        **{name: vc.money(value) for name, value in money_inputs.items()},
        **{name: vc.boolean(value) for name, value in boolean_inputs.items()},
    )
    for output in (
        "deductible_employment_expenses",
        "other_deductible_expenses",
        "expenses_excluding_other_expenses",
    ):
        assert int(getattr(c_result, output)) == int(getattr(python_result, output)), output


@requires_c
@requires_backend
def test_struct_arrays_and_nested_struct_inputs_match_python() -> None:
    """Implemented Catala quota scope consumes an array of nested rate structures and enums."""
    py_rate_type = vc.module("Ss_contribution_quota", "lgss_2026").SsContingencyRate
    py_rates = [py_rate_type(
        contingency=vc.enum(vc.module("Ss_contribution_quota", "lgss_2026").SsSocialSecurityContingency, "CommonContingencies"),
        employer_rate=vc.decimal("0.15"), employee_rate=vc.decimal("0.15"),
        applies_to_overtime_remuneration=vc.boolean(False),
    )]
    py_result = vc.run(
        "Ss_contribution_quota", "SsGeneralRegimeContributionQuota", "lgss_2026",
        contribution_base=vc.money(1_000_00), overtime_remuneration=vc.money(100_00),
        contingency_rates=vc.array(py_rates),
    )
    c_rate = bridge.structure(
        "Ss_contribution_quota", "SsContingencyRate", "lgss_2026",
        contingency=bridge.enum(bridge.module("Ss_contribution_quota", "lgss_2026").SsSocialSecurityContingency, "CommonContingencies"),
        employer_rate=bridge.decimal("0.15"), employee_rate=bridge.decimal("0.15"),
        applies_to_overtime_remuneration=bridge.boolean(False),
    )
    c_result = bridge.run(
        "Ss_contribution_quota", "SsGeneralRegimeContributionQuota", "lgss_2026",
        contribution_base=bridge.money(1_000_00), overtime_remuneration=bridge.money(100_00),
        contingency_rates=bridge.array([c_rate]),
    )
    for output in ("employer_contribution", "employee_contribution", "total_contribution"):
        assert int(getattr(c_result, output)) == int(getattr(py_result, output)), output


# --------------------------------------------------------------------------- #
# Perfil completo: Modelo 100 estatal + cierre autonómico
# --------------------------------------------------------------------------- #


def _profile() -> facts.Case:
    """Perfil con rentas del trabajo, capital mobiliario y una transmisión de participaciones."""
    return facts.synthetic_case()


@requires_c
@requires_backend
def test_full_profile_matches_the_python_backend() -> None:
    case = _profile()
    on_python = irpf.assess(case)
    on_c = bridge.evaluate(case)
    left = {name: (run.value, run.rate_text) for name, run in on_python.values.items()}
    right = {name: (run.value, run.rate_text) for name, run in on_c.values.items()}
    assert right == left


@requires_c
def test_full_profile_publishes_the_modelo100_and_the_regional_close() -> None:
    assessment = bridge.evaluate(_profile())
    # El integrador del art. 96 y el cierre gallego salen del `.so`, no de una copia en Python.
    for name in (
        "modelo100_final_tax_due",
        "modelo100_state_gross_tax",
        "modelo100_total_net_tax_liability",
        "regional_net_tax_liability",
        "regional_savings_gross_tax",
    ):
        run = assessment.values[name]
        assert run.value is not None, name
        assert run.evidence("prueba del puente").backend == "c"
    # Art. 79: la cuota líquida total es la estatal más la autonómica.
    assert int(assessment.value("modelo100_total_net_tax_liability")) == int(
        assessment.value("modelo100_state_net_tax_liability")
    ) + int(assessment.value("regional_net_tax_liability"))


@requires_c
def test_free_releases_the_runtime_heap_and_keeps_the_read_values() -> None:
    result = _net_employment("c")
    value = int(result.net_employment_income)
    bridge.free()
    assert value == 838_00


# --------------------------------------------------------------------------- #
# Enlace: los `.so` generados no llevan `rpath`, el puente los reenlaza
# --------------------------------------------------------------------------- #


@pytest.mark.skipif(
    not (shutil.which("make") and (shutil.which("cc") or shutil.which("gcc"))),
    reason="hace falta `make` y un compilador de C (nix develop)",
)
def test_build_relinks_the_library_with_a_rpath_to_the_target_directory(tmp_path) -> None:
    """Los `.so` de `clerk build` se enlazan contra `libcatala.so` sin `rpath`; `_build` la añade.

    Se comprueba en un **proceso nuevo** y desde otro directorio con `LD_LIBRARY_PATH` vacío: en el
    propio proceso el cargador ya tiene el `.so` en caché y el fallo quedaría oculto.
    """
    if not (bridge.C_DIR / "lirpf_2026").is_dir():
        pytest.skip(_missing_c_backend())
    bridge._build("lirpf_2026")
    library = bridge.C_DIR / "lirpf_2026.so"
    assert library.is_file()
    environment = {key: value for key, value in os.environ.items() if key != "LD_LIBRARY_PATH"}
    done = subprocess.run(
        [sys.executable, "-c", "import ctypes, sys; ctypes.CDLL(sys.argv[1])", str(library)],
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert done.returncode == 0, done.stderr
    bridge._libraries.pop("lirpf_2026", None)
    assert int(_net_employment("c").net_employment_income) == 838_00
