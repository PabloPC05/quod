> Module Iva_period_settlement
> Using Fiscal_types

# W4-IVA-14 — Liquidación periódica del IVA

Este módulo determina el periodo de liquidación, el plazo de presentación, la liquidación global
del periodo y las obligaciones formales de los arts. 71 RIVA y 99.uno LIVA. La base temporal y los
datos específicos de cada supuesto entran del llamador; el módulo publica las magnitudes de la
autoliquidación para que el Modelo 303 y el resumen anual puedan consumirlas sin repetir la resta.

La diferencia entre cuota devengada y cuota deducible se calcula solo aquí (ADR 014 §7). Las cuotas
entran como importes `money` ya calculados y redondeados por sus módulos de origen. La aplicación
de saldos pendientes es una resta de importes `money`; no hay producto, división ni redondeo
intermedio.

## Artículo 71. Liquidación del Impuesto. Normas generales.

###### Artículo 71. Liquidación del Impuesto. Normas generales.

1\. Salvo lo establecido en relación con las importaciones, los sujetos pasivos deberán realizar por sí mismos la determinación de la deuda tributaria mediante declaraciones-liquidaciones ajustadas a las normas contenidas en los apartados siguientes.

Los empresarios y profesionales deberán presentar las declaraciones-liquidaciones periódicas a que se refieren los apartados 3, 4 y 5 de este artículo, así como la declaración resumen anual prevista en el apartado 7, incluso en los casos en que no existan cuotas devengadas ni se practique deducción de cuotas soportadas o satisfechas.

La obligación establecida en los párrafos anteriores no alcanzará a aquellos sujetos pasivos que realicen exclusivamente las operaciones exentas comprendidas en los artículos 20 y 26 de la Ley del Impuesto.

La obligación de presentar la declaración resumen anual prevista en el apartado 7 no alcanzará a aquellos sujetos pasivos respecto de los que la Administración Tributaria ya posea información suficiente a efectos de las actuaciones y procedimientos de comprobación o investigación, derivada del cumplimiento de obligaciones tributarias por parte dichos sujetos pasivos o de terceros.

2\. Las declaraciones-liquidaciones deberán presentarse a través de la sede electrónica de la Agencia Estatal de Administración Tributaria.

3\. El período de liquidación coincidirá con el trimestre natural, salvo lo dispuesto en la Ley del Impuesto para el régimen especial de declaración anual de pequeños empresarios o profesionales.

No obstante, dicho período de liquidación coincidirá con el mes natural, cuando se trate de los empresarios o profesionales que a continuación se relacionan:

1.º Aquéllos cuyo volumen de operaciones, calculado conforme a lo dispuesto en el artículo 121 de la Ley del Impuesto hubiese excedido durante el año natural inmediato anterior de 6.010.121,04 euros.

2.º Aquéllos que hubiesen efectuado la adquisición de la totalidad o parte de un patrimonio empresarial o profesional a que se refiere el segundo párrafo del apartado uno del artículo 121 de la Ley del Impuesto, cuando la suma de su volumen de operaciones del año natural inmediato anterior y la del volumen de operaciones que hubiese efectuado en el mismo período el transmitente de dicho patrimonio mediante la utilización del patrimonio transmitido hubiese excedido de 6.010.121,04 euros.

3.º Los comprendidos en el artículo 30 de este Reglamento autorizados a solicitar la devolución del saldo existente a su favor al término de cada período de liquidación.

4\. La declaración-liquidación deberá cumplimentarse y ajustarse al modelo que, para cada supuesto, determine la persona titular del Ministerio de Hacienda y presentarse durante los veinte primeros días naturales del mes siguiente al correspondiente período de liquidación trimestral.

Sin embargo, la declaración-liquidación correspondiente al último o único período del año deberá presentarse durante los treinta primeros días naturales del mes de enero.

Las declaraciones-liquidaciones correspondientes a las personas y entidades a que se refiere el artículo 62.6, párrafo primero, de este Reglamento, deberán presentarse durante los treinta primeros días naturales del mes siguiente al correspondiente período de liquidación mensual, o hasta el último día del mes de febrero en el caso de la declaración-liquidación correspondiente al mes de enero.

