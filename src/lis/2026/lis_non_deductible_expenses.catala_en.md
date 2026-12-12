> Module Lis_non_deductible_expenses
> Using Fiscal_types

# W4-IS-03 — Gastos no deducibles: relación del art. 15 y límite de las indemnizaciones por extinción

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-03`; artículos: LIS 15). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a5d5ee81744be5998603987588e4ade01ec6fae574b14e29eeb6f2f6c028b81f`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LisNonDeductibleExpenseClass:
  # Art. 15, letras a) a n): gastos que no tienen la consideración de fiscalmente deducibles.
  -- OwnFundsRemuneration
  -- CorporateIncomeTaxAccounting
  -- FinesAndPenalties
  -- GamblingLosses
  -- GiftsAndLiberalities
  -- ActsContraryToLegalOrder
  -- TaxHavenServices
  -- IntragroupAcquisitionFinancingExpenses
  -- SeverancePayments
  -- EquityImpairmentLosses
  -- FairValueDecreases
  -- DocumentedLegalActsDuty
  -- Article38BisDeductedExpenses

declaration structure LisExpenseItem:
  # Art. 15: un gasto del período con los hechos que el precepto exige para calificarlo.
  data expense_amount content money
  data expense_class content LisNonDeductibleExpenseClass
  data effective_transaction_proven content boolean
  data valid_economic_reasons_proven content boolean
  data is_customer_or_supplier_entertainment content boolean
  data is_customary_personnel_expense content boolean
  data is_sales_promotion_expense content boolean
  data is_correlated_with_income content boolean
  data is_high_management_director_remuneration content boolean
  data prior_increase_in_taxable_base content money

declaration scope LisNonDeductibleExpenses:
  # Art. 15: calificación de los gastos del período y límite del 1 por ciento de la cifra de
  # negocios para las atenciones a clientes o proveedores.
  input expenses content list of LisExpenseItem
  input net_turnover_amount content money
  internal customer_entertainment_limit content money
  internal customer_entertainment_deductible_amount content money
  internal deductible_amount_by_item content list of money
  output deductible_expenses content money
  output non_deductible_expenses content money

declaration scope LisSeverancePaymentDeduction:
  # Art. 15.i): límite del mayor de 1 millón de euros y del importe obligatorio del Estatuto.
  input severance_payment_for_each_recipient content list of money
  input mandatory_employment_statute_amount content money
  internal deductible_threshold_per_recipient content money
  output deductible_severance_payments content money
  output non_deductible_severance_payments content money
```
