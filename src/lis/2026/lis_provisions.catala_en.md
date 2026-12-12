> Module Lis_provisions
> Using Fiscal_types

# W4-IS-02 — Provisiones y otros gastos: gastos no deducibles y límite de la provisión por garantías

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-02`; artículos: LIS 14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `566a33498b577ef3ec77d8dd9108eba721e45cbb8ce787edcb6c5c93d18a89d5`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LisProvisionClass:
  # Art. 14.1 a 14.6: clases de gastos por provisiones y otros gastos del art. 14. Los dos pagos
  # basados en instrumentos de patrimonio van separados: satisfecho en efectivo (art. 14.3.e) y
  # satisfecho mediante la entrega de los instrumentos (art. 14.6).
  -- PensionPlanContingencyProvision
  -- LongTermEmployeeBenefit
  -- ImplicitOrTacitObligationProvision
  -- OnerousContractProvision
  -- RestructuringProvision
  -- SalesReturnRiskProvision
  -- CashSettledShareBasedPaymentExpense
  -- EquitySettledShareBasedPaymentExpense
  -- EnvironmentalActionExpense

declaration scope LisProvisionDeduction:
  # Art. 14.1 a 14.6: deducibilidad de los gastos por provisiones y de los pagos con instrumentos
  # de patrimonio. `contributions_meet_article_14_2_requirements` es verdadero si concurre
  # cualquiera de los títulos del art. 14.2: contribución de promotor de plan de pensiones o a
  # plan de previsión social empresarial, o contingencia análoga con los requisitos 1.º a 3.º.
  # `restructuring_refers_to_legal_or_contractual_obligations` es la excepción del art. 14.3.c).
  # El reparto entre la parte deducible y la no deducible conserva el signo de la dotación: el
  # art. 14 no acota ningún importe a cero (ADR 023 §2).
  input provision_expense_amount content money
  input provision_class content LisProvisionClass
  input contributions_meet_article_14_2_requirements content boolean
  input environmental_plan_approved_by_tax_administration content boolean
  input equity_instruments_delivered_to_employees content boolean
  input restructuring_refers_to_legal_or_contractual_obligations content boolean
  internal provision_is_deductible content boolean
  output deductible_provision_expense content money
  output non_deductible_provision_expense content money

declaration scope LisWarrantyProvisionLimit:
  # Art. 14.9: gastos inherentes a los riesgos derivados de garantías de reparación y revisión.
  input live_sales_with_warranty content money
  input warranty_expenses_in_period_and_previous_two content money
  input sales_with_warranty_in_period_and_previous_two content money
  internal warranty_expense_ratio content decimal
  output maximum_warranty_provision_balance content money
```
