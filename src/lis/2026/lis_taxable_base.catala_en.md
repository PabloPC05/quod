> Module Lis_taxable_base
> Using Fiscal_types

# W4-IS-07 — Concepto y determinación de la base imponible e imputación temporal

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`; artículos: LIS 10, LIS 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

**Recongelado del 2026-12-15 (`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`) y revisión r2 del
mismo día (revisión GitHub `6350916191`).** Esta spec sustituye a la que originó las entregas de las PR
#14 y #15, que queda **anulada**: el contrato anterior publicaba `total_consideration * collected_share`,
que algebraicamente son los cobros y no la renta, y lo publicaba acumulado. La revisión r2 cierra cinco
huecos del primer recongelado: la renta a plazos entra en el resultado contable por su **delta
fiscal-contable** (`tax_adjustment_amount` = renta fiscal del período − renta ya contabilizada en el
período), el calendario de vencimientos se **valida** (`deferred_price_input_status`) en vez de taparse
con el tope del 100 %, y la prueba de no tributación inferior distingue la prueba negativa de la prueba
**no disponible** (`LisLowerTaxationProof`); el importe del crédito del párrafo cuarto deja de estar
cableado a la renta pendiente y el anticipo parcial se declara no determinable. La huella vigente es
`e01b3ecfe4271bda1a4a6472c8da2c8eb5276daf0ac20d3d3a6c5d056bab8545`. Una entrega calculada contra una huella anterior no sirve: hay que rehacerla sobre este texto.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e01b3ecfe4271bda1a4a6472c8da2c8eb5276daf0ac20d3d3a6c5d056bab8545`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LisTaxAdjustment:
  # Art. 10.3: corrección del resultado contable por aplicación de los preceptos de esta Ley, con
  # el signo que resulte (positiva si aumenta la base imponible, negativa si la disminuye).
  data adjustment_amount content money

declaration scope LisTaxableBase:
  # Art. 10.1 y 10.3: la base imponible es la renta obtenida en el período minorada por la
  # compensación de bases imponibles negativas de períodos anteriores.
  input accounting_result content money
  input tax_adjustments content list of LisTaxAdjustment
  input prior_period_loss_offset content money
  internal income_before_loss_offset content money
  output taxable_base content money

declaration structure LisDeferredInstalment:
  # Art. 11.4, párrafo segundo: cada pago sucesivo (o el único) con su importe y su vencimiento.
  data instalment_amount content money
  data instalment_due_date content date

declaration enumeration LisImputationCriterion:
  # Art. 11.4, párrafo primero: criterio de imputación que resulta aplicable a la operación.
  -- DueInstalmentsOfDeferredPrice
  -- AccrualByEntityElection
  -- AccrualNotADeferredOperation

declaration enumeration LisDeferredPriceInputStatus:
  # Art. 11.4: coherencia del calendario y de los importes recibidos. Con un estado distinto de
  # DeferredPriceInputsCoherent las salidas de LisDeferredPriceOperation no son publicables: el
  # tope del 100 % es una guarda aritmética, no una licencia (ADR 038 §10.6 y §10.8).
  -- DeferredPriceInputsCoherent
  -- DeferredPriceInputsIncoherent
  -- PartialEarlyRealisationNotDeterminable

declaration scope LisDeferredPriceOperation:
  # Art. 11.4, párrafos primero a cuarto: renta de la operación imputable al período y ajuste
  # fiscal-contable que la lleva al resultado contable. La renta (operation_rent) y la
  # contraprestación (total_consideration) son magnitudes distintas: la proporción se forma con
  # los cobros exigibles sobre la contraprestación total y se aplica a la renta, nunca a los
  # cobros (ADR 038 §1 y §4).
  input total_consideration content money
  input operation_rent content money
  input accounting_rent_in_period content money
  input instalments content list of LisDeferredInstalment
  input operation_accrual_date content date
  input last_or_only_instalment_due_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input entity_applies_accrual_criterion content boolean
  input entity_accrual_election_stable_across_periods content boolean
  input early_realisation_date content optional of date
  input early_realisation_covers_all_deferred_amounts content boolean
  internal deferred_price_period_exceeds_one_year content boolean
  internal period_closes_are_ordered content boolean
  internal instalments_are_ordered_and_not_before_operation_accrual content boolean
  internal last_instalment_matches_maximum_due_date content boolean
  internal instalments_sum_matches_total_consideration content boolean
  internal amounts_are_not_negative content boolean
  internal early_realisation_not_before_operation_accrual content boolean
  internal deferred_price_inputs_are_coherent content boolean
  internal due_instalments_through_period_end content money
  internal due_instalments_through_previous_period_end content money
  internal payable_share_through_period_end content decimal
  internal payable_share_through_previous_period_end content decimal
  internal rent_imputable_through_period_end content money
  internal rent_imputable_through_previous_period_end content money
  output deferred_price_input_status content LisDeferredPriceInputStatus
  output imputation_criterion content LisImputationCriterion
  output deferral_applies content boolean
  output imputable_income content money
  output pending_rent_not_integrated content money
  output tax_adjustment_amount content money

