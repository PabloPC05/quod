"""Paridad de los cierres autonómicos reales para las 15 CCAA de régimen común."""

from __future__ import annotations

import pytest

import bridge
import irpf_ccaa
import vertical_catala as python_backend

pytestmark = pytest.mark.synthetic_non_decisional

COMMON_REGIME = (
    "AN", "AR", "AS", "CB", "CL", "CM", "CN", "CT", "CV", "EX", "GA", "IB", "LR", "MD", "MC",
)
GENERAL_BASES_CENTS = (1_800_000, 3_500_000, 7_500_000)
STATE_MINIMUM_CENTS = 5_550_000


def _evaluate(backend, code: str, general_cents: int, savings_cents: int = 0):
    def money(cents: int):
        value = backend.money(cents)
        if backend is bridge:
            return backend.Money(cents, value.pointer)
        return value

    return irpf_ccaa.evaluate(
        code,
        general_taxable_base=money(general_cents),
        savings_taxable_base=money(savings_cents),
        state_personal_and_family_allowance=money(STATE_MINIMUM_CENTS),
        regional_personal_and_family_allowance=money(STATE_MINIMUM_CENTS),
        backend=backend,
    )[1]


def test_registro_cubre_las_quince_ccaa_de_regimen_comun_y_todas_responden():
    assert set(irpf_ccaa.supported_residences()) == set(COMMON_REGIME)
    assert len(irpf_ccaa.ROUTES) == 15

    for code in COMMON_REGIME:
        result = _evaluate(python_backend, code, 3_500_000)
        assert int(result.regional_net_tax_liability) >= 0, code


@pytest.mark.parametrize("code", COMMON_REGIME)
@pytest.mark.parametrize("general_cents", GENERAL_BASES_CENTS)
def test_paridad_exacta_python_c_en_tres_bases_generales(code: str, general_cents: int):
    python_result = _evaluate(python_backend, code, general_cents)
    c_result = _evaluate(bridge, code, general_cents)

    assert int(c_result.regional_net_tax_liability) == int(python_result.regional_net_tax_liability), code
    assert int(c_result.regional_general_gross_tax) == int(python_result.regional_general_gross_tax), code
    assert int(c_result.regional_savings_gross_tax) == int(python_result.regional_savings_gross_tax), code


@pytest.mark.parametrize("code", ("IB", "LR"))
@pytest.mark.parametrize("general_cents", GENERAL_BASES_CENTS)
def test_paridad_python_c_con_base_del_ahorro_positiva(code: str, general_cents: int):
    savings_cents = 8_000_000
    python_result = _evaluate(python_backend, code, general_cents, savings_cents)
    c_result = _evaluate(bridge, code, general_cents, savings_cents)

    assert int(python_result.regional_savings_gross_tax) > 0
    assert int(c_result.regional_savings_gross_tax) == int(python_result.regional_savings_gross_tax)
    assert int(c_result.regional_net_tax_liability) == int(python_result.regional_net_tax_liability)
