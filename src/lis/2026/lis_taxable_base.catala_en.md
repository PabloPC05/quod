> Module Lis_taxable_base
> Using Fiscal_types

# W4-IS-07 — Concepto y determinación de la base imponible, imputación temporal y núcleo determinista de la renta de la operación a plazos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`; artículos: LIS 10, LIS 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

**Revisión r3 del 2026-12-15 (`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`).** Esta spec
sustituye a la del recongelado r2 y deja el ticket en un núcleo determinista: publica solo la renta
proporcional de los vencimientos, la base del art. 10 y el ordinal 2.º del art. 11.3.1.º con las
reversiones. El componente financiero, la opción por el devengo, el deterioro del párrafo cuarto y el
anticipo parcial **no se implementan aquí**: el contrato devuelve estado no determinista y
`amounts` `Absent`, y su modelado queda en el ticket bloqueado `W4-IS-10`. La salida es un resultado
discriminado (`LisDeferredRentOutcome`, `LisAccountingImputationOutcome`): un estado distinto del
determinista no es una cifra y no se puede consumir como renta ni como `$0.00`. La huella es
`999284407369b4f1383247e11da26c2a6962cd829d0ca5f996030c002ba0a687`. Una entrega calculada contra una huella anterior no sirve: hay que rehacerla sobre este texto.

