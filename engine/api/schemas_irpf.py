"""Entradas públicas. Los identificadores fiscales coinciden con los adaptadores de Quod."""

from datetime import date
from decimal import Decimal
from typing import Annotated, ClassVar, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, StrictBool, StrictInt, model_validator

from mcp_server import DECLARANTE_SCHEMA

WORK_ROOT_DESCRIPTION = (
    'work_root es el directorio autorizado para leer y generar archivos. Las rutas relativas parten de él. '
    'La API usa --work-root y el MCP usa QUOD_MCP_ROOT. Por defecto es el directorio de trabajo. '
    'Para compartir la raíz del MCP, inicia la API con --work-root "$QUOD_MCP_ROOT".'
)
DECLARANTE_DESCRIPTION = "Ruta al archivo dentro de work_root. " + DECLARANTE_SCHEMA["description"]


def law(article: str, meaning: str, default=..., *, statute="LIRPF", **kwargs):
    return Field(default, description=f"BOE · {statute}, art. {article}. {meaning}", **kwargs)


def proof(meaning: str, default=..., **kwargs):
    return law("106.1", meaning, default, statute="LGT", **kwargs)


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


def _iso_day(value):
    # Pydantic también interpretaría un número de segundos como fecha de nacimiento.
    if not isinstance(value, str) or len(value) != 10 or value[4] != "-" or value[7] != "-":
        raise ValueError("Se requiere fecha ISO AAAA-MM-DD")
    return value


Day = Annotated[date, BeforeValidator(_iso_day)]
NonNegative = Annotated[StrictInt, Field(ge=0)]
Cents = NonNegative
Positive = Annotated[StrictInt, Field(gt=0)]
Days = Annotated[StrictInt, Field(ge=0, le=365)]
Ratio = Annotated[Decimal, Field(ge=0, le=1, max_digits=18)]
Disability = Literal["None", "Between33And65", "AtLeast65"]
Modality = Literal["NotInFamilyUnit", "SpousesModality", "ParentAndChildrenModality"]


class Quotation(Input):
    page: Positive = proof("Página del PDF, desde 1.")
    raw_quote: str = proof("Cita literal con los importes. Solo se normalizan espacios y saltos de línea.", min_length=1)
    currency: Literal["EUR"] = proof("Código de divisa de los importes transcritos.", "EUR")


class Salary(Quotation):
    kind: Literal["employment_income"] = law("17.1", "Código de rendimiento del trabajo.")
    gross_cents: Cents = law("17.1", "Salario bruto en céntimos.")
    social_security_cents: Cents | None = law("19.2.a", "Cotizaciones en céntimos.", None)
    withholding_cents: Cents | None = law("99.2", "Retención en céntimos.", None)


class Investment(Quotation):
    event_date: Day | None = law("14.1.a", "Exigibilidad, fecha ISO.", None)
    acquisition_date: Day | None = law("35.1", "Adquisición, fecha ISO para comprobación.", None)
    acquisition_value_cents: Cents | None = law("35.1", "Adquisición en céntimos para comprobación.", None)


class Interest(Investment):
    kind: Literal["interest_income"] = law("25.2", "Código de intereses.")
    gross_cents: Cents = law("25.2", "Intereses brutos en céntimos.")
    withholding_cents: Cents | None = law("99.2", "Retención en céntimos.", None)
    expenses_cents: Cents = law("26.1.a", "Gastos documentados en céntimos.", 0)
    source_country: str = law("80.1", "País de origen, código ISO.", "ES")


class Dividend(Investment):
    kind: Literal["dividend_or_fixed_income"] = law("25.1", "Código de dividendo.")
    gross_cents: Cents = law("25.1", "Dividendo bruto en céntimos.")
    isin: str | None = law("25.1", "Identificador ISIN del valor.", None)
    income_kind: Literal["dividend"] = law("25.1.a", "Tipo de renta admitido.", "dividend")
    spanish_withholding_cents: Cents | None = law("99.2", "Retención española en céntimos.", None)
    foreign_withholding_cents: Cents = law("80.1", "Retención extranjera en céntimos.", 0)
    custody_expenses_cents: Cents = law("26.1.a", "Custodia en céntimos.", 0)


