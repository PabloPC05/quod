"""Contratos HTTP de las verticales de empresa de 2026. Importes en céntimos de euro."""

from datetime import date
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class _EmpresaModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


NonNegative = Annotated[int, Field(ge=0)]
Fraction = Annotated[str, Field(pattern=r"^(?:0(?:\.[0-9]+)?|1(?:\.0+)?)$", max_length=32)]
_VAT_RATES = (0, 400, 1000, 2100)
VatRate = Annotated[int, Field(json_schema_extra={"enum": list(_VAT_RATES)})]
CalendarDate = Annotated[list[Annotated[int, Field(ge=1, le=2026)]], Field(min_length=3, max_length=3)]


class EmpresaTrace(_EmpresaModel):
    module: str = Field(description="Nombre del módulo Catala ejecutado.")
    scope: str = Field(description="Nombre del scope Catala ejecutado.")
    path: str = Field(description="Ruta relativa de la fuente Catala en el repositorio.")
    sha256: str = Field(pattern=r"^[a-f0-9]{64}$", description="SHA-256 hexadecimal de la fuente.")
    coverage_state: str = Field(description="Estado del módulo en docs/COVERAGE.md.")
    calls: int = Field(gt=0, description="Número de ejecuciones de este scope en la petición.")


class _Result(_EmpresaModel):
    year: Literal[2026] = Field(2026, description="Ejercicio de la simulación, año natural.")
    unit: Literal["EUR_cent"] = Field("EUR_cent", description="Unidad monetaria, céntimos de euro.")
    trace: list[EmpresaTrace] = Field(min_length=1, description="Evidencia ordenada por scope Catala.")


class Iva303Request(_EmpresaModel):
    """Régimen general trimestral en territorio común con un único tipo por liquidación."""

    scope: Literal["vat_quarter"] = Field("vat_quarter", description="RIVA art. 71.3. Régimen trimestral, código.")
    quarter: int = Field(ge=1, le=4, description="RIVA art. 71.3. Trimestre natural de 2026, ordinal 1 a 4.")
    rate_bps: VatRate = Field(description="LIVA arts. 90 y 91. Tipo de las operaciones en puntos básicos.")
    sales: list[NonNegative] = Field(default_factory=list, description="LIVA art. 78. Bases de ventas interiores, céntimos.")
    own_use: NonNegative = Field(0, description="LIVA art. 79.Tres. Base del autoconsumo, céntimos.")
    intra_eu: list[NonNegative] = Field(default_factory=list, description="LIVA art. 82. Bases de adquisiciones intracomunitarias, céntimos.")
    domestic_purchases: list[NonNegative] = Field(default_factory=list, description="LIVA art. 92.Uno.1.º. Bases de compras interiores deducibles, céntimos.")
    imports: NonNegative = Field(0, description="LIVA arts. 83 y 92. Base de importaciones deducibles, céntimos.")
    sales_adjustments: list[int] = Field(default_factory=list, description="LIVA arts. 80 y 89. Ajustes de bases repercutidas, céntimos con signo.")
    purchase_adjustments: list[int] = Field(default_factory=list, description="LIVA art. 114. Ajustes de bases deducibles, céntimos con signo.")
    prior_invoice_received: NonNegative = Field(0, description="LIVA art. 99.Cuatro. Base de factura anterior recibida, céntimos.")
    undercharged_purchase: NonNegative = Field(0, description="LIVA art. 94.Tres. Base con repercusión insuficiente, céntimos.")
    invoiced_rate_bps: VatRate | None = Field(None, description="LIVA arts. 90, 91 y 94.Tres. Tipo facturado en puntos básicos, por defecto el general de la petición.")
    surcharge_subset: NonNegative = Field(0, description="LIVA art. 160. Parte de la base con recargo de equivalencia, céntimos.")
    surcharge_bps: NonNegative | None = Field(None, description="LIVA art. 161. Recargo a contrastar con Catala, puntos básicos.")
    exports: NonNegative | None = Field(None, description="LIVA art. 21. Exportaciones exentas, céntimos.")
    carry: NonNegative | None = Field(None, description="LIVA art. 99.Cinco. Saldo a compensar anterior, céntimos.")
    apply_credit: bool = Field(False, description="LIVA art. 99.Cinco. Aplicar el saldo pendiente, booleano.")
    confirmar_exportacion: bool = Field(False, description="LIVA art. 164.Uno.6.º. Incluir el borrador local del 303, booleano. Sin presentación.")

    @model_validator(mode="after")
    def check_rates(self):
        for rate in (self.rate_bps, self.invoiced_rate_bps):
            if rate is not None and rate not in _VAT_RATES:
                raise ValueError("Tipo de IVA no cubierto por la vertical")
        return self


