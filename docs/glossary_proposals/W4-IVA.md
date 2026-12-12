# W4-IVA — Impuesto sobre el Valor Añadido, núcleo (Oleada 4C)

Términos nuevos que introducen los catorce módulos de la Oleada 4C, en el formato de `docs/GLOSSARY.md`
(término BOE | identificador Catala | tipo | artículo). Los identificadores son los de la `catala-metadata`
congelada en `docs/wave4_backlog/iva_nucleo.json`; el inventario completo de campos, incluidos los locales que
nadie más consume, está en el fragmento y lo indexará `docs/SYMBOLS_INDEX.md` cuando el Integrador cablee los
módulos.

Tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`) y de `src/core/` (`Fiscal_types`,
`Fiscal_math`) no se redefinen ni se duplican: la oleada no usa ninguna declaración de `Fiscal_types` ni de
`Fiscal_math` en su metadata, y `accrual_date` se reutiliza con el significado del art. 90.dos LIVA («el tipo
impositivo aplicable a cada operación será el vigente en el momento del devengo»).

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Base imponible del impuesto | `taxable_base` | `money` | Arts. 78 y 79 LIVA |
| Cuota devengada del periodo | `accrued_vat_amount` | `money` | Arts. 90 y 91 LIVA |
| Cuota deducible del periodo | `deductible_amount` | `money` | Arts. 104 y 106 LIVA |
| Tipo impositivo aplicable a la operación | `applicable_tax_rate` | `decimal` | Arts. 90.uno y 91 LIVA |
| Clase de tipo aplicable | `operation_rate_class` | `IvaTaxRateClass` | Arts. 90.uno, 91.uno, 91.dos y 91.cuatro LIVA |
| Calificación de la operación a efectos de sujeción y exención | `operation_qualification` | `IvaOperationQualification` | Arts. 4, 5, 7 y 20 a 25 LIVA |
| Porcentaje de deducción de la prorrata | `deduction_percentage` | `integer` (`optional of integer` si el denominador puede ser cero) | Art. 104.dos y 104.dos, párrafo final LIVA |
| Fecha de devengo de la operación | `accrual_date` | `date` | Art. 90.dos LIVA (reutiliza el término de `Fiscal_types.TaxPeriod`) |
| Volumen de operaciones del año natural anterior | `annual_volume_of_operations_previous_year` | `money` | Arts. 80.cuatro.A.1.ª y 121 LIVA; RIVA art. 71.3 |
| Resultado de la liquidación del periodo | `settlement_result` | `money` | Arts. 99.uno LIVA y 71 RIVA |
| Importe a ingresar del periodo | `amount_to_pay` | `money` | Arts. 99.uno y 99.cinco LIVA; RIVA art. 71 |
| Importe a compensar en periodos posteriores | `amount_to_compensate` | `money` | Art. 99.cinco LIVA |
| Importe a devolver del periodo | `amount_to_refund` | `money` | Art. 115 LIVA |
| Saldo a favor objeto de devolución | `refundable_amount` | `money` | Art. 115.uno LIVA |

**Nota de colisión.** `taxable_base` ya está en el glosario §5 como «base liquidable del tipo de renta de que
se trate» (art. 80.2 LIRPF, `Beckham_regime` y `Differential_deductions`) y la Oleada 4B lo usa como base
imponible del art. 10 LIS. La Oleada 4C lo usa como base imponible del art. 78 LIVA. Los tres usos están en
módulos distintos y no se encadenan entre sí; el Integrador debe decidir si la fila del glosario §5 se
desdobla por impuesto o si se documenta el triple significado (ADR 014, consecuencias).

**Nota de unidad.** El porcentaje de prorrata es la única magnitud de la oleada que es un `integer` y no una
fracción `decimal` en [0, 1], porque el art. 104.dos manda redondearlo «en la unidad superior» (ADR 014 §2).
Los campos que lo aplican lo convierten a `decimal` con `decimal of porcentaje / 100`.

## W4-IVA-01 — `Iva_taxable_base` (art. 78)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Base imponible por el importe total de la contraprestación | `IvaTaxableBase` | `scope` | Art. 78.uno a 78.cuatro |
| Importe total de la contraprestación | `consideration_amount` | `money` | Art. 78.uno |
| Comisiones, portes, transporte, seguros y primas por prestaciones anticipadas | `commissions_freight_transport_and_insurance_amount` | `money` | Art. 78.dos.1.º |
| Intereses por aplazamiento exentos constados separadamente | `price_deferral_interest_amount` | `money` | Art. 78.dos.1.º, párrafo segundo |
| Parte de la contraprestación que excede del tipo usual de mercado (nunca es interés) | `interest_excess_over_usual_market_amount` | `money` | Art. 78.dos.1.º, párrafo cuarto |
| Subvenciones vinculadas directamente al precio | `subsidies_linked_to_price_amount` | `money` | Art. 78.dos.3.º |
| Tributos y gravámenes que recaen sobre la operación | `taxes_and_levies_amount` | `money` | Art. 78.dos.4.º |
| Percepciones retenidas en caso de resolución | `retained_perceptions_amount` | `money` | Art. 78.dos.5.º |
| Envases y embalajes cargados al destinatario | `packaging_and_containers_amount` | `money` | Art. 78.dos.6.º |
| Deudas asumidas por el destinatario | `debts_assumed_by_recipient_amount` | `money` | Art. 78.dos.7.º |
| Indemnizaciones que no son contraprestación | `indemnities_amount` | `money` | Art. 78.tres.1.º |
| Descuentos y bonificaciones previos o simultáneos | `prior_or_simultaneous_discounts_amount` | `money` | Art. 78.tres.2.º |
| Sumas pagadas en nombre y por cuenta del cliente | `sums_paid_in_name_and_on_behalf_of_client_amount` | `money` | Art. 78.tres.3.º |
| Cuota repercutida no consignada expresamente en factura | `vat_quota_not_expressly_charged_amount` | `money` | Art. 78.cuatro |
| La repercusión expresa del Impuesto es obligatoria | `express_vat_repercussion_is_mandatory` | `boolean` | Art. 78.cuatro, excepción 1.ª |
| Operación resuelta con percepciones retenidas | `transaction_is_resolved_with_retained_perceptions` | `boolean` | Art. 78.cuatro, excepción 2.ª, con el 78.dos.5.º |

## W4-IVA-02 — `Iva_base_special_rules` (art. 79)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Contraprestación no dineraria o parcialmente dineraria | `IvaNonMonetaryConsideration` | `scope` | Art. 79.uno |
| Operación con precio único de bienes y servicios de distinta naturaleza | `IvaMixedOperationSplit` | `scope` | Art. 79.dos |
| Clase de autoconsumo o de transferencia de bienes | `IvaSelfConsumptionClass` | `enumeration` de 4 constructores | Art. 79.tres y 79.cuatro |
| Base imponible del autoconsumo y de la transferencia | `IvaSelfConsumptionBase` | `scope` | Art. 79.tres y 79.cuatro |
| Operación entre partes vinculadas | `IvaLinkedPartyBase` | `scope` | Art. 79.cinco |
| Valor normal de mercado | `normal_market_value` | `money` | Art. 79.cinco |
| Clase de operación de comisión en nombre propio | `IvaCommissionOperationClass` | `enumeration` de 4 constructores | Art. 79.seis a 79.nueve |
| Base imponible de las operaciones del comitente y del comisionista | `IvaCommissionBase` | `scope` | Art. 79.seis a 79.nueve |
| Oro de inversión aportado por el destinatario | `IvaInvestmentGoldSuppliedBase` | `scope` | Art. 79.diez |
| Contraprestación en moneda distinta de la española | `IvaForeignCurrencyBase` | `scope` | Art. 79.once |
| Tipo de cambio vendedor del Banco de España vigente al devengo | `bank_of_spain_selling_rate_at_accrual` | `decimal` | Art. 79.once |
| Importe de la operación en proporción al valor de mercado | `goods_taxable_base`, `services_taxable_base` | `money` | Art. 79.dos |

## W4-IVA-03 — `Iva_base_modification` (art. 80)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Reducciones de la base por envases devueltos, descuentos posteriores y operación sin efecto | `IvaBaseReduction` | `scope` | Art. 80.uno y 80.dos |
| Causa de conclusión del concurso del art. 176.1 de la Ley Concursal | `IvaInsolvencyConclusionGround` | `enumeration` de 4 constructores | Art. 80.tres, párrafo segundo |
| Reducción de la base por auto de declaración de concurso | `IvaInsolvencyBaseReduction` | `scope` | Art. 80.tres |
| Plazo del crédito incobrable (seis meses o un año) | `IvaUncollectibleCreditTerm` | `enumeration` de 2 constructores | Art. 80.cuatro.A.1.ª, párrafo tercero |
| Reducción proporcional por créditos incobrables | `IvaUncollectibleCreditReduction` | `scope` | Art. 80.cuatro |
| Importe del crédito impagado | `unpaid_credit_amount` | `money` | Art. 80.cuatro.A.1.ª |
| Plazo máximo para modificar la base | `reduction_deadline` | `date` | Art. 80.cuatro.B |
| Supuestos en que no procede la modificación | `IvaBaseModificationExclusion` | `scope` | Art. 80.cinco, reglas 1.ª a 4.ª |
| Crédito a favor de la Hacienda Pública por la rectificación del destinatario | `IvaTreasuryCreditOnModification` | `scope` | Art. 80.cinco, regla 5.ª |
| Base imponible provisional | `IvaProvisionalTaxableBase` | `scope` | Art. 80.seis |

## W4-IVA-04 — `Iva_tax_rate` (arts. 90 y 91)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Calificación de la operación (sujeta y no exenta, exenta, no sujeta) | `IvaOperationQualification` | `enumeration` de 3 constructores | Arts. 4, 5, 7 y 20 a 25 |
| Clase de tipo (21, 10, 4 y 0 por ciento) | `IvaTaxRateClass` | `enumeration` de 4 constructores | Arts. 90.uno, 91.uno, 91.dos y 91.cuatro |
| Consecuencia de la calificación | `IvaTaxableEvent` | `scope` | Arts. 4 a 7 y 20 a 25 |
| Sujeto al impuesto / exento / sujeto y no exento | `is_subject_to_tax`, `is_exempt_from_tax`, `is_taxable_operation` | `boolean` | Arts. 4, 5 y 20 a 25 |
| Tipo aplicable a la operación | `IvaTaxRate` | `scope` | Arts. 90.uno y 91 |
| Cuota devengada | `IvaTaxAmount` | `scope` | Arts. 90 y 91 con los arts. 78 y 79 |

## W4-IVA-05 — `Iva_deduction_right` (arts. 92, 93 y 94)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Origen de la cuota deducible | `IvaDeductibleQuotaOrigin` | `enumeration` de 4 constructores | Art. 92.uno |
| Clase de operación de destino | `IvaDestinationOperationClass` | `enumeration` de 3 constructores | Art. 94.uno |
| Cuotas tributarias deducibles | `IvaDeductionRight` | `scope` | Art. 92 |
| Requisitos subjetivos de la deducción | `IvaDeductionTaxpayerRequirement` | `scope` | Art. 93.uno y 93.dos |
| Criterio razonable y homogéneo de imputación | `IvaActivityAllocationDeduction` | `scope` | Art. 93.cinco |
| Operaciones que originan el derecho a deducir | `IvaDestinationOperationDeduction` | `scope` | Art. 94.uno |
| Deducción de los medios de transporte nuevos entregados ocasionalmente | `IvaOccasionalTransportDeduction` | `scope` | Art. 94.dos |
| Límite de la deducción | `IvaDeductionCap` | `scope` | Art. 94.tres |
| Proporción de operaciones sujetas sobre el total de ingresos | `deductible_percentage` | `decimal` | Art. 93.cinco |

## W4-IVA-06 — `Iva_deduction_limits` (arts. 95 y 96)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de no afectación | `IvaNonAffectationClass` | `enumeration` de 5 constructores | Art. 95.dos |
| Grado de afectación del bien | `IvaAffectationDeduction` | `scope` | Art. 95.uno y 95.dos |
| Clase de vehículo | `IvaVehicleClass` | `enumeration` de 2 constructores | Art. 95.tres, regla 2.ª |
| Presunción de afectación de vehículos (50 y 100 por 100) | `IvaInvestmentGoodsAffectationDeduction` | `scope` | Art. 95.tres |
| Grado de utilización aplicado | `applied_business_use_share` | `decimal` | Art. 95.tres |
| Clase de gasto no deducible | `IvaNonDeductibleExpenseClass` | `enumeration` de 5 constructores | Art. 96.uno |
| Exclusiones y restricciones del derecho a deducir | `IvaNonDeductibleExpenses` | `scope` | Art. 96.uno a 96.tres |

## W4-IVA-07 — `Iva_deduction_requirements` (arts. 97 y 98)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Documento justificativo del derecho a la deducción | `IvaDeductionSupportingDocumentClass` | `enumeration` de 5 constructores | Art. 97.uno |
| Requisitos formales de la deducción | `IvaDeductionFormalRequirements` | `scope` | Art. 97.uno a 97.cuatro |
| Cuota expresa y separadamente consignada | `quota_expressly_and_separately_stated` | `money` | Art. 97.tres |
| Porción de base y cuota de cada adquirente en común | `share_of_base_and_quota_stated_in_invoice` | `decimal` | Art. 97.cuatro |
| Regla de nacimiento del derecho a deducir | `IvaDeductionAccrualRule` | `enumeration` de 4 constructores | Art. 98.uno y 98.tres a 98.cinco |
| Fecha de nacimiento del derecho a deducir | `deduction_right_accrual_date` | `date` | Art. 98 |
| Nacimiento del derecho a deducir | `IvaDeductionAccrual` | `scope` | Art. 98 |

## W4-IVA-08 — `Iva_deduction_exercise` (arts. 99 y 100)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Momento en que las cuotas se entienden soportadas | `IvaSupportedQuotaTiming` | `scope` | Art. 99.cuatro |
| Fecha en que se entienden soportadas las cuotas | `quota_supported_date` | `date` | Art. 99.cuatro |
| Rectificación por alteración del destino previsible | `IvaDestinationRectification` | `scope` | Art. 99.dos |
| Plazo de cuatro años y caducidad del derecho | `IvaDeductionExerciseDeadline` | `scope` | Art. 99.tres y art. 100 |
| Plazo para ejercitar la deducción | `deduction_exercise_deadline` | `date` | Art. 99.tres |
| Caducidad del derecho a la deducción | `deduction_right_has_lapsed` | `boolean` | Art. 100 |
| Compensación del exceso de cuotas deducibles | `IvaExcessCompensation` | `scope` | Art. 99.cinco |
| Saldo a favor compensable | `excess_amount` | `money` | Art. 99.cinco |
| Plazo para compensar el exceso | `compensation_deadline` | `date` | Art. 99.cinco |

## W4-IVA-09 — `Iva_prorrata_general` (arts. 102, 103 y 104)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Procedencia de la regla de prorrata | `IvaProrrataApplicability` | `scope` | Art. 102 |
| Clase de prorrata (general o especial) | `IvaProrrataClass` | `scope` | Art. 103 |
| Exceso de la prorrata general en un 10 por ciento o más | `general_exceeds_special_by_ten_percent_or_more` | `boolean` | Art. 103.dos.2.º |
| Porcentaje de la prorrata general | `IvaGeneralProrrataPercentage` | `scope` | Art. 104.dos a 104.cuatro |
| Porcentaje de deducción redondeado en la unidad superior | `deduction_percentage` | `optional of integer` | Art. 104.dos, párrafo final |
| Operaciones que no se computan en la prorrata | `operations_not_computable_amount` | `money` | Art. 104.tres |
| Cuotas deducibles del periodo con el porcentaje de prorrata | `IvaProrrataDeductionAmount` | `scope` | Art. 104.uno |

## W4-IVA-10 — `Iva_prorrata_special` (arts. 105 y 106)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Porcentaje provisional de deducción | `IvaProvisionalProrrataPercentage` | `scope` | Art. 105.uno a 105.tres |
| Porcentaje provisional aplicado | `provisional_deduction_percentage` | `optional of integer` | Art. 105.uno |
| Prorrata definitiva y regularización de las deducciones provisionales | `IvaDefinitiveProrrataAndRegularisation` | `scope` | Art. 105.cuatro y 105.seis |
| Regularización de las deducciones provisionales | `provisional_regularisation_amount` | `money` | Art. 105.cuatro |
| Prorrata de la actividad interrumpida | `IvaInterruptedActivityProrrata` | `scope` | Art. 105.cinco |
| Prorrata especial | `IvaSpecialProrrataDeduction` | `scope` | Art. 106 |

## W4-IVA-11 — `Iva_investment_goods_regularisation` (arts. 107, 108 y 109)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de bien excluido de la consideración de bien de inversión | `IvaNonInvestmentGoodClass` | `enumeration` de 5 constructores | Art. 108.dos |
| Concepto de bien de inversión | `IvaInvestmentGoodConcept` | `scope` | Art. 108.uno y 108.dos |
| Valor del bien por debajo del umbral en pesetas | `other_good_value_below_the_applicable_threshold` | `boolean` | Art. 108.dos.5.º (ADR 014 §4) |
| Años del período de regularización | `IvaInvestmentGoodsRegularisationYears` | `scope` | Art. 107.uno, párrafo segundo, y 107.tres |
| Número de años regularizables (5 o 10) | `regularisation_years` | `integer` | Arts. 107 y 109 |
| Procedencia de la regularización | `IvaInvestmentGoodsRegularisationTrigger` | `scope` | Art. 107.uno, párrafo tercero, y 107.dos |
| Diferencia de más de diez puntos | `difference_exceeds_ten_points` | `boolean` | Art. 107.uno, párrafo tercero |
| Cuantía del ingreso o de la deducción complementarios | `IvaInvestmentGoodsRegularisationAmount` | `scope` | Art. 109 |
| Cuantía de la regularización | `regularisation_amount` | `money` | Art. 109, regla 3.ª |
| Periodo de liquidación de la regularización | `IvaRegularisationLiquidationPeriod` | `enumeration` de 2 constructores | Art. 107.siete |
| Subrogación y pérdida definitiva del bien | `IvaInvestmentGoodsRegularisationExclusion` | `scope` | Art. 107.cinco y 107.seis |

## W4-IVA-12 — `Iva_investment_goods_delivery` (art. 110)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Regularización única por entrega del bien de inversión | `IvaInvestmentGoodsDeliveryRegularisation` | `scope` | Art. 110.uno a 110.tres |
| Años que quedan del período de regularización | `remaining_regularisation_years` | `integer` | Art. 110.uno |
| Deducción complementaria | `complementary_deduction_amount` | `money` | Art. 110.uno.1.º |
| Ingreso complementario | `complementary_income_amount` | `money` | Art. 110.uno.2.º |
| Cuota devengada por la entrega del bien | `vat_charged_on_the_delivery_amount` | `money` | Art. 110.uno.1.º, párrafo segundo |
| Exclusión de las operaciones del art. 7.1.º | `IvaInvestmentGoodsDeliveryExclusion` | `scope` | Art. 110.cuatro |

## W4-IVA-13 — `Iva_refund` (art. 115)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Devolución del saldo a favor | `IvaRefundOfCreditBalance` | `scope` | Art. 115.uno y 115.dos |
| Saldo a favor al final del año natural | `credit_balance_at_year_end` | `money` | Art. 115.uno |
| Plazo de seis meses para la liquidación provisional | `IvaRefundAdministrationDeadline` | `scope` | Art. 115.tres |
| Fecha límite de la liquidación provisional | `provisional_assessment_deadline` | `date` | Art. 115.tres |
| Inicio del devengo del interés de demora | `late_payment_interest_accrual_start_date` | `date` | Art. 115.tres, párrafo quinto |

## W4-IVA-14 — `Iva_period_settlement` (RIVA art. 71)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Periodo de liquidación (trimestral o mensual) | `IvaSettlementPeriodClass` | `enumeration` de 2 constructores | RIVA art. 71.3 |
| Periodo de liquidación aplicable | `IvaSettlementPeriod` | `scope` | RIVA art. 71.3 |
| Plazo de presentación de la declaración-liquidación | `IvaSettlementFilingDeadline` | `scope` | RIVA art. 71.4 |
| Fecha límite de presentación | `filing_deadline` | `date` | RIVA art. 71.4 |
| Liquidación del periodo | `IvaPeriodSettlement` | `scope` | LIVA art. 99.uno y RIVA art. 71 |
| Cuota deducible total del periodo | `deductible_vat_amount` | `money` | LIVA arts. 99.uno y 104 a 106 |
| Compensación pendiente de periodos anteriores | `pending_compensation_from_previous_periods` | `money` | LIVA art. 99.cinco |
| Saldo final tras la compensación | `final_balance_after_compensation` | `money` | LIVA art. 99.cinco |
| Obligaciones formales del periodo | `IvaSettlementObligations` | `scope` | RIVA art. 71.1, 71.2, 71.7 y 71.8 |
| Declaración-resumen anual (Modelo 390) | `annual_summary_return_required` | `boolean` | RIVA art. 71.7 |
| Presentación electrónica obligatoria | `electronic_filing_required` | `boolean` | RIVA art. 71.2 |
| Doble declaración en el periodo del concurso | `IvaInsolvencyPeriodSettlement` | `scope` | RIVA art. 71.5 |

## Términos que NO se proponen al glosario

- Las etiquetas de regla (`label`) de cada módulo: son locales y no forman parte de ningún contrato
  `produces`/`consumes`.
- Los constructores de las ocho enumeraciones y los nombres de los `scope` ya figuran en la tabla de su
  ticket, que es la propuesta de alta.
- Cualquier variante del calendario de días inhábiles, del tipo del interés de demora o del contenido de los
  Modelos 303 y 390: no se modelan (ADR 014 §8 y §11).