class Reimbursement(Quotation):
    kind: Literal["security_disposal"] = law("94.1.a", "Código de reembolso de fondo.")
    isin: str = law("94.1.a", "Identificador ISIN del fondo.", min_length=1)
    acquisition_date: Day | None = law("35.1", "Adquisición, fecha ISO.", None)
    acquisition_value_cents: Cents | None = law("35.1", "Valor de adquisición en céntimos.", None)
    disposal_date: Day = law("14.1.c", "Reembolso, fecha ISO.")
    disposal_value_cents: Cents = law("35.2", "Valor de transmisión en céntimos.")
    withholding_cents: Cents | None = law("99.2", "Retención en céntimos.", None)
    expenses_cents: Cents = law("35.2", "Gastos de transmisión en céntimos.", 0)


class Balance(Quotation):
    kind: Literal["account_balance"] = proof("Código de saldo informativo.")
    balance_dec31_cents: StrictInt = proof("Saldo a 31 de diciembre en céntimos.")
    q4_average_balance_cents: StrictInt | None = proof("Saldo medio del cuarto trimestre en céntimos.", None)


Proposal = Annotated[Salary | Interest | Dividend | Reimbursement | Balance, Field(discriminator="kind")]


class ReadSession(Input):
    ejercicio: Literal[2025] = law("12.1", "Ejercicio en años.", 2025)
    ccaa: Literal["Madrid", "Galicia", "MD", "GA"] = law("72.1", "Comunidad de residencia, nombre o código.")
    perfil: Literal["asalariado"] = law("17.1", "Perfil de rendimientos del trabajo.")
    residente: StrictBool = law("9.1", "Residencia fiscal en España, debe ser verdadero.")
    otras_rentas: list[str] = law("6.2", "Lista vacía solo si no existen otras rentas.", max_length=0)
    declarante: str = law("96.1", DECLARANTE_DESCRIPTION, min_length=1)
    documentos: list[str] = proof("Rutas dentro de work_root, en orden de alias.", min_length=1)
    propuestas: dict[str, list[Proposal]] | None = proof(
        "Partidas por alias documento-N.pdf, con N desde 1 en documentos. Requiere el PDF original.", None)


class Confirm(Input):
    confirmado: StrictBool = law("97.1", "Booleano. Solo verdadero con aceptación expresa del titular.")
    respuestas: dict[str, str] = proof("Opción por question_id. «no_lo_se» bloquea la partida.", {})


class Confirmed(Input):
    confirmation_token: str = proof("Credencial local de la confirmación vigente, texto opaco.", min_length=1)


class Report(Confirmed):
    generated_on: Day = proof("Fecha ISO impresa en el justificante. No cambia el devengo.")


class Relative(Input):
    birth_date: Day = law("61.3", "Nacimiento del familiar, fecha ISO.")
    death_date: Day | None = law("61.4", "Fallecimiento en el ejercicio, fecha ISO.", None)
    disability_level: Disability = law("60.2", "Tramo de discapacidad, código.", "None")
    requires_assistance_or_reduced_mobility: StrictBool = law("60.2", "Ayuda o movilidad reducida, booleano.", False)
    non_exempt_annual_income_cents: StrictInt = law("58.1 y 59.1", "Rentas no exentas en céntimos.", 0)
    files_declaration: StrictBool = law("61.2", "Declaración propia, booleano.", False)
    declaration_income_cents: StrictInt = law("61.2", "Rentas declaradas en céntimos.", 0)
    taxpayers_sharing_minimum: Positive = law("61.1", "Número de contribuyentes que comparten mínimo.", 1)


class Descendant(Relative):
    lives_with_taxpayer: StrictBool = law("58.1", "Convivencia o asimilada, booleano.", True)
    adoption_or_foster_care_increase_period: StrictBool = law("58.2", "Periodo de incremento, booleano.", False)


class Ascendant(Relative):
    cohabitation_period_start: Day | None = law("61.5", "Inicio de convivencia, fecha ISO.", None)
    cohabitation_period_end: Day | None = law("61.5", "Fin de convivencia, fecha ISO.", None)


