"""Regresiones de la auditoría de `engine/` sobre la ruta Pazos: hallazgos #3, #5 y #6.

Cada prueba reproduce el fallo exacto de la auditoría:

- #3: `residence="MD"` pasaba `gaps()` con cero incidencias y la cadena ejecutaba igualmente los
  módulos de Galicia, publicando una cuota autonómica gallega para un residente en Madrid.
- #6: `if self.company.unlisted and self.transmission is not None` se saltaba la validación con una
  sociedad cotizada, y `total_units <= 0` se aceptaba (`if t.total_units and …`).
- #5: en el canal factura `with_general_increment` sumaba al bruto pero el IRPF lee la renta neta de
  actividad, y el marginal salía en 0 % artificial.

Todo es sintético y ninguna prueba cierra cobertura.
"""

from __future__ import annotations

import dataclasses
from fractions import Fraction

import pytest

import vertical_delta as delta
import vertical_facts as facts
import vertical_irpf as irpf
import vertical_report as report_module
import vertical_states as states
from vertical_support import requires_backend

pytestmark = pytest.mark.synthetic_non_decisional

IRPF_TAXES = ("irpf_estatal", "irpf_autonomico")


def _with_residence(case: facts.Case, residence: str) -> facts.Case:
    return dataclasses.replace(case, person=dataclasses.replace(case.person, residence=residence))


def _irpf_terms(report: report_module.Report) -> list[states.Term]:
    return [t for t in report.terms if t.tax in IRPF_TAXES and t.exercise == report.case.exercise]


def _blocking(case: facts.Case, field: str) -> list[facts.FactGap]:
    return [
        g for g in case.gaps() if g.field == field and set(IRPF_TAXES) & set(g.blocks)
    ]


# --------------------------------------------------------------------------- #
# #3 — Restricción territorial
# --------------------------------------------------------------------------- #


def test_galicia_sigue_siendo_el_unico_territorio_soportado(synthetic_case):
    assert facts.SUPPORTED_IRPF_RESIDENCES == ("GA",)
    assert not _blocking(synthetic_case, "person.residence")


@pytest.mark.parametrize("residence", ["MD", "comun", "ga-minuscula", "CT"])
def test_otra_residencia_es_una_incidencia_explicita(synthetic_case, residence):
    case = _with_residence(synthetic_case, residence)
    gaps = _blocking(case, "person.residence")
    assert gaps, "una residencia no cableada no puede pasar `gaps()` sin incidencias"
    # La cuota estatal también depende de la gallega (ajuste del art. 56.3): se bloquean las dos.
    assert set(gaps[0].blocks) == set(IRPF_TAXES)
    assert residence in gaps[0].why


@pytest.mark.parametrize("residence", ["MD", "comun", ""])
def test_la_cadena_se_niega_a_aplicar_normativa_gallega(synthetic_case, residence):
    case = _with_residence(synthetic_case, residence)
    with pytest.raises(irpf.FactsIncomplete):
        irpf.assess(case)


@requires_backend
def test_residente_en_madrid_nunca_publica_cuota_gallega(synthetic_case):
    case = _with_residence(synthetic_case, "MD")
    report = report_module.build(case)
    terms = _irpf_terms(report)
    assert {t.tax for t in terms} == set(IRPF_TAXES)
    for term in terms:
        assert term.state is states.State.UNAVAILABLE
        assert term.amount_cents is None
        assert "person.residence" in term.reason
        # Sin evidencia de Galicia: ningún término cita un *scope* autonómico gallego.
        assert not any("Galicia" in e.module for e in term.evidence)
    assert not report.marginal, "sin cadena ejecutada no hay delta marginal"
    assert not any(
        t.state is states.State.DETERMINED and t.tax == "irpf_autonomico" for t in report.terms
    )


def test_la_cadena_gallega_directa_no_se_ejecuta_con_otra_residencia(synthetic_case, monkeypatch):
    """Defensa en profundidad: ni siquiera se llama a un *scope* antes de negarse."""

    def _no_scope(*args, **kwargs):  # pragma: no cover - solo corre si el guardián falla
        raise AssertionError("se ejecutó un scope de Catala con una residencia no soportada")

    monkeypatch.setattr(irpf.vc, "run", _no_scope)
    with pytest.raises(irpf.FactsIncomplete):
        irpf.assess(_with_residence(synthetic_case, "MD"))


# --------------------------------------------------------------------------- #
# #6 — Sociedad cotizada y participaciones inválidas
# --------------------------------------------------------------------------- #


def test_una_sociedad_cotizada_bloquea_la_transmision(synthetic_case):
    listed = dataclasses.replace(synthetic_case.company, unlisted=False)
    case = dataclasses.replace(synthetic_case, company=listed)
    gaps = _blocking(case, "company.unlisted")
    assert gaps
    assert set(gaps[0].blocks) == set(IRPF_TAXES)
    with pytest.raises(irpf.FactsIncomplete, match="company.unlisted"):
        irpf.assess(case)