5\. En el caso de que el sujeto pasivo haya sido declarado en concurso, deberá presentar, en los plazos señalados en el apartado anterior, dos declaraciones–liquidaciones por el período de liquidación trimestral o mensual en el que se haya declarado el concurso, una referida a los hechos imponibles anteriores a dicha declaración y otra referida a los posteriores.

En este caso, cuando la declaración-liquidación relativa a los hechos imponibles anteriores a la declaración del concurso arroje un saldo a favor del sujeto pasivo, dicho saldo podrá compensarse en la declaración-liquidación relativa a los hechos imponibles posteriores a dicha declaración.

7\. Además de las declaraciones-liquidaciones a que se refieren los apartados 3, 4 y 5 de este artículo, los sujetos pasivos deberán formular una declaración-resumen anual en el lugar, forma, plazos e impresos que, para cada supuesto, se apruebe por Orden de la persona titular del Ministerio de Hacienda.

No estarán obligados a presentar la declaración-resumen anual prevista en este apartado aquellos sujetos pasivos que realicen exclusivamente las operaciones exentas comprendidas en los artículos 20 y 26 de la Ley del Impuesto ni aquellos sujetos pasivos para los que así se determine por Orden de la persona titular del Ministerio de Hacienda en los mismos supuestos a los que se refiere el cuarto párrafo del apartado 1 de este artículo.

    > <small>Se modifica, con efectos desde el 1 de enero de 2027, por el art. 3.6 del Real Decreto-ley 43/2026, de 24 de noviembre. [Ref. BOE-A-2026-24701](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24701)</small>

## Artículo 99. Ejercicio del derecho a la deducción.

###### Artículo 99. Ejercicio del derecho a la deducción.

Uno. En las declaraciones-liquidaciones correspondientes a cada uno de los períodos de liquidación, los sujetos pasivos podrán deducir globalmente el montante total de las cuotas deducibles soportadas en dicho período del importe total de las cuotas del Impuesto sobre el Valor Añadido devengadas durante el mismo período de liquidación en el territorio de aplicación del Impuesto como consecuencia de las entregas de bienes, adquisiciones intracomunitarias de bienes o prestaciones de servicios por ellos realizadas.

```catala-metadata
declaration enumeration IvaSettlementPeriodClass:
  # RIVA art. 71.3: periodo de liquidación trimestral o mensual.
  -- QuarterlyNatural
  -- MonthlyNatural

declaration scope IvaSettlementPeriod:
  # RIVA art. 71.3: periodo de liquidación que corresponde al sujeto pasivo. El
  # supuesto patrimonial suma volumen de operaciones, no el valor del patrimonio (ADR 074).
  input annual_volume_of_operations_previous_year content money
  # RIVA art. 71.3.2.º: adquisición de la totalidad o parte de un patrimonio
  # empresarial/profesional que cumple la remisión al art. 121.uno LIVA.
  input qualifying_business_patrimony_acquired content boolean
  # Verdadero solo desde el día siguiente al cierre del período de liquidación
  # en curso cuando ocurrió la transmisión (RIVA art. 71.3.2.º, párrafo segundo).
  input business_patrimony_monthly_period_effective content boolean
  # Volumen realizado por el transmitente en el año natural inmediato anterior
  # mediante la utilización del patrimonio transmitido; no es el valor del activo.
  input transmitted_patrimony_operations_volume_previous_year content money
  input authorised_for_monthly_refund content boolean
  input applies_special_group_of_entities_regime content boolean
  input holder_of_tax_warehouse_of_hydrocarbons_or_extractor content boolean
  internal volume_of_operations_exceeds_the_limit content boolean
  output settlement_period_class content IvaSettlementPeriodClass
  output monthly_settlement_required content boolean

declaration scope IvaSettlementFilingDeadline:
  # RIVA art. 71.4: plazo de presentación de la declaración-liquidación.
  input settlement_period_class content IvaSettlementPeriodClass
  input period_end_date content date
  input is_last_or_only_period_of_the_year content boolean
  internal filing_year content integer
  internal filing_month content integer
  internal filing_day content integer
  output filing_deadline content date
  output filing_deadline_day content integer

declaration scope IvaPeriodSettlement:
  # LIVA art. 99.uno con el RIVA art. 71: cuota devengada menos cuota deducible,
  # resultado del periodo y magnitudes de los Modelos 303 y 390.
  input accrued_vat_amount content money
  input deductible_vat_amount content money
  input pending_compensation_from_previous_periods content money
  input taxpayer_opts_for_refund content boolean
  input refund_option_available content boolean
  internal applied_deduction_amount content money
  output settlement_result content money
  output amount_to_pay content money
  output amount_to_compensate content money
  output amount_to_refund content money
  output final_balance_after_compensation content money

declaration scope IvaSettlementObligations:
  # RIVA art. 71.1, 71.2, 71.7 y 71.8: obligación de autoliquidar, resumen anual
  # y presentación electrónica.
  input carries_out_only_exempt_operations_under_articles_20_and_26 content boolean
  input administration_has_sufficient_information content boolean
  output periodic_self_assessment_required content boolean
  output annual_summary_return_required content boolean
  output electronic_filing_required content boolean

declaration scope IvaInsolvencyPeriodSettlement:
  # RIVA art. 71.5: dos declaraciones-liquidaciones en el periodo en que se
  # declara el concurso.
  input insolvency_declared_in_the_period content boolean
  input balance_in_favour_before_the_insolvency content money
  output two_declarations_required content boolean
  output compensation_between_both_declarations_available content boolean
```