class Property(Input):
    rent_cents: Cents | None = law("22.2", "Alquiler del titular en céntimos. Omitir si no se arrienda.", None)
    dwelling_lease: StrictBool = law("23.2", "Alquiler de vivienda, booleano.", True)
    rented_days: Days | None = law("22.1", "Días arrendados. Por defecto todo el año si hay alquiler.", None)
    value_added_tax_or_igic_cents: Cents = law("22.2", "IVA o IGIC incluido en céntimos.", 0)
    financing_and_repair_expenses_cents: Cents = law("23.1.a.1", "Financiación y reparación en céntimos.", 0)
    non_state_taxes_and_charges_cents: Cents = law("23.1.a.2", "Tributos y cargas en céntimos.", 0)
    doubtful_balances_cents: Cents = law("23.1.a.3", "Saldos de dudoso cobro en céntimos.", 0)
    doubtful_balances_meet_requirements: StrictBool = law("23.1.a.3", "Requisitos acreditados, booleano.", False)
    third_party_personal_services_cents: Cents = law("23.1.a.4", "Servicios de terceros en céntimos.", 0)
    other_necessary_expenses_cents: Cents = law("23.1.a", "Otros gastos necesarios en céntimos.", 0)
    claimed_amortization_cents: Cents = law("23.1.b", "Amortización solicitada en céntimos.", 0)
    acquisition_cost_satisfied_cents: Cents = law("23.1.b", "Coste satisfecho sin suelo en céntimos.", 0)
    cadastral_value_excluding_land_cents: Cents = law("23.1.b", "Valor catastral sin suelo en céntimos.", 0)
    net_income_self_assessed_before_verification: StrictBool = law("23.2", "Autoliquidado antes de comprobar, booleano.", True)
    contract_signed_before_2023_05_26: StrictBool = law("23.2 y DT 38.ª", "Contrato anterior al 26-05-2023, booleano.", False)
    new_contract_by_same_lessor: StrictBool = law("23.2.a", "Nuevo contrato del mismo arrendador en zona tensionada, booleano.", False)
    rent_reduction_percentage: Ratio = law("23.2.a", "Rebaja de la renta como fracción de 0 a 1.", Decimal(0))
    first_lease_in_tensioned_zone_with_young_tenant: StrictBool = law("23.2.b.1", "Primer alquiler a joven en zona tensionada, booleano.", False)
    qualifying_social_housing_arrangement: StrictBool = law("23.2.b.2", "Vivienda social que cumple requisitos, booleano.", False)
    rehabilitated_in_previous_two_years: StrictBool = law("23.2.c", "Rehabilitación en los dos años anteriores, booleano.", False)
    tenant_is_relative_up_to_third_degree: StrictBool = law("24", "Arrendatario familiar hasta tercer grado, booleano.", False)
    imputed_days: Days = law("85.1", "Días a disposición del titular.", 0)
    ownership_share: Ratio = law("85.2", "Participación en la imputación como fracción positiva hasta 1.", Decimal(1), gt=0)
    cadastral_value_cents: Cents | None = law("85.1", "Valor catastral total en céntimos.", None)
    cadastral_value_revised: StrictBool = law("85.1", "Revisión catastral aplicable, booleano.", False)


class Work(Input):
    birth_date: Day = law("57.1", "Nacimiento del contribuyente, fecha ISO.")
    gross_employment_cents: Cents = law("17.1", "Retribución íntegra en céntimos.")
    social_security_cents: Cents = law("19.2.a", "Cotización deducible en céntimos.", 0)
    savings_income_cents: Cents = law("25.2", "Intereses en céntimos.", 0)


class Annual(Work):
    tax_year: ClassVar[int]
    withholdings_cents: Cents = law("99.2", "Retenciones del trabajo en céntimos. En 2025 incluir también ahorro.", 0)
    filing_mode: Literal["Individual", "Joint"] = law("83.1", "Modalidad de tributación, código.", "Individual")
    family_unit_modality: Modality = law("82.1", "Unidad familiar, código. Obligatoria para conjunta.", "NotInFamilyUnit")
    lives_with_parent_of_a_member_child: StrictBool = law("84.2.4", "Convivencia con el otro progenitor, booleano.", False)
    descendants: list[Descendant] = law("58", "Descendientes ordenados, una ficha por persona.", [])
    ascendants: list[Ascendant] = law("59", "Ascendientes, una ficha por persona.", [])
    dividend_cents: Cents = law("25.1.a", "Dividendos en céntimos.", 0)
    custody_expenses_cents: Cents = law("26.1.a", "Administración y depósito en céntimos.", 0)
    donations_to_foundations_cents: Cents = law("68.3.b", "Donativos fuera de la Ley 49/2002 en céntimos.", 0)

    @model_validator(mode="after")
    def check_filing(self):
        end = date(self.tax_year, 12, 31)
        if self.birth_date > end:
            raise ValueError("Nacimiento posterior al devengo")
        for person in (*self.descendants, *self.ascendants):
            if person.birth_date > end or (person.death_date and (
                person.death_date.year != self.tax_year or person.death_date < person.birth_date
            )):
                raise ValueError("Fechas del familiar incompatibles con el ejercicio")
        for person in self.ascendants:
            start = person.cohabitation_period_start or date(self.tax_year, 1, 1)
            if start > (person.cohabitation_period_end or end):
                raise ValueError("Periodo de convivencia invertido")
        if self.filing_mode == "Joint" and self.family_unit_modality == "NotInFamilyUnit":
            raise ValueError("La conjunta requiere unidad familiar")
        return self


