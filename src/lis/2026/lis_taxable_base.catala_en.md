> Module Lis_taxable_base
> Using Fiscal_types

# W4-IS-07 — Concepto y determinación de la base imponible e imputación temporal

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`; artículos: LIS 10, LIS 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

**Recongelado del 2026-12-15 (`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`).** Esta spec
sustituye a la que originó las entregas de las PR #14 y #15, que queda **anulada**: el contrato anterior
publicaba `total_consideration * collected_share`, que algebraicamente son los cobros y no la renta, y lo
publicaba acumulado. La huella vigente es
`1edff446d12b9fb92dfbea169e4dbabb5c246ea039af8ae800a2838f0979a4be`. Una entrega calculada contra la huella anterior no sirve: hay que rehacerla sobre este texto.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `1edff446d12b9fb92dfbea169e4dbabb5c246ea039af8ae800a2838f0979a4be`) al implementar el bloque `catala`.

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

declaration scope LisDeferredPriceOperation:
  # Art. 11.4, párrafos primero a cuarto: renta de la operación imputable al período. La renta
  # (operation_rent) y la contraprestación (total_consideration) son magnitudes distintas: la
  # proporción se forma con los cobros exigibles sobre la contraprestación total y se aplica a la
  # renta, nunca a los cobros (ADR 038 §1).
  input total_consideration content money
  input operation_rent content money
  input instalments content list of LisDeferredInstalment
  input operation_accrual_date content date
  input last_or_only_instalment_due_date content date
  input period_end_date content date
  input previous_period_end_date content date
  input entity_applies_accrual_criterion content boolean
  input early_realisation_date content optional of date
  internal deferred_price_period_exceeds_one_year content boolean
  internal due_instalments_through_period_end content money
  internal due_instalments_through_previous_period_end content money
  internal payable_share_through_period_end content decimal
  internal payable_share_through_previous_period_end content decimal
  internal rent_imputable_through_period_end content money
  internal rent_imputable_through_previous_period_end content money
  output imputation_criterion content LisImputationCriterion
  output deferral_applies content boolean
  output imputable_income content money
  output pending_rent_not_integrated content money

declaration scope LisDeferredInstalmentCreditImpairment:
  # Art. 11.4, párrafo cuarto: el deterioro de los créditos no es deducible en la parte que
  # corresponde al importe del crédito pendiente de integración en la base imponible (ADR 038 §9).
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
  input no_lower_taxation_than_under_preceding_apartados content boolean
  input reversal_amount content money
  input reversal_of_non_deductible_expense content boolean
  internal accounting_record_is_effective content boolean
  internal expense_recording_requirement_not_met content boolean
  internal accrual_within_period content boolean
  internal accounting_record_within_period content boolean
  internal accounting_record_later_than_accrual content boolean
  internal accounting_record_earlier_than_accrual content boolean
  internal exception_applies_to_accounting_record_period content boolean
  internal imputation_period_is_accounting_record_period content boolean
  output imputation_outcome content LisImputationOutcome
  output deductible_expense content money
  output integrable_income content money
  output imputable_reversal_income content money
```