class Iva303Values(_EmpresaModel):
    domestic_output: int = Field(description="LIVA arts. 90 y 91. Cuota interior devengada, céntimos.")
    output_correction: int = Field(description="LIVA art. 89. Rectificación repercutida, céntimos.")
    intra_eu_output: int = Field(description="LIVA art. 82. Cuota intracomunitaria, céntimos.")
    surcharge: int = Field(description="LIVA art. 161. Cuota de recargo, céntimos.")
    domestic_input: int = Field(description="LIVA art. 92.Uno.1.º. Cuota interior soportada, céntimos.")
    import_input: int = Field(description="LIVA art. 92.Uno.2.º. Cuota de importación, céntimos.")
    input_correction: int = Field(description="LIVA art. 114. Rectificación deducible, céntimos.")
    prior_invoice_input: int = Field(description="LIVA art. 99.Cuatro. Cuota de factura anterior, céntimos.")
    undercharged_input: int = Field(description="LIVA art. 94.Tres. Cuota efectivamente repercutida, céntimos.")
    accrued: int = Field(description="LIVA art. 99.Uno. Total devengado, céntimos.")
    deductible: int = Field(description="LIVA art. 99.Uno. Total deducible, céntimos.")
    result: int = Field(description="LIVA art. 99. Resultado con signo, céntimos.")
    before_credit: int = Field(description="LIVA art. 99.Uno. Saldo anterior a compensaciones, céntimos.")
    amount_to_pay: int = Field(description="LIVA art. 99. Ingreso, céntimos.")
    amount_to_compensate: int = Field(description="LIVA art. 99.Cinco. Saldo a compensar, céntimos.")
    amount_to_refund: int = Field(description="LIVA art. 115. Devolución, céntimos.")
    filing_deadline_day: int = Field(description="RIVA art. 71.4. Vencimiento, día del mes.")


class Iva303Draft(_Result):
    model: Literal["303"] = Field(description="LIVA art. 164.Uno.6.º. Código de modelo.")
    status: Literal["borrador_parcial"] = Field(description="RIVA art. 71. Estado del borrador local.")
    quarter: int = Field(description="RIVA art. 71.3. Trimestre natural, ordinal.")
    boxes: dict[str, int | str | None] = Field(description="LIVA arts. 90, 91, 99 y 161. Casillas en céntimos o porcentajes, null si faltan datos.")
    values: Iva303Values = Field(description="LIVA art. 99 y RIVA art. 71. Cuotas y saldos en céntimos, vencimiento en días del mes.")
    gaps: list[str] = Field(description="RIVA art. 71. Límites del cálculo, lista de conceptos.")


class Iva303Response(Iva303Draft):
    borrador: Iva303Draft | None = Field(description="LIVA art. 164.Uno.6.º. Exportación JSON trazable del 303 solo con confirmación.")


