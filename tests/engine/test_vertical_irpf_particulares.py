"""Cobertura de enrutamiento territorial sobre los scopes auditados de Catala."""

from __future__ import annotations

from dataclasses import replace

import pytest

import bridge
import irpf_ccaa
import vertical_facts as facts
import vertical_irpf as irpf
from vertical_support import requires_backend

pytestmark = [pytest.mark.synthetic_non_decisional, requires_backend]


TERRITORIES = ("AN", "AR", "AS", "CN", "CB", "CM", "CL", "CT", "EX", "GA", "MD", "MC")


@pytest.mark.parametrize("residence", TERRITORIES)
def test_cada_comunidad_ejecuta_su_cierre_y_tiene_paridad_python_c(synthetic_case, residence):
    case = replace(synthetic_case, person=replace(synthetic_case.person, residence=residence))
    python_result = irpf.assess(case)
    c_result = bridge.evaluate(case)

    assert python_result.value("regional_net_tax_liability") is not None
    assert c_result.value("regional_net_tax_liability") == python_result.value("regional_net_tax_liability")
    assert c_result.value("modelo100_final_tax_due") == python_result.value("modelo100_final_tax_due")
    assert f"({residence})" in " ".join(python_result.notes)
    assert c_result.terms[1].evidence[0].backend == "c"


@pytest.mark.parametrize("residence", ("PV", "NC", "CV", "LR", "IB", "", "comun"))
def test_territorios_sin_cierre_publican_fuera_de_alcance(synthetic_case, residence):
    case = replace(synthetic_case, person=replace(synthetic_case.person, residence=residence))
    with pytest.raises(irpf.FactsIncomplete, match="no se emite cuota"):
        irpf.assess(case)


def test_registro_incluye_las_doce_ccaa_auditadas():
    assert irpf_ccaa.supported_residences() == TERRITORIES
    assert len(irpf_ccaa.ROUTES) == 12