class Pension(Work):
    region: Literal["MD", "GA"] = law("72.1", "Código de residencia en 2025.")
    pension_contribution_cents: Cents = law("51.1", "Aportación al plan individual en céntimos.", 0)
    pension_reduction_cents: Cents = law("52.1", "Reducción ya calculada en céntimos, alternativa a la aportación.", 0)

    @model_validator(mode="after")
    def check_pension(self):
        if self.pension_contribution_cents and self.pension_reduction_cents:
            raise ValueError("Indique aportación o reducción")
        return self


class Irpf2025(Annual, Pension):
    tax_year = 2025
    contributor_disability_level: Disability = law("60.1", "Tramo de discapacidad, código.", "None")
    contributor_requires_assistance_or_reduced_mobility: StrictBool = law("60.1", "Ayuda o movilidad reducida, booleano.", False)
    active_worker: StrictBool | None = law("19.2.f", "Trabajador activo, booleano.", None)
    properties: list[Property] = law("22, 23, 24 y 85", "Inmuebles urbanos, un contrato por inmueble.", [])
    listed_share_sale_cents: Cents | None = law("37.1.a", "Transmisión a cotización en céntimos.", None)
    listed_share_cost_cents: Cents | None = law("35.1", "Adquisición de las acciones en céntimos.", None)
    fund_values: list[tuple[Cents, Cents]] = law("94.1.a", "Pares de adquisición y transmisión netas en céntimos.", [])

    @model_validator(mode="after")
    def check_shares(self):
        if (self.listed_share_sale_cents is None) != (self.listed_share_cost_cents is None):
            raise ValueError("Se requieren ambos valores de las acciones")
        return self


class Optimize2025(Pension):
    available_liquidity_cents: Cents = law("52.1", "Presupuesto disponible en céntimos, restricción personal.")
    levers: list[Literal["pension_plan_contribution", "joint_filing"]] = law(
        "52.1 y 84.2.3", "Códigos de opciones factibles. Conjunta solo para cónyuges con un perceptor.",
        ["pension_plan_contribution"], min_length=1, max_length=2)

    @model_validator(mode="after")
    def unique_levers(self):
        if self.birth_date > date(2025, 12, 31):
            raise ValueError("Nacimiento posterior al devengo")
        if len(set(self.levers)) != len(self.levers):
            raise ValueError("Palancas repetidas")
        return self


class Irpf2026(Annual):
    tax_year = 2026
    region: Literal["AN", "AR", "AS", "CB", "CL", "CM", "CN", "CT", "CV", "EX", "GA", "IB", "LR", "MD", "MC"] = law(
        "72.1", "Código de residencia en régimen común.")
    savings_withholding_cents: Cents = law("99.2", "Retenciones del ahorro en céntimos.", 0)
    prevision_social_reduction_cents: Cents = law("52.1", "Reducción de previsión social en céntimos.", 0)
    disability_level: Disability = law("60.1", "Tramo de discapacidad del contribuyente, código.", "None")
    disability_requires_assistance_or_reduced_mobility: StrictBool = law("60.1", "Ayuda o movilidad reducida, booleano.", False)
    # Imputación de rentas inmobiliarias (art. 85.1 y DA 55.ª). Todos ausentes por defecto:
    # sin inmueble imputable declarado el resultado no cambia.
    imputed_estate_is_urban: StrictBool = law("85.1", "Inmueble urbano imputable, booleano.", False)
    imputed_estate_is_habitual_dwelling: StrictBool = law("85.1", "Vivienda habitual, excluida de la imputación, booleano.", False)
    imputed_estate_cadastral_value_cents: Cents | None = law("85.1", "Valor catastral en céntimos.", None)
    imputed_estate_cadastral_value_notified: StrictBool = law("85.1", "Valor catastral notificado al titular, booleano.", False)
    imputed_estate_days: Days = law("85.1", "Días a disposición del titular.", 0)
    imputed_estate_periods_since_collective_valuation_in_force: NonNegative | None = law(
        "85.1 y DA 55.ª", "Períodos impositivos desde la entrada en vigor de la valoración colectiva general (0 = período corriente).", None)