class Autonomos130Request(_EmpresaModel):
    """Estimación directa sin pagos previos a descontar ni deducción por vivienda."""

    gross_business_income_cents: NonNegative = Field(description="LIRPF arts. 27 y 28. Ingresos íntegros anuales, céntimos.")
    deductible_business_expenses_cents: NonNegative = Field(0, description="LIRPF art. 30.2. Gastos deducibles cuantificados, céntimos.")
    net_income_before_provisions_cents: int | None = Field(None, description="LIRPF art. 30.2.4.ª. Neto previo para el desglose de provisiones, céntimos.")
    estimation_method: Literal["normal", "simplified"] = Field("simplified", description="LIRPF art. 30.1. Modalidad de estimación directa, código.")
    opts_for_art_26_reduction: bool = Field(False, description="LIRPF art. 32.2 y RIRPF art. 26.1. Opción de reducción, booleano.")
    professional_activity: bool = Field(True, description="RIRPF art. 109.2. Actividad profesional, booleano.")
    withheld_percentage: Fraction = Field("0", description="RIRPF art. 109.2. Proporción de ingresos sujetos a retención del año anterior, fracción decimal textual 0 a 1.")
    withheld_cents: NonNegative = Field(0, description="RIRPF art. 110.3.a. Retenciones e ingresos a cuenta acumulados, céntimos.")
    quarter_net_income_cents: int = Field(description="LIRPF art. 101.11.a y RIRPF art. 110.1.a. Neto acumulado hasta el trimestre, céntimos.")
    prior_year_net_income_cents: int = Field(description="RIRPF art. 110.3.c. Rendimiento neto del año previo, céntimos.")
    social_security_contributions_cents: NonNegative = Field(0, description="LGSS art. 308.1.c. Cotizaciones y mutualidades deducidas, céntimos.")
    reduced_deduction_worker: bool = Field(False, description="LGSS arts. 305.2.b/e y 308.1.c. Deducción genérica reducida, booleano.")
    days_registered: int = Field(365, ge=0, le=365, description="LGSS art. 308.1.c. Alta en 2026, días.")
    annual_period_months: int = Field(12, ge=1, le=12, description="LGSS art. 308.1.c. Periodo regularizado, meses.")
    chosen_base_cents: NonNegative | None = Field(None, description="LGSS art. 308.1.a. Base mensual elegida, céntimos, mínimo del tramo por defecto.")
    ex_officio_registration: bool = Field(False, description="LGSS art. 308.1.a. Alta de oficio, booleano.")
    provisional_contribution_base_cents: NonNegative | None = Field(None, description="LGSS art. 308.1.c. Base provisional mensual, céntimos.")
    provisional_monthly_quota_cents: NonNegative | None = Field(None, description="LGSS art. 308.1.c. Cuota provisional mensual, céntimos.")
    provisional_quota_paid_in_voluntary_period: bool = Field(True, description="LGSS art. 308.1.c. Pago provisional en plazo, booleano.")
    income_tax_return_filed_with_declared_income: bool = Field(True, description="LGSS art. 308.1.c. IRPF presentado con rendimientos, booleano.")
    general_regime_group_7_minimum_base_cents: NonNegative | None = Field(None, description="LGSS art. 308.1.a. Base mínima del grupo 7, céntimos mensuales.")
    reduced_quota_eligible: bool = Field(False, description="LETA art. 38 ter.1. Derecho ya acreditado a cuota reducida, booleano.")
    registration_date: CalendarDate | None = Field(None, description="LETA art. 38 ter.1. Alta efectiva, lista de año, mes y día.")
    reference_date: CalendarDate | None = Field(None, description="LETA art. 38 ter.2. Fecha de referencia, lista de año, mes y día.")
    severe_disability_gender_violence_or_terrorism_victim: bool = Field(False, description="LETA art. 38 ter.10. Periodos ampliados, booleano.")
    annual_minimum_interprofessional_wage_cents: NonNegative | None = Field(None, description="LETA art. 38 ter.2. SMI anual, céntimos.")
    prior_natural_year_income_below_interprofessional_wage: bool | None = Field(None, description="LETA art. 38 ter.2. Rendimiento anterior inferior al SMI, booleano.")
    second_period_spans_two_natural_years: bool = Field(False, description="LETA art. 38 ter.2. Segundo periodo repartido en dos años, booleano.")
    monthly_reduced_quota_cents: NonNegative | None = Field(None, description="LETA art. 38 ter.1. Cuota reducida, céntimos mensuales.")
    monthly_reduced_quota_from_twenty_fifth_month_cents: NonNegative | None = Field(None, description="LETA art. 38 ter.10. Cuota desde el mes 25, céntimos mensuales.")
    months_of_second_period_affected_by_reduction: NonNegative = Field(0, description="LETA art. 38 ter.2. Meses del segundo periodo afectados por reducción.")
    iva_sales_taxable_base_cents: NonNegative = Field(0, description="LIVA arts. 78 y 90. Base de ventas al tipo general, céntimos.")
    iva_deductible_vat_cents: NonNegative = Field(0, description="LIVA art. 92. IVA deducible, céntimos.")
    iva_pending_compensation_cents: NonNegative = Field(0, description="LIVA art. 99.Cinco. Compensación pendiente, céntimos.")
    iva_taxpayer_opts_for_refund: bool = Field(False, description="LIVA art. 115. Opción de devolución ejercida, booleano.")
    iva_refund_option_available: bool = Field(False, description="LIVA art. 115. Opción de devolución disponible, booleano.")

    @model_validator(mode="after")
    def check_reduced_period(self):
        if self.reduced_quota_eligible and (not self.registration_date or not self.reference_date):
            raise ValueError("La cuota reducida requiere fechas de alta y referencia")
        for value in (self.registration_date, self.reference_date):
            if value:
                date(*value)
        if self.reference_date and self.reference_date[0] != 2026:
            raise ValueError("El ejercicio de referencia debe ser 2026")
        if self.registration_date and self.reference_date and self.registration_date > self.reference_date:
            raise ValueError("El alta no puede ser posterior a la referencia")
        return self