def test_una_sociedad_cotizada_sin_transmision_no_se_bloquea(synthetic_case):
    """El bloqueo es de la ruta de transmisión del art. 37.1.b), no de la sociedad en sí."""
    listed = dataclasses.replace(synthetic_case.company, unlisted=False)
    case = dataclasses.replace(synthetic_case, company=listed, transmission=None)
    assert not _blocking(case, "company.unlisted")


@pytest.mark.parametrize(
    ("units", "total_units", "field"),
    [
        (1_000, 0, "transmission.total_units"),
        (1_000, -10_000, "transmission.total_units"),
        (0, 10_000, "transmission.units"),
        (-5, 10_000, "transmission.units"),
        (10_001, 10_000, "transmission.units"),
    ],
)
def test_participaciones_invalidas_bloquean(synthetic_case, units, total_units, field):
    transmission = dataclasses.replace(
        synthetic_case.transmission, units=units, total_units=total_units
    )
    case = synthetic_case.with_transmission(transmission)
    assert _blocking(case, field)
    with pytest.raises(irpf.FactsIncomplete, match=field.replace(".", r"\.")):
        irpf.assess(case)


def test_el_limite_de_participaciones_validas_no_bloquea(synthetic_case):
    transmission = dataclasses.replace(synthetic_case.transmission, units=10_000, total_units=10_000)
    case = synthetic_case.with_transmission(transmission)
    assert not _blocking(case, "transmission.units")
    assert not _blocking(case, "transmission.total_units")


@requires_backend
@pytest.mark.parametrize("variant", ["cotizada", "total_units_cero"])
def test_el_informe_no_publica_determined_fuera_de_alcance(synthetic_case, variant):
    if variant == "cotizada":
        case = dataclasses.replace(
            synthetic_case, company=dataclasses.replace(synthetic_case.company, unlisted=False)
        )
    else:
        case = synthetic_case.with_transmission(
            dataclasses.replace(synthetic_case.transmission, total_units=0)
        )
    terms = _irpf_terms(report_module.build(case))
    assert {t.tax for t in terms} == set(IRPF_TAXES)
    for term in terms:
        assert term.state is states.State.UNAVAILABLE
        assert term.amount_cents is None


# --------------------------------------------------------------------------- #
# #5 — Marginal del canal factura / actividad profesional
# --------------------------------------------------------------------------- #


def test_el_incremento_del_canal_factura_llega_a_la_renta_neta():
    case = facts.invoice_case()
    assert case.compensation.gross_cents == 13_000_00
    bumped = delta.with_general_increment(case, 100_000)
    assert bumped.compensation.gross_cents == 14_000_00
    assert bumped.business_income_cents == case.business_income_cents + 100_000
    assert bumped.business_income_cents == 13_000_00


def test_el_incremento_del_canal_nomina_sigue_siendo_solo_el_bruto(synthetic_case):
    bumped = delta.with_general_increment(synthetic_case, 100_000)
    assert bumped.compensation.gross_cents == synthetic_case.compensation.gross_cents + 100_000
    assert bumped.business_income_cents == synthetic_case.business_income_cents


def test_canal_factura_sin_renta_neta_no_inventa_base():
    case = dataclasses.replace(facts.invoice_case(), business_income_cents=None)
    with pytest.raises(ValueError, match="renta neta"):
        delta.with_general_increment(case, 100_000)


@requires_backend
def test_marginal_de_factura_13000_a_14000_no_es_cero_artificial():
    case = facts.invoice_case()
    (general,) = delta.marginal(case, 100_000, ("general_income",))
    assert general.increment_cents == 100_000
    estatal, autonomico = general.rate("irpf_estatal"), general.rate("irpf_autonomico")
    assert estatal is not None and autonomico is not None
    assert estatal > 0 and autonomico > 0
    total = general.total_rate()
    assert total is not None and Fraction(0) < total < Fraction(1)

    # Las dos ejecuciones reflejan la renta neta del incremento (no solo el bruto).
    baseline = irpf.assess(case)
    candidate = irpf.assess(delta.with_general_increment(case, 100_000))
    assert candidate.value("general_tax_base") == baseline.value("general_tax_base") + 100_000

    # Mismo resultado que declarar directamente 13.000 de renta neta: el marginal es la diferencia.
    direct = irpf.assess(dataclasses.replace(case, business_income_cents=13_000_00))
    base = {t.tax: t.amount_cents for t in baseline.terms}
    direct_by_tax = {t.tax: t.amount_cents for t in direct.terms}
    for tax in IRPF_TAXES:
        point = next(p for p in general.points if p.tax == tax)
        assert point.baseline_cents == base[tax]
        assert point.candidate_cents == direct_by_tax[tax]