```catala
scope IvaSettlementPeriod:
  # annual_volume_of_operations_previous_year: volumen del año natural inmediato anterior,
  # calculado conforme al art. 121 LIVA y aportado por el llamador (RIVA art. 71.3.1.º).
  # qualifying_business_patrimony_acquired: adquisición de la totalidad o parte de un
  # patrimonio empresarial o profesional que encaja en la remisión al art. 121.uno LIVA
  # (RIVA art. 71.3.2.º).
  # business_patrimony_monthly_period_effective: verdadero solo desde el día siguiente al
  # cierre del período de liquidación en curso cuando ocurrió la transmisión (RIVA
  # art. 71.3.2.º, párrafo segundo, ADR 074).
  # transmitted_patrimony_operations_volume_previous_year: volumen realizado por el
  # transmitente en el año natural inmediato anterior mediante la utilización del patrimonio
  # transmitido; no es el valor del activo (ADR 074).
  # authorised_for_monthly_refund: autorización a solicitar devolución al cierre de cada
  # periodo, aportada por el llamador (RIVA art. 71.3.3.º).
  # applies_special_group_of_entities_regime: aplicación del régimen especial del grupo
  # de entidades, aportada por el llamador (RIVA art. 71.3.4.º).
  # holder_of_tax_warehouse_of_hydrocarbons_or_extractor: titularidad o extracción de los
  # productos de depósitos fiscales enumerados, aportada por el llamador (RIVA art. 71.3.5.º).
  # RIVA art. 71.3.1.º y 2.º: el volumen rebasa el límite solo cuando es estrictamente superior.
  # En la adquisición de patrimonio, el supuesto 2.º exige que la adquisición sea cualificada
  # y que la mensualidad haya surtido efecto; solo entonces se suma el volumen del transmitente
  # al volumen propio (ADR 074). Los números 1.º y 3.º a 5.º son supuestos independientes.
  definition volume_of_operations_exceeds_the_limit equals
    annual_volume_of_operations_previous_year > $6,010,121.04 or
    (qualifying_business_patrimony_acquired and
      business_patrimony_monthly_period_effective and
      (annual_volume_of_operations_previous_year +
        transmitted_patrimony_operations_volume_previous_year) > $6,010,121.04)

  definition settlement_period_class equals
    if volume_of_operations_exceeds_the_limit or authorised_for_monthly_refund or
      applies_special_group_of_entities_regime or holder_of_tax_warehouse_of_hydrocarbons_or_extractor
    then MonthlyNatural
    else QuarterlyNatural

  definition monthly_settlement_required equals
    settlement_period_class = MonthlyNatural

scope IvaSettlementFilingDeadline:
  # settlement_period_class: clase mensual o trimestral calculada por IvaSettlementPeriod.
  # period_end_date: último día del periodo de liquidación, aportado por el llamador.
  # is_last_or_only_period_of_the_year: dato del llamador para el plazo especial de enero.
  # El plazo es una fecha de calendario (ADR 003 §2.2), no una suma de días naturales.
  definition filing_year equals
    if is_last_or_only_period_of_the_year then
      Date.get_year of (Date.add_round_down of period_end_date, 1 year)
    else Date.get_year of (Date.add_round_down of period_end_date, 1 month)

  definition filing_month equals
    if is_last_or_only_period_of_the_year then 1
    else Date.get_month of (Date.add_round_down of period_end_date, 1 month)

  definition filing_day equals
    if is_last_or_only_period_of_the_year then 30
    else if settlement_period_class = QuarterlyNatural then 20
    else if Date.get_month of period_end_date = 1 then
      Date.get_day of (Date.add_round_down of period_end_date, 1 month)
    else 30

  definition filing_deadline equals
    Date.of_year_month_day of (filing_year, filing_month, filing_day)

  definition filing_deadline_day equals
    filing_day

scope IvaPeriodSettlement:
  # accrued_vat_amount: cuota devengada total del periodo (W4-IVA-04).
  # deductible_vat_amount: cuota deducible total del periodo (W4-IVA-10).
  # pending_compensation_from_previous_periods: crédito pendiente aportado por el llamador.
  # taxpayer_opts_for_refund: ejercicio de la opción de devolución, aportado por el llamador.
  # refund_option_available: si la opción legal de devolución está disponible, aportado por
  # el llamador conforme al periodo y al supuesto aplicable.
  # LIVA art. 99.uno: la cuota deducible se resta de la devengada una sola vez.
  definition settlement_result equals
    accrued_vat_amount - deductible_vat_amount

  # RIVA art. 71 y ADR 014 §7: el saldo pendiente se aplica solo contra un resultado a ingresar.
  definition applied_deduction_amount equals
    Money.min of (pending_compensation_from_previous_periods,
      (Money.max of ($0, settlement_result)))

  definition final_balance_after_compensation equals
    # The result and the routed credit are published separately: an excess
    # already classified as compensation or refund leaves no residual balance.
    if settlement_result <= $0 then $0
    else settlement_result - applied_deduction_amount

  definition amount_to_pay equals
    Money.max of ($0, final_balance_after_compensation)

  definition amount_to_compensate equals
    if taxpayer_opts_for_refund and refund_option_available then $0
    else if settlement_result <= $0
      then Money.max of ($0,
        ($0 - settlement_result) + pending_compensation_from_previous_periods)
      else $0

  definition amount_to_refund equals
    if taxpayer_opts_for_refund and refund_option_available
    then Money.max of ($0,
      ($0 - settlement_result) + pending_compensation_from_previous_periods)
    else $0

scope IvaSettlementObligations:
  # RIVA art. 71.1: la exención alcanza a la autoliquidación periódica y al resumen anual.
  definition periodic_self_assessment_required equals
    not (carries_out_only_exempt_operations_under_articles_20_and_26)

  # RIVA art. 71.1, párrafo cuarto, y 71.7: la exoneración anual depende además de que la
  # Administración tenga información suficiente, supuesto cuya concreción remite a Orden.
  definition annual_summary_return_required equals
    not (carries_out_only_exempt_operations_under_articles_20_and_26 or
      administration_has_sufficient_information)

  # RIVA art. 71.2: las declaraciones-liquidaciones se presentan por la sede electrónica AEAT.
  definition electronic_filing_required equals
    periodic_self_assessment_required or annual_summary_return_required

scope IvaInsolvencyPeriodSettlement:
  # RIVA art. 71.5: solo en el periodo en que se declara el concurso se presentan dos
  # declaraciones; el saldo previo favorable puede aplicarse a la posterior.
  definition two_declarations_required equals
    insolvency_declared_in_the_period

  definition compensation_between_both_declarations_available equals
    insolvency_declared_in_the_period and balance_in_favour_before_the_insolvency > $0
```