class Autonomos130Values(_EmpresaModel):
    reta_computable_income: int = Field(description="LGSS art. 308.1.c. Rendimiento computable, céntimos.")
    reta_generic_deduction: int = Field(description="LGSS art. 308.1.c. Deducción genérica, céntimos.")
    reta_net_computable_income: int = Field(description="LGSS art. 308.1.c. Neto computable, céntimos.")
    reta_monthly_average: int = Field(description="LGSS art. 308.1.a. Promedio mensual, céntimos.")
    reta_reduced_table_applies: bool = Field(description="LGSS art. 308.1.a. Tabla reducida aplicable, booleano.")
    reta_contribution_base: int = Field(description="LGSS art. 308.1.a. Base de cotización mensual, céntimos.")
    reta_monthly_quota: int = Field(description="LGSS art. 308.1.b y LETA art. 38 ter. Cuota mensual, céntimos.")
    reta_reduced_quota_regularisation_applies: bool = Field(description="LETA art. 38 ter. Regularización de cuota reducida, booleano.")
    reta_definitive_base: int = Field(description="LGSS art. 308.1.c. Base definitiva mensual, céntimos.")
    reta_definitive_monthly_quota: int = Field(description="LGSS art. 308.1.c. Cuota definitiva mensual, céntimos.")
    reta_regularisation_difference: int = Field(description="LGSS art. 308.1.c. Diferencia anual con signo, céntimos.")
    reta_amount_due: int = Field(description="LGSS art. 308.1.c. Importe a ingresar, céntimos.")
    reta_refund_due: int = Field(description="LGSS art. 308.1.c. Importe a devolver, céntimos.")
    irpf_activity_net_income: int = Field(description="LIRPF art. 30. Rendimiento neto de actividad, céntimos.")
    irpf_simplified_expenses: int | None = Field(None, description="LIRPF art. 30.2.4.ª. Gastos de difícil justificación si constan, céntimos.")
    mod130_obliged: bool = Field(description="RIRPF art. 109. Obligación de pago, booleano.")
    mod130_payment: int = Field(description="RIRPF art. 110. Pago fraccionado, céntimos.")
    iva_accrued_quota: int = Field(description="LIVA art. 90. IVA devengado, céntimos.")
    iva_303_settlement_result: int = Field(description="LIVA art. 99. Resultado del periodo, céntimos.")
    iva_303_amount_to_pay: int = Field(description="LIVA art. 99. Ingreso, céntimos.")
    iva_303_amount_to_compensate: int = Field(description="LIVA art. 99.Cinco. Saldo a compensar, céntimos.")
    iva_303_amount_to_refund: int = Field(description="LIVA art. 115. Devolución, céntimos.")


class Autonomos130Response(_Result):
    model: Literal["130"] = Field(description="LIRPF art. 101.11. Código de modelo.")
    status: Literal["borrador_parcial"] = Field(description="RIRPF art. 111. Estado del borrador local.")
    boxes: dict[str, int | None] = Field(description="RIRPF art. 110. Casillas en céntimos, null si no hay importe publicado.")
    values: Autonomos130Values = Field(description="LIRPF arts. 30 y 101.11, LGSS art. 308 y LIVA art. 99. Importes en céntimos e indicadores booleanos.")


class _Socio(_EmpresaModel):
    birth_date: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$", description="LIRPF arts. 57 y 61.3. Nacimiento del socio, fecha AAAA-MM-DD.")
    residence: Literal["AN", "AR", "AS", "CN", "CB", "CM", "CL", "CT", "EX", "GA", "MD", "MC", "CV", "IB", "LR"] = Field(description="LIRPF art. 72. Residencia habitual, código de comunidad de régimen común.")
    net_turnover_previous_period_cents: NonNegative = Field(description="LIS arts. 29.1 y 101. Cifra de negocios del ejercicio previo, céntimos.")
    entity_meets_article_101: bool = Field(description="LIS art. 101. Entidad de reducida dimensión, booleano.")
    entity_is_newly_created: bool = Field(description="LIS art. 29.1. Entidad de nueva creación, booleano.")
    positive_base_period_ordinal: NonNegative = Field(description="LIS art. 29.1. Periodo de base positiva, ordinal o cero si no procede.")
    entity_is_asset_holding: bool = Field(description="LIS art. 5.2. Entidad patrimonial, booleano.")