declaration scope LisDeferredInstalmentCreditImpairment:
  # Art. 11.4, párrafo cuarto: el deterioro de los créditos no es deducible en la parte que
  # corresponde al importe del crédito pendiente de integración en la base imponible. La lectura
  # del reparto está sin aprobar (ADR 038 §9 y §12 O-2): el importe no integrado entra como dato
  # del llamador y no se cablea a pending_rent_not_integrated, que es renta y no crédito.
  input impairment_loss_amount content money
  input total_receivable_amount content money
  input receivable_not_yet_integrated_amount content money
  internal non_deductible_share content decimal
  internal non_deductible_impairment content money
  output deductible_impairment_loss content money

declaration enumeration LisAccountingRecord:
  # Art. 11.3.1.º, párrafo primero: dónde quedó registrado contablemente el ingreso o el gasto.
  -- ProfitAndLossAccount
  -- ReserveAccount
  -- NotRecordedInAccounts

declaration enumeration LisImputationOutcome:
  # Art. 11.3.1.º, párrafos primero y segundo: qué se integra en el período que se calcula.
  -- ImputedInPeriodByAccrual
  -- ImputedInPeriodByAccountingRecord
  -- ImputedInAnotherPeriod
  -- ExpenseNotDeductible

declaration enumeration LisLowerTaxationProof:
  # Art. 11.3.1.º, párrafo segundo, in fine: resultado de la prueba de no tributación inferior.
  # ProofNotAvailable es un estado propio: no acredita nada y no se confunde con la prueba
  # negativa, que sí decide la excepción (ADR 038 §8.c).
  -- ProvenNoLowerTaxation
  -- ProvenLowerTaxation
  -- ProofNotAvailable

declaration enumeration LisAccountingRecordExceptionStatus:
  # Art. 11.3.1.º, párrafo segundo: por qué la excepción del registro contable se aplica o no.
  -- AccountingRecordExceptionNotApplicable
  -- AccountingRecordExceptionApplied
  -- AccountingRecordExceptionRejectedLowerTaxation
  -- AccountingRecordExceptionRejectedProofNotAvailable

declaration scope LisAccountingImputation:
  # Art. 11.3.1.º, párrafos primero y segundo, y arts. 11.5 y 11.6: registro contable, período
  # correcto de imputación y reversión de gastos y deterioros (ADR 038 §8).
  input item_is_expense content boolean
  input item_amount content money
  input accounting_record content LisAccountingRecord
  input reserve_account_backed_by_legal_or_regulatory_norm content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input accrual_date content date
  input accounting_record_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input no_lower_taxation_than_under_preceding_apartados content LisLowerTaxationProof
  input no_lower_taxation_evidence_periods content list of date
  input reversal_amount content money
  input reversal_of_non_deductible_expense content boolean
  internal accounting_record_is_effective content boolean
  internal expense_recording_requirement_not_met content boolean
  internal accrual_within_period content boolean
  internal accounting_record_within_period content boolean
  internal accounting_record_later_than_accrual content boolean
  internal accounting_record_earlier_than_accrual content boolean
  internal no_lower_taxation_proof_is_complete content boolean
  internal exception_applies_to_accounting_record_period content boolean
  internal imputation_period_is_accounting_record_period content boolean
  output accounting_record_exception_status content LisAccountingRecordExceptionStatus
  output imputation_outcome content LisImputationOutcome
  output deductible_expense content money
  output integrable_income content money
  output imputable_reversal_income content money
```