def basque(article: str, meaning: str, default=...):
    return Field(default, description=f"Bizkaia NF 13/2013 y Álava NF 33/2013, art. {article}. {meaning}")


def navarre(article: str, meaning: str, default=...):
    return Field(default, description=f"Navarra DFL 4/2008, art. {article}. {meaning}")


class Basque(Input):
    gross_employment_income_cents: Cents = basque("19", "Retribución íntegra en céntimos.")
    taxpayer_age: NonNegative = basque("83", "Edad al devengo en años cumplidos.")
    social_security_contributions_cents: Cents = basque("22", "Cotizaciones en céntimos.", 0)
    savings_income_cents: Cents = basque("66", "Rendimiento neto del ahorro en céntimos.", 0)
    withholdings_cents: Cents = basque("95", "Retenciones en céntimos.", 0)
    descendant_ages: tuple[NonNegative, ...] = basque("79", "Edades en años de los descendientes convivientes.", ())
    ascendants_sharing_the_deduction: Positive = basque("79", "Número de ascendientes con derecho.", 1)


class Bizkaia(Basque):
    territory: Literal["BI"] = law("6", "Bizkaia, código territorial.", statute="Concierto Económico, Ley 12/2002")


class Alava(Basque):
    territory: Literal["VI"] = law("6", "Álava, código territorial.", statute="Concierto Económico, Ley 12/2002")
    minimum_wage_cents: Positive | None = basque("79", "SMI anual en céntimos, necesario con descendientes.", None)


class NavarraChild(Input):
    age: NonNegative = navarre("62.9.b", "Edad en años cumplidos.")
    ordinal: Positive = navarre("62.9.b", "Ordinal del descendiente desde 1.")
    under_three_or_adopted: StrictBool = navarre("62.9.b", "Menor de tres años o adoptado, booleano.")
    income_cents: Cents = navarre("62.9.b", "Rentas en céntimos.", 0)
    international_adoption: StrictBool = navarre("62.9.b", "Adopción internacional, booleano.", False)
    taxpayers_sharing_deduction: Positive = navarre("62.9.b", "Número de contribuyentes con derecho.", 1)


class Navarra(Input):
    territory: Literal["NA"] = law("9", "Navarra, código territorial.", statute="Convenio Económico, Ley 28/1990")
    gross_employment_income_cents: Cents = navarre("13", "Retribución íntegra en céntimos.")
    taxpayer_age: NonNegative = navarre("62.9.a", "Edad al devengo en años cumplidos.")
    social_security_contributions_cents: Cents = navarre("18", "Cotizaciones en céntimos.", 0)
    savings_income_cents: Cents = navarre("54", "Rendimiento neto del ahorro en céntimos.", 0)
    withholdings_cents: Cents = navarre("66", "Retenciones en céntimos.", 0)
    disability_level: Disability = navarre("62.9.a", "Tramo de discapacidad, código.", "None")
    descendants: tuple[NavarraChild, ...] = navarre("62.9.b", "Descendientes, una ficha por persona.", ())
    iprem_cents: Positive | None = navarre("62.9.b", "IPREM anual en céntimos, necesario con descendientes.", None)


class Gipuzkoa(Input):
    model_config = ConfigDict(extra="ignore")  # Reconocer SS aunque se envíen hechos de nómina.
    territory: Literal["SS"] = law("6", "Gipuzkoa, código reconocido sin cadena de liquidación.",
                                    statute="Concierto Económico, Ley 12/2002")


class HistoricalFacts(Work):
    pension_reduction_cents: Cents = law("52.1", "Reducción de previsión social en céntimos, solo 2025.", 0)
    custody_expenses_cents: Cents = law("26.1.a", "Gastos de custodia en céntimos.", 0)
    pending_movable_capital_losses_cents: Cents = law("49.1.a", "Saldo negativo mobiliario pendiente en céntimos.", 0)
    pending_savings_capital_losses_cents: Cents = law("49.1.b", "Pérdidas del ahorro pendientes en céntimos.", 0)
    donations_to_foundations_cents: Cents = law("68.3.b", "Donativos fuera de Ley 49/2002 en céntimos.", 0)
    political_party_contributions_cents: Cents = law("68.3.c", "Aportaciones políticas en céntimos.", 0)
    disability_level: Disability = law("60.1", "Tramo de discapacidad, código.", "None")
    disability_requires_assistance_or_reduced_mobility: StrictBool = law("60.1", "Ayuda o movilidad reducida, booleano.", False)