class SociosSlRequest(_Socio):
    """SL de ejercicio natural, sin ajustes fiscales, BIN, nivelación, tributación mínima ni deducciones."""

    salary_grid_cents: list[NonNegative] = Field(min_length=1, description="LIRPF art. 17 y LSC art. 217. Sueldos brutos anuales a comparar, céntimos.")
    annual_profit_before_salary_cents: NonNegative = Field(description="LIS art. 10.3. Resultado anual previo al sueldo, céntimos.")
    share_capital_cents: int = Field(gt=0, description="LSC arts. 4 y 273.2. Capital social, céntimos.")
    legal_reserve_balance_cents: NonNegative = Field(description="LSC art. 274. Saldo de reserva legal, céntimos.")
    net_assets_cents: int = Field(description="LSC art. 273.2. Patrimonio neto, céntimos.")
    prior_year_losses_cents: NonNegative = Field(description="LSC art. 273.2. Pérdidas de ejercicios anteriores, céntimos.")
    freely_disposable_reserves_cents: NonNegative = Field(description="LSC art. 273.2. Reservas de libre disposición, céntimos.")
    research_and_development_assets_cents: NonNegative = Field(description="LSC art. 273.3. Gastos de I+D activados, céntimos.")
    participation_share: Fraction = Field(description="LSC art. 275.1 y LGSS art. 305.2.b. Participación, fracción decimal textual 0 a 1.")
    effective_control_family_holds_half: bool = Field(description="LGSS art. 305.2.b. Control familiar de al menos la mitad, booleano.")
    effective_control_presumptions_rebutted: bool = Field(description="LGSS art. 305.2.b. Presunciones desvirtuadas, booleano.")
    effective_control_admin_proves: bool = Field(description="LGSS art. 305.2.b. Control acreditado por la Administración, booleano.")
    is_director: bool = Field(description="LGSS art. 305.2.b y LSC art. 217. Administrador con dirección y gerencia, booleano.")
    remuneration_system_set_in_bylaws: bool = Field(description="LSC art. 217.1. Sistema retributivo estatutario, booleano.")
    annual_director_remuneration_maximum_cents: NonNegative = Field(description="LSC art. 217.3. Máximo anual aprobado en junta, céntimos.")
    reta_chosen_base_cents: NonNegative = Field(description="LGSS art. 308.1.a. Base mensual elegida, céntimos.")
    reta_group7_minimum_base_cents: NonNegative = Field(description="LGSS art. 308.1.a. Base mensual mínima del grupo 7, céntimos.")
    reta_days_registered: int = Field(365, ge=0, le=365, description="LGSS art. 308.1.c. Días en alta del ejercicio.")


class SalaryDividendRow(_EmpresaModel):
    salary_cents: int = Field(description="LIRPF art. 17. Sueldo anual, céntimos.")
    dividend_cents: int = Field(description="LSC art. 273. Dividendo total distribuido, céntimos.")
    partner_dividend: int = Field(description="LSC art. 275. Dividendo del socio, céntimos.")
    reta_control: bool = Field(description="LGSS art. 305.2.b. Inclusión por control efectivo, booleano.")
    reta_computable_income: int = Field(description="LGSS art. 308.1.c. Rendimiento computable, céntimos.")
    reta_monthly_quota: int = Field(description="LGSS art. 308.1.b. Cuota mensual, céntimos.")
    reta_annual_quota: int = Field(description="LGSS art. 308.1.b. Cuota anual, céntimos.")
    lis_taxable_base: int | None = Field(description="LIS art. 10. Base imponible, céntimos.")
    lis_tax_rate: str = Field(description="LIS art. 29. Tipo único del motor en fracción textual, sin valor de tipo único para escalas.")
    lis_gross_tax: int | None = Field(description="LIS art. 30.1. Cuota íntegra, céntimos.")
    lis_net_tax: int | None = Field(description="LIS art. 30.2. Cuota líquida, céntimos.")
    lsc_distributable_profit: int = Field(description="LSC art. 273.2. Beneficio distribuible, céntimos.")
    lsc_distribution_permitted: bool = Field(description="LSC art. 273.3. Disponibilidad de reservas para I+D, booleano.")
    lsc_office_gratuitous: bool = Field(description="LSC art. 217.1. Cargo gratuito, booleano.")
    lsc_remuneration_within_maximum: bool = Field(description="LSC art. 217.3. Respeto del máximo, booleano.")
    lsc_blocked: bool = Field(description="LSC arts. 217 y 273. Bloqueo mercantil, booleano.")
    irpf_total: int = Field(description="LIRPF art. 67 y 77. Cuota líquida total del socio, céntimos.")
    combined_tax_cents: int = Field(description="LIS art. 30, LGSS art. 308 y LIRPF arts. 67 y 77. Carga conjunta, céntimos.")
    partner_net_cash_cents: int | None = Field(description="LIRPF arts. 17 y 25. Caja anual del socio, céntimos si el comparador la determina.")


