> Module Lis_taxable_base
> Using Fiscal_types

# W4-IS-07 — Concepto y determinación de la base imponible e imputación temporal

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-07`; artículos: LIS 10, LIS 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `470699b87edb8971dbe8c7c90c0e683d5ea1113d9f11b43b9affd15c3423ff97`) al implementar el bloque `catala`.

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

declaration scope LisDeferredPriceOperation:
  # Art. 11.4: operaciones a plazos o con precio aplazado.
  input total_consideration content money
  input collected_instalments content list of money
  input accrual_date content date
  input last_or_only_instalment_due_date content date
  input entity_applies_accrual_criterion content boolean
  internal deferred_price_period_exceeds_one_year content boolean
  internal collected_share content decimal
  output deferral_applies content boolean
  output imputable_income content money

declaration scope LisDeferredInstalmentCreditImpairment:
  # Art. 11.4, párrafo cuarto: el deterioro de los créditos no es deducible en la parte no
  # integrada en la base imponible por aplicación del criterio de cobro.
  input impairment_loss_amount content money
  input income_not_yet_integrated content money
  output deductible_impairment_loss content money

declaration scope LisAccountingImputation:
  # Art. 11.3.1.º, 11.5 y 11.6: inscripción contable de ingresos y gastos y reversión de gastos y
  # deterioros.
  input expense_amount content money
  input expense_recorded_in_profit_and_loss_account content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input reversal_amount content money
  input reversal_of_non_deductible_expense content boolean
  output deductible_expense content money
  output imputable_reversal_income content money
```
