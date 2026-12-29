"""Contratos de los borradores de 2026 y de las firmas del catálogo Catala."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, JsonValue, model_validator


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


Amount = Annotated[int, Field(ge=0)]
Share = Annotated[str, Field(pattern=r"^(0(\.[0-9]+)?|1(\.0+)?)$", max_length=64)]
Digest = Annotated[str, Field(pattern="^[0-9a-f]{64}$")]
Region = Literal["state", "madrid", "galicia", "andalucia"]


class Patrimonio714Request(_Strict):
    """IP con escala estatal e ITSGF. Importes en céntimos. LIP = Ley 19/1991 (BOE-A-1991-14392)."""

    assets_cents: Amount = Field(description="Bienes y derechos sin las valoraciones desglosadas que se suman aparte. Art. 9 Ley 19/1991.")
    debts_cents: Amount = Field(0, description="Deudas deducibles. Arts. 9 y 25 LIP.")
    real_charges_cents: Amount = Field(0, description="Cargas y gravámenes reales. Art. 9.Dos.b LIP.")
    attributed_share: Share = Field("1", description="Fracción atribuida en ITSGF. Art. 3.Siete Ley 38/2022 y art. 7 LIP.")
    ip_exempt_minimum_cents: Amount = Field(70_000_000, description="Mínimo exento aplicable. Art. 28 LIP.")
    taxpayer_is_non_resident_under_personal_obligation: bool = Field(False, description="No residente por obligación personal. Art. 30.3 LIP.")
    regional_ip_tax_bonus_cents: Amount = Field(0, description="Bonificación autonómica ya determinada. Art. 47.1.c y 47.2 Ley 22/2009.")
    irpf_gross_tax_cents: Amount = Field(0, description="Cuota íntegra del IRPF. Art. 31.Uno LIP y art. 3.Doce Ley 38/2022.")
    irpf_general_base_cents: int = Field(0, description="Base imponible general del IRPF. Art. 31.Uno LIP.")
    irpf_savings_base_cents: int = Field(0, description="Base imponible del ahorro. Art. 31.Uno.a LIP.")
    long_term_gains_cents: Amount = Field(0, description="Saldo positivo excluido del ahorro. Art. 31.Uno.a LIP.")
    irpf_tax_on_long_term_gains_cents: Amount = Field(0, description="Cuota del IRPF correspondiente al saldo excluido. Art. 31.Uno.a LIP.")
    assets_not_producing_irpf_cents: Amount = Field(0, description="Bienes improductivos a efectos del IRPF. Art. 31.Uno.b LIP.")
    ip_tax_on_nonproducing_assets_cents: Amount = Field(0, description="Cuota de IP por bienes improductivos. Art. 31.Uno.b LIP.")
    itsgf_tax_on_nonproducing_assets_cents: Amount = Field(0, description="Cuota de ITSGF por bienes improductivos. Art. 3.Doce Ley 38/2022.")
    foreign_tax_paid_cents: Amount = Field(0, description="Impuesto satisfecho en el extranjero. Art. 32 LIP y art. 3.Trece Ley 38/2022.")
    foreign_taxed_base_cents: Amount = Field(0, description="Parte de la base liquidable gravada fuera de España. Art. 32 LIP.")
    ceuta_assets_cents: Amount = Field(0, description="Activos bonificables en Ceuta o Melilla. Art. 33 LIP y art. 3.Catorce Ley 38/2022.")
    total_computable_assets_cents: Amount | None = Field(None, description="Total computable para el prorrateo de Ceuta y Melilla. Art. 33 LIP.")
    joint_filing: bool = Field(False, description="Tributación conjunta en IRPF. Art. 31.Dos LIP.")
    family_ip_gross_tax_cents: list[Amount] = Field(default_factory=list, description="Cuotas íntegras individuales de IP de la familia. Art. 31.Dos LIP.")
    family_itsgf_gross_tax_cents: list[Amount] = Field(default_factory=list, description="Cuotas individuales de ITSGF de la familia. Art. 3.Doce Ley 38/2022.")
    family_ip_gross_tax_on_nonproducing_assets_cents: Amount = Field(0, description="Cuota familiar de IP excluida. Art. 31.Uno.b y Dos LIP.")
    family_itsgf_gross_tax_on_nonproducing_assets_cents: Amount = Field(0, description="Cuota familiar de ITSGF excluida. Art. 3.Doce Ley 38/2022.")
    primary_residence_value_cents: Amount = Field(0, description="Valor de la vivienda habitual. Art. 4.Nueve LIP.")
    qualifies_as_primary_residence: bool = Field(False, description="Cumplimiento de los requisitos de vivienda habitual. Art. 4.Nueve LIP.")
    cadastral_value_cents: Amount = Field(0, description="Valor catastral de otro inmueble. Art. 10.Uno LIP.")
    administrative_checked_value_cents: Amount = Field(0, description="Valor determinado o comprobado por la Administración. Art. 10.Uno LIP.")
    acquisition_price_value_cents: Amount = Field(0, description="Precio o valor de adquisición del inmueble. Art. 10.Uno LIP.")
    deposits_accrual_balance_cents: int = Field(0, description="Saldo de depósitos al devengo. Art. 12 LIP.")
    deposits_last_quarter_average_cents: int = Field(0, description="Saldo medio del último trimestre. Art. 12 LIP.")
    listed_shares_average_price_cents: Amount = Field(0, description="Valor de negociación medio del cuarto trimestre. Art. 15.Uno LIP.")
    unlisted_shares_theoretical_value_cents: int = Field(0, description="Valor teórico según el último balance aprobado. Art. 16.Uno LIP.")
    unlisted_shares_audited: bool = Field(False, description="Balance auditado con informe favorable. Art. 16.Uno LIP.")
    unlisted_shares_nominal_value_cents: Amount = Field(0, description="Valor nominal de participaciones no cotizadas. Art. 16.Uno LIP.")
    unlisted_shares_three_year_average_profit_cents: int = Field(0, description="Beneficio medio de tres ejercicios. Art. 16.Uno LIP.")
    business_assets_value_cents: Amount = Field(0, description="Bienes y derechos afectos a la actividad. Art. 4.Ocho.Uno LIP.")
    business_activity_qualified: bool = Field(False, description="Ejercicio habitual, personal y directo. Art. 4.Ocho.Uno LIP.")
    business_activity_income_cents: int = Field(0, description="Renta de la actividad. Art. 4.Ocho.Uno LIP.")
    other_income_cents: int = Field(0, description="Otras rentas computables. Art. 4.Ocho.Uno LIP.")
    shares_value_cents: Amount = Field(0, description="Participaciones para la exención de empresa familiar. Arts. 4.Ocho.Dos y 16.Uno LIP.")
    shareholding_business_assets_net_debts_cents: int = Field(0, description="Activos necesarios netos de deudas afectas. Art. 4.Ocho.Dos LIP.")
    shareholding_entity_net_equity_cents: int = Field(0, description="Patrimonio neto de la entidad. Art. 4.Ocho.Dos LIP.")
    shareholding_stake: Share = Field("0", description="Fracción de participación individual. Art. 4.Ocho.Dos.b LIP.")
    shareholding_family_stake: Share = Field("0", description="Fracción de participación familiar. Art. 4.Ocho.Dos.b LIP.")
    shareholding_taxpayer_directs: bool = Field(False, description="Ejercicio efectivo de funciones de dirección. Art. 4.Ocho.Dos.c LIP.")
    shareholding_personal_work_income_cents: int = Field(0, description="Rendimientos del trabajo personal. Art. 4.Ocho.Dos.c LIP.")
    shareholding_director_remuneration_cents: int = Field(0, description="Remuneración por dirección. Art. 4.Ocho.Dos.c LIP.")
    shareholding_business_income_cents: int = Field(0, description="Rendimientos empresariales y profesionales. Art. 4.Ocho.Dos.c LIP.")


class IsdRequest(_Strict):
    """Donación dineraria o sucesión individual simple sin acumulaciones ni reducciones objetivas."""

    operation: Literal["donation", "inheritance"] = Field("donation", description="Hecho imponible. Art. 3.1.a y b Ley 29/1987 (BOE-A-1987-28141).")
    region: Region = Field(description="Normativa aplicable según el punto de conexión. Art. 32 Ley 22/2009.")
    amount_cents: Amount = Field(description="Base imponible individual en céntimos. Art. 9.1.a o b Ley 29/1987.")
    relationship_group: Literal["GroupI", "GroupII", "GroupIII", "GroupIV"] = Field(description="Grupo de parentesco. Art. 20.2.a Ley 29/1987.")
    preexisting_wealth_cents: Amount = Field(0, description="Patrimonio preexistente en céntimos. Art. 22 Ley 29/1987.")
    formalized_in_public_deed: bool | None = Field(None, description="Escritura de donación. Art. 25.2 DL 1/2010 Madrid, art. 9.b DL 1/2011 Galicia y art. 40 Ley 5/2021 Andalucía.")
    source_of_funds_documented: bool | None = Field(None, description="Origen acreditado y declarado en documento público. Art. 25.2.b DL 1/2010 Madrid y art. 40 Ley 5/2021 Andalucía.")
    delivery_date: str | None = Field(None, pattern=r"^2026-\d\d-\d\d$", description="Fecha ISO de entrega en Andalucía. Art. 40 Ley 5/2021.")
    second_degree_collateral: bool | None = Field(None, description="Colateral de segundo grado por consanguinidad. Art. 22 bis.Uno DL 1/2010 Madrid.")
    eligible_purpose: bool | None = Field(None, description="Destino admisible en el plazo de un año. Art. 22 bis DL 1/2010 Madrid.")
    destination_in_deed: bool | None = Field(None, description="Destino declarado en escritura. Art. 22 bis DL 1/2010 Madrid.")
    completed_age: Amount | None = Field(None, description="Edad al devengo sucesorio en régimen estatal o Galicia. Art. 20.2.a Ley 29/1987 y art. 6.Dos DL 1/2011 Galicia.")
    taxpayer_disability_level: Literal["None", "Between33And65", "AtLeast65"] = Field("None", description="Discapacidad sucesoria. Art. 20.2.a Ley 29/1987, art. 6.Tres DL 1/2011 Galicia y art. 29 Ley 5/2021 Andalucía.")
    reduced_taxable_base_cents: Amount | None = Field(None, description="Base liquidable ya reducida en sucesiones de Madrid. Arts. 21 y 23 DL 1/2010.")

    @model_validator(mode="after")
    def check_operation(self):
        inheritance = {"completed_age", "taxpayer_disability_level", "reduced_taxable_base_cents"}
        if self.operation == "donation":
            if self.model_fields_set & inheritance:
                raise ValueError("La donación no admite parámetros sucesorios")
            return self
        common = {"operation", "region", "amount_cents", "relationship_group", "preexisting_wealth_cents"}
        if self.model_fields_set - common - inheritance:
            raise ValueError("La sucesión no admite parámetros de donación")
        if self.region == "madrid":
            if self.reduced_taxable_base_cents is None or self.reduced_taxable_base_cents > self.amount_cents:
                raise ValueError("Madrid requiere la base liquidable, como máximo la imponible")
            if self.model_fields_set & {"completed_age", "taxpayer_disability_level"}:
                raise ValueError("Las reducciones de Madrid deben estar incluidas en la base liquidable")
        elif "reduced_taxable_base_cents" in self.model_fields_set:
            raise ValueError("Solo Madrid requiere la base liquidable")
        if (self.region in {"galicia", "state"}) != (self.completed_age is not None):
            raise ValueError("Se requiere la edad exclusivamente en Galicia y régimen estatal")
        return self


class _Trace(_Strict):
    module: str = Field(description="Módulo Catala ejecutado.")
    scope: str = Field(description="Scope ejecutado.")
    path: str = Field(description="Ruta relativa de la fuente.")
    sha256: Digest = Field(description="SHA-256 de la fuente Catala.")
    coverage_state: str = Field(description="Estado en docs/COVERAGE.md.")
    calls: int = Field(ge=1, description="Número de invocaciones.")


class _Draft(_Strict):
    year: Literal[2026] = Field(description="Ejercicio de las reglas aplicadas.")
    status: Literal["borrador_parcial"] = Field(description="Alcance del cálculo local.")
    unit: Literal["EUR_cent"] = Field(description="Unidad monetaria de las cantidades.")
    boxes: dict[str, int | str | None] = Field(description="Casillas del borrador. Una casilla sin cálculo se publica como null.")
    trace: list[_Trace] = Field(min_length=1, description="Evidencia de cada scope, incluidas las llamadas internas.")


class _WealthValues(_Strict):
    ip_taxable_base_cents: int = Field(description="Patrimonio neto. Art. 9 Ley 19/1991.")
    ip_liquidable_base_cents: int = Field(description="Base liquidable. Art. 28 Ley 19/1991.")
    ip_gross_tax_cents: int = Field(description="Cuota íntegra. Art. 30 Ley 19/1991.")
    ip_reduction_cents: int = Field(description="Reducción por el límite conjunto. Art. 31 Ley 19/1991.")
    ip_tax_due_cents: int = Field(description="Cuota a ingresar. Arts. 31 a 33 y 36 Ley 19/1991.")
    ip_filing_obligation: bool = Field(description="Obligación de declarar. Art. 37 Ley 19/1991.")
    itsgf_taxable_base_cents: int = Field(description="Base imponible del ITSGF. Art. 3.Ocho Ley 38/2022.")
    itsgf_gross_tax_cents: int = Field(description="Cuota íntegra del ITSGF. Art. 3.Once Ley 38/2022.")
    itsgf_reduction_cents: int = Field(description="Reducción conjunta del ITSGF. Art. 3.Doce Ley 38/2022.")
    itsgf_tax_due_cents: int = Field(description="Cuota del ITSGF tras deducir el IP. Art. 3.Quince Ley 38/2022.")
    primary_residence_exempt_cents: int = Field(description="Vivienda habitual exenta. Art. 4.Nueve Ley 19/1991.")
    real_estate_value_cents: int = Field(description="Valor del inmueble. Art. 10 Ley 19/1991.")
    deposits_value_cents: int = Field(description="Valor de depósitos. Art. 12 Ley 19/1991.")
    shares_value_cents: int = Field(description="Participaciones cotizadas y no cotizadas. Arts. 15 y 16 Ley 19/1991.")
    business_exempt_cents: int = Field(description="Actividad y participaciones exentas. Art. 4.Ocho Ley 19/1991.")


class Patrimonio714Response(_Draft):
    model: Literal["714"] = Field(description="Autoliquidación del IP. Art. 36 Ley 19/1991.")
    form_year: int = Field(description="Año de la plantilla de casillas del 714.")
    values: _WealthValues = Field(description="Liquidación del IP y del ITSGF. Art. 36 Ley 19/1991 y art. 3 Ley 38/2022.")


class _IsdValues(_Strict):
    region: Region | None = Field(None, description="Territorio de la donación. Art. 32 Ley 22/2009.")
    reduced_taxable_base_cents: int | None = Field(None, description="Base liquidable sucesoria. Art. 20 Ley 29/1987.")
    gross_tax_cents: int = Field(description="Cuota íntegra. Art. 21 Ley 29/1987.")
    tax_before_bonification_cents: int | None = Field(None, description="Cuota previa en Madrid. Art. 24 DL 1/2010.")
    bonification_cents: int | None = Field(None, description="Bonificación autonómica. Art. 25.2 DL 1/2010 Madrid y arts. 39 y 40 Ley 5/2021 Andalucía.")
    deduction_cents: int | None = Field(None, description="Deducción sucesoria de Galicia. Art. 11 DL 1/2011.")
    tax_due_cents: int | None = Field(description="Cuota resultante. Art. 22 Ley 29/1987 y art. 48.1.d Ley 22/2009. Null si no se ha calculado.")


class IsdResponse(_Draft):
    model: Literal["650", "651"] = Field(description="Sucesiones o donaciones. Arts. 3.1 y 31 Ley 29/1987.")
    region: Region = Field(description="Territorio aplicado. Art. 32 Ley 22/2009.")
    values: _IsdValues = Field(description="Base y cuotas en céntimos. Arts. 20 a 22 Ley 29/1987.")
    gaps: list[str] = Field(default_factory=list, description="Operaciones pendientes de formalización.")


class CatalogScopeSchema(_Strict):
    scope: str = Field(description="Nombre declarado del scope Catala.")
    inputs: dict[str, str] = Field(description="Nombre y tipo Catala de cada entrada de la firma.")
    outputs: dict[str, str] = Field(description="Nombre y tipo Catala de cada salida pública.")


class _Module(_Strict):
    package: str = Field(description="Target Python registrado en clerk.toml.")
    module: str = Field(description="Nombre de módulo registrado en ese target.")


class CatalogModuleSummary(_Module):
    path: str = Field(description="Ruta relativa de la fuente literaria con las referencias normativas.")
    scopes: list[CatalogScopeSchema] = Field(description="Firmas públicas extraídas de las declaraciones Catala.")
    coverage_state: str = Field(description="Estado real de la fuente en docs/COVERAGE.md.")
    sha256: Digest = Field(description="SHA-256 del archivo .catala_en.md.")


class CatalogModuleDetail(CatalogModuleSummary):
    enumerations: dict[str, dict[str, str | None]] = Field(description="Variantes por enumeración y tipo de contenido, si lo hay.")
    structures: dict[str, dict[str, str]] = Field(description="Campos y tipos de las estructuras declaradas.")
    uses: list[str] = Field(description="Módulos referenciados por la fuente.")


class CatalogExecuteRequest(_Module):
    scope: str = Field(description="Scope público de la firma del módulo.")
    inputs: dict[str, JsonValue] = Field(description=(
        'Entradas de la firma. Money en céntimos enteros, {"cents": 123} o {"euros": "1.23"}. '
        'Decimal como número o texto exacto, fecha ISO YYYY-MM-DD, duración con years, months y days. '
        'Opcionales ausentes como null, listas como arrays, estructuras como objetos y variantes '
        'como etiqueta o como objeto de una clave con su contenido.'
    ))


class CatalogExecuteResponse(_Module):
    scope: str = Field(description="Scope ejecutado.")
    outputs: dict[str, JsonValue] = Field(description="Salidas completas de la firma. Money en céntimos, decimal en texto racional exacto.")
    sha256: Digest = Field(description="SHA-256 de la fuente Catala ejecutada.")
    coverage_state: str = Field(description="Estado en docs/COVERAGE.md.")


PATRIMONIO_SCHEMAS_CATALOG = {
    cls.__name__: cls for cls in (
        Patrimonio714Request, Patrimonio714Response, IsdRequest, IsdResponse, CatalogModuleSummary,
        CatalogModuleDetail, CatalogScopeSchema, CatalogExecuteRequest, CatalogExecuteResponse,
    )
}