class SociosSlResponse(_Result):
    rows: list[SalaryDividendRow] = Field(description="LSC arts. 217 y 275. Una fila por sueldo en el orden recibido.")
    optimum_salary_cents: int | None = Field(description="LIRPF art. 17. Sueldo factible que maximiza caja, céntimos si consta.")
    optimum_net_cash_cents: int | None = Field(description="LIRPF arts. 17 y 25. Caja anual máxima, céntimos si consta.")
    warning: str = Field(description="LSC arts. 217 y 273. Límites del comparador experimental, texto.")


class LisInstalmentRequest(_EmpresaModel):
    """Modelo 202 ordinario, 100 % Estado, sin complementaria ni especialidades de la DA 14.ª."""

    net_turnover_previous_twelve_months_cents: NonNegative = Field(description="LIS art. 40.3. Cifra de negocios de los doce meses anteriores, céntimos.")
    entity_under_article_29_4_or_5: bool = Field(description="LIS arts. 29.4, 29.5 y 40.1. Entidad excluida, booleano.")
    period_instalment_option_exercised: bool = Field(description="LIS art. 40.3. Opción censal vigente, booleano.")
    prior_period_gross_tax_cents: int | None = Field(None, description="LIS art. 40.2. Cuota íntegra del último periodo vencido completada a doce meses, céntimos.")
    prior_period_deductions_and_bonuses_cents: int | None = Field(None, description="LIS art. 40.2. Deducciones y bonificaciones previas, céntimos.")
    prior_period_withholdings_and_payments_on_account_cents: int | None = Field(None, description="LIS art. 40.2. Retenciones e ingresos a cuenta previos, céntimos.")
    partial_period_taxable_base_cents: int | None = Field(None, description="LIS art. 40.3. Base acumulada de 3, 9 u 11 meses o periodo equivalente, céntimos.")
    applicable_tax_rate: Fraction | None = Field(None, description="LIS arts. 29 y 40.3. Tipo único aplicable, fracción decimal textual 0 a 1.")
    period_bonuses_cents: int | None = Field(None, description="LIS art. 40.3. Bonificaciones acumuladas, céntimos.")
    withholdings_and_payments_on_account_cents: int | None = Field(None, description="LIS art. 40.3. Retenciones e ingresos a cuenta acumulados, céntimos.")
    prior_instalments_of_the_period_cents: int | None = Field(None, description="LIS art. 40.3. Pagos fraccionados previos del ejercicio, céntimos.")


class LisInstalmentResponse(_Result):
    model: Literal["202"] = Field("202", description="LIS art. 40. Código del modelo.")
    instalment_payment_required: bool = Field(description="LIS art. 40.1. Obligación de pago, booleano.")
    period_instalment_modality_compulsory: bool = Field(description="LIS art. 40.3. Modalidad obligatoria sobre base, booleano.")
    period_instalment_modality_applies: bool = Field(description="LIS art. 40.3. Modalidad sobre base aplicable, booleano.")
    instalment_payment_amount_cents: int | None = Field(description="LIS arts. 40.2 y 40.3. Pago con signo en céntimos, null si no hay obligación.")
    boxes: dict[str, int] = Field(description="LIS art. 40. Casillas calculables de la modalidad aplicable, céntimos.")