No se lanza Coder ni Oracle de este contrato hasta la revisión personal del diff por ChatGPT
(ADR 038 §16.6).

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin cambios**
(huella `999284407369b4f1383247e11da26c2a6962cd829d0ca5f996030c002ba0a687`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LisTaxAdjustment:
  # Art. 10.3: corrección del resultado contable por aplicación de los preceptos de esta Ley, con
  # el signo que resulte (positiva si aumenta la base imponible, negativa si la disminuye).
  data adjustment_amount content money

declaration scope LisTaxableBase:
  # Art. 10.1 y 10.3: la base imponible es la renta obtenida en el período minorada por la
  # compensación de bases imponibles negativas de períodos anteriores. El scope no calcula las
  # correcciones: las recibe agregadas y no las presume. La salida es una suma de lo que aporta el
  # llamador: no publica estado y no acredita que tax_adjustments sea completo (ADR 038 §13 bis).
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
  # Art. 11.4, párrafo primero: criterio que el núcleo determinista puede afirmar. La opción por el
  # criterio del devengo no se presume (ADR 038 §12 O-3): su caso devuelve
  # AccrualElectionNotAccredited y no publica importe.
  -- DueInstalmentsOfDeferredPrice
  -- AccrualNotADeferredOperation

declaration enumeration LisDeferredRentStatus:
  # Art. 11.4: estado del contrato. Solo DeterministicRentComputed publica importes; los demás
  # estados no son una cifra y no se pueden consumir como renta (ADR 038 §10.8 y §16).
  -- DeterministicRentComputed
  -- DeferredPriceInputsIncoherent
  -- NotADeferredPriceOperation
  -- FinancialComponentNotSeparable
  -- AccrualElectionNotAccredited
  -- PartialEarlyRealisationNotDeterminable

declaration structure LisDeferredRentAmounts:
  # Art. 11.4, párrafos primero a tercero, y arts. 10.1 y 10.3: importes del período. Solo existen
  # cuando outcome_status es DeterministicRentComputed.
  data period_rent content money
  data pending_rent_not_integrated content money
  data tax_adjustment_amount content money

declaration structure LisDeferredRentOutcome:
  # Art. 11.4: resultado discriminado. `amounts` es `Absent` en todo estado distinto del
  # determinista, también cuando el motivo es una cuestión interpretativa abierta.
  data outcome_status content LisDeferredRentStatus
  data imputation_criterion content LisImputationCriterion
  data amounts content optional of LisDeferredRentAmounts

declaration scope LisDeferredPriceOperation:
  # Art. 11.4, párrafos primero a tercero: renta de la operación imputable al período y ajuste
  # fiscal-contable que la lleva al resultado contable. La renta (operation_rent) y la
  # contraprestación (total_consideration) son magnitudes distintas: la proporción se forma con
  # los cobros exigibles sobre la contraprestación total y se aplica a la renta, nunca a los
  # cobros (ADR 038 §1 y §4). El componente financiero, la opción por el devengo y el anticipo
  # parcial quedan fuera del núcleo (ADR 038 §12): con ellos el estado no es determinista y no
  # hay importe publicable.
  input total_consideration content money
  input operation_rent content money
  input accounting_rent_in_period content money
  input instalments content list of LisDeferredInstalment
  input operation_accrual_date content date
  input last_or_only_instalment_due_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input deferred_price_has_financial_component content boolean
  input entity_applies_accrual_criterion content boolean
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
  internal period_rent_amount content money
  internal pending_rent_amount content money
  internal tax_adjustment_delta content money
  internal outcome_status content LisDeferredRentStatus
  output outcome content LisDeferredRentOutcome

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

declaration structure LisLowerTaxationComparison:
  # Art. 11.3.1.º, párrafo segundo, in fine: la prueba se refiere al cálculo real de las dos
  # liquidaciones del período —cuota por los apartados anteriores y cuota siguiendo el registro
  # contable—, no a una fecha ni a un importe aislado (ADR 038 §8.c y §16.3).
  data evidence_period_end content date
  data quota_under_preceding_apartados content money
  data quota_under_accounting_record content money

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

declaration structure LisAccountingImputationDetermination:
  # Art. 11.3.1.º, párrafos primero y segundo, y arts. 11.5 y 11.6: calificación e importes del
  # período. O están todos o no hay determinación: el estado y el bloque no se pueden separar.
  data deductible_expense content money
  data integrable_income content money
  data imputable_reversal_income content money
  data imputation_outcome content LisImputationOutcome
  data exception_status content LisAccountingRecordExceptionStatus

declaration enumeration LisAccountingImputationStatus:
  # Art. 11.3.1.º: estado del contrato del ordinal 2.º. Con las fechas incoherentes no se publica
  # importe; el estado no se sustituye por un cero (ADR 038 §10.8 y §16.2).
  -- ImputationDetermined
  -- ImputationDatesIncoherent

declaration structure LisAccountingImputationOutcome:
  data outcome_status content LisAccountingImputationStatus
  data lower_taxation_proof content LisLowerTaxationProof
  data determination content optional of LisAccountingImputationDetermination

declaration scope LisAccountingImputation:
  # Art. 11.3.1.º, párrafos primero y segundo, y arts. 11.5 y 11.6: registro contable, período
  # correcto de imputación y reversión de gastos y deterioros (ADR 038 §8). La prueba de no
  # tributación inferior se deriva de cuotas comparadas, no de fechas.
  input item_is_expense content boolean
  input item_amount content money
  input accounting_record content LisAccountingRecord
  input reserve_account_backed_by_legal_or_regulatory_norm content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input accrual_date content date
  input accounting_record_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input no_lower_taxation_evidence content list of LisLowerTaxationComparison
  input reversal_amount content money
  input reversal_of_non_deductible_expense content boolean
  internal dates_are_coherent content boolean
  internal accounting_record_is_effective content boolean
  internal expense_recording_requirement_not_met content boolean
  internal accounting_record_later_than_accrual content boolean
  internal accounting_record_earlier_than_accrual content boolean
  internal no_lower_taxation_proof_is_complete content boolean
  internal no_lower_taxation_proof_from_evidence content LisLowerTaxationProof
  internal exception_applies_to_accounting_record_period content boolean
  internal imputation_period_is_accounting_record_period content boolean
  internal imputation_outcome_when_determined content LisImputationOutcome
  internal exception_status_when_determined content LisAccountingRecordExceptionStatus
  output outcome content LisAccountingImputationOutcome
```