class CorrectedFacts(HistoricalFacts):
    spouse_case: HistoricalFacts | None = law("84.5", "Hechos del cónyuge, una ficha para comparar en 2025.", None)
    family_unit_modality: Modality = law("82.1", "Unidad familiar, código.", "NotInFamilyUnit")
    lives_with_parent_of_a_member_child: StrictBool = law("84.2.4", "Convivencia con el otro progenitor, booleano.", False)


class HistoricalReturn(Input):
    exercise: Literal[2022, 2023, 2024, 2025] = law("12.1", "Ejercicio en años.")
    residence: Literal["GA", "MD", "AN", "CT", "CV"] = law("72.1", "Código de residencia en el ejercicio.")
    declared_quota_cents: StrictInt = law("79", "Cuota declarada en céntimos con signo, diferencial si hay retenciones.")
    case: CorrectedFacts = law("120.3", "Una ficha de hechos corregidos.", statute="LGT")
    filing_deadline: Day | None = law("67.1", "Fin de plazo, fecha ISO. Indicar 2024-07-01 para 2023.", None, statute="LGT")
    interruption_dates: tuple[Day, ...] = law("68", "Actos interruptivos acreditados, fechas ISO.", (), statute="LGT")
    withholdings_cents: Cents = law("99.2", "Retenciones totales en céntimos.", 0)
    filing_mode_declared: Literal["individual", "joint", "conjunta"] = law("83.2", "Opción declarada, código.", "individual")
    default_interest_rate: str = law("26.6", "Interés anual, fracción decimal en texto.", "0.040625",
                                      statute="LGT", pattern=r"^[0-9]+(\.[0-9]+)?$")


class Audit(Input):
    as_of_date: Day = law("66", "Fecha ISO de revisión.", statute="LGT")
    returns: list[HistoricalReturn] = law("120.3", "Autoliquidaciones, una ficha por ejercicio.", statute="LGT",
                                          min_length=1, max_length=4)

    @model_validator(mode="after")
    def unique_years(self):
        if len({item.exercise for item in self.returns}) != len(self.returns):
            raise ValueError("Ejercicio duplicado")
        return self


# Solo se exponen las partidas redactadas del MCP y las rutas relativas de salida.
class Item(BaseModel):
    tipo: str
    centimos: dict[str, int]
    documento: str
    pagina: int
    cita: str


class Question(BaseModel):
    question_id: str
    codigo: str
    pregunta: str
    opciones: list[str]
    partidas: list[Item]


class Draft(BaseModel):
    session_id: str
    ejercicio: int
    ccaa: str
    estado: str
    partidas: list[Item]
    preguntas: list[Question]
    incidencias: list[dict]
    cuadres: list[dict]


class AcceptedItem(Item):
    efecto_euros: str
    efecto_centimos: int


class Confirmation(BaseModel):
    estado: Literal["vista_previa", "confirmado"]
    efecto_sobre: str
    inicial_centimos: int
    resultado_centimos: int
    partidas: list[AcceptedItem]
    confirmation_token: str | None = None


class Calculation(BaseModel):
    resultado_centimos: int
    resultado_euros: str
    casillas_centimos: dict[str, int]
    perdida_fondos_pendiente_centimos: int
    palancas: list[dict]
    aviso: str


class XmlFile(BaseModel):
    archivo: str
    xsd: str
    validado_xsd: Literal[True]
    presentado: Literal[False]


class ReportFiles(BaseModel):
    archivos: dict[str, str]
    pdf_engine: str
    package_sha256: str
    coverage_state: str


class Recommendation(BaseModel):
    ok: Literal[True]
    actions: list[dict]
    saving_cents: int
    cash_cost_cents: int
    baseline_total_cents: int
    candidate_total_cents: int
    verification: Literal[True]
    report: dict


class NoRecommendation(BaseModel):
    ok: Literal[False]
    codes: list[str]
    messages: list[str]