class CargaTotalRequest(_Socio):
    """Persona física y SL en territorio común durante el año natural 2026."""

    salary_cents: NonNegative = Field(description="LIRPF art. 17. Sueldo anual exigible y cobrado al cierre, céntimos.")
    dividend_cents: NonNegative = Field(description="LIRPF art. 25.1.a. Dividendos del socio, céntimos.")
    social_security_cents: NonNegative = Field(description="LIRPF art. 19.2.a. Cotizaciones del socio ya acreditadas, céntimos.")
    withholding_cents: NonNegative = Field(description="LIRPF art. 99. Retenciones del trabajo, céntimos.")
    is_director: bool = Field(description="LIRPF art. 17.2.e. Retribución de administrador, booleano.")
    accounting_result_cents: int = Field(description="LIS art. 10.3. Resultado contable de la SL tras el sueldo, céntimos.")
    adjustments_certified_complete: bool = Field(description="LIS art. 10.3. Se acredita la ausencia de ajustes extracontables, booleano.")
    reversal_of_non_deductible_expense_applies: bool = Field(description="LIS arts. 11.5 y 11.6. Procede reversión, booleano.")
    prior_period_loss_offset_cents: NonNegative = Field(description="LIS art. 26.1. Bases negativas compensadas, céntimos.")
    loss_offset_limit_certified: bool = Field(description="LIS art. 26.1. Límite de compensación acreditado, booleano.")
    entity_applies_article_105: bool = Field(description="LIS art. 105. Reserva de nivelación, booleano.")
    net_tax_adjustments_certified_nil: bool = Field(description="LIS art. 30.2. Ausencia acreditada de bonificaciones y deducciones, booleano.")
    entity_subject_to_article_30_bis: bool = Field(description="LIS art. 30 bis. Tributación mínima aplicable, booleano.")


class CargaTerm(_EmpresaModel):
    actor: str = Field(description="LIRPF art. 8 y LIS art. 7. Código del sujeto.")
    exercise: int = Field(description="LIRPF art. 12 y LIS art. 27. Ejercicio, año.")
    tax: str = Field(description="LIRPF art. 67 y LIS art. 30. Concepto del perímetro, código.")
    state: Literal["determined", "conditional", "unavailable", "not_applicable"] = Field(description="Estado de determinación del concepto, código.")
    amount_cents: int | None = Field(description="LIRPF arts. 67 y 77 y LIS art. 30. Importe en céntimos o null si se desconoce o no procede.")
    reason: str = Field(description="Motivo de ausencia o indisponibilidad, texto.")
    condition: str = Field(description="Condición pendiente de acreditar, texto.")


class CargaTotalResponse(_Result):
    terms: list[CargaTerm] = Field(description="LIRPF arts. 67 y 77 y LIS art. 30. Conceptos por sujeto y ejercicio.")
    subtotal_cents: int = Field(description="LIRPF arts. 67 y 77 y LIS art. 30. Solo términos cuantificados, céntimos.")
    total_cents: int | None = Field(description="LIRPF arts. 67 y 77 y LIS art. 30. Total en céntimos o null si queda algún término pendiente.")
    recommendation_blockers: list[str] = Field(description="Motivos del motor que impiden recomendar, lista de textos.")


EMPRESA_SCHEMAS_CATALOG = {
    "/v1/iva/303/liquidar": {
        "impuesto": "IVA", "norma": "LIVA arts. 90, 91 y 99, RIVA art. 71",
        "cobertura_esperada": {"Iva_period_settlement": "validado_aeat"},
    },
    "/v1/autonomos/130/liquidar": {
        "impuesto": "IRPF y RETA", "norma": "LIRPF arts. 30 y 101.11, RIRPF art. 110, LGSS art. 308",
        "cobertura_esperada": {"Withholdings": "auditado", "Ss_reta_contribution": "auditado"},
    },
    "/v1/sociedades/socios-sl/liquidar": {
        "impuesto": "IS, IRPF y RETA", "norma": "LIS art. 30, LSC arts. 217 y 273, LIRPF arts. 17 y 25, LGSS art. 308",
        "cobertura_esperada": {"Lis_net_tax": "auditado", "Lsc_dividend_distribution": "auditado"},
    },
    "/v1/sociedades/pago-fraccionado-202/liquidar": {
        "impuesto": "IS", "norma": "LIS art. 40",
        "cobertura_esperada": {"Lis_instalment_payment": "validado_aeat"},
    },
    "/v1/carga-total/evaluar": {
        "impuesto": "Carga total", "norma": "LIRPF arts. 67 y 77, LIS art. 30",
        "cobertura_esperada": {"Lis_net_tax": "auditado"},
    },
}
