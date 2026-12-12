> Module Lis_related_party_transactions
> Using Fiscal_types

# W4-IS-04 — Operaciones vinculadas: límite de gastos financieros, valoración y ajuste del art. 18.11

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-04`; artículos: LIS 16, LIS 17, LIS 18). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `206f9c2e7775b169aa21dc5a3f3f6f6ef26867c5d875da6c1deabf669ac43324`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LisNetFinancialExpensesDeduction:
  # Art. 16.1 a 16.6: límite del 30 por ciento del beneficio operativo y umbral de 1 millón.
  input net_financial_expenses content money
  input operating_profit content money
  input tax_period_days content integer
  input entity_is_credit_institution_or_insurer content boolean
  input period_is_entity_extinction content boolean
  input acquisition_debt_at_most_70_percent_of_price content boolean
  internal thirty_percent_limit content money
  internal million_euro_limit content money
  internal applicable_financial_expense_limit content money
  output deductible_net_financial_expenses content money
  output non_deductible_net_financial_expenses content money
  output unused_limit_to_carry_forward content money

declaration scope LisMarketValueIncome:
  # Art. 17.5: integración de la diferencia entre el valor de mercado y el valor fiscal.
  input market_value_of_element content money
  input tax_value_of_element content money
  output integrated_income content money

declaration scope LisCapitalReductionIncome:
  # Art. 17.6, 17.7 y 17.10: reducción de capital, prima de emisión y distribución de beneficios.
  input market_value_of_element_received content money
  input tax_value_of_participation content money
  input capital_reduction_returns_contributions content boolean
  output integrated_income content money

declaration scope LisRelatedPartyDocumentation:
  # Art. 18.3: documentación específica, contenido simplificado y sus excepciones.
  input net_turnover_amount content money
  input counterparty_transactions_amount content money
  input transaction_is_business_transfer content boolean
  input transaction_is_share_transfer content boolean
  input transaction_is_real_estate content boolean
  input transaction_is_intangible_asset content boolean
  input entity_and_counterparty_in_same_fiscal_group content boolean
  input objective_estimation_related_party_transaction content boolean
  internal simplified_documentation_applicable content boolean
  output simplified_documentation_required content boolean
  output specific_documentation_required content boolean

declaration scope LisRelatedPartyProfessionalServices:
  # Art. 18.6: presunción de valor de mercado en los servicios del socio profesional.
  input professional_activity_income_share content decimal
  input partners_remuneration_over_prior_result content decimal
  input partner_remuneration_amount content money
  input average_salary_of_comparable_employees content money
  input public_multiple_income_indicator content money
  input comparable_employees_exist content boolean
  internal minimum_remuneration_per_partner content money
  output market_value_presumption_applicable content boolean

declaration scope LisRelatedPartyDifferenceAllocation:
  # Art. 18.11: tratamiento de la diferencia entre el valor convenido y el valor de mercado.
  input agreed_value content money
  input market_value content money
  input participation_percentage content decimal
  internal difference_favouring_partner content money
  internal difference_favouring_entity content money
  output own_funds_remuneration_amount content money
  output partner_profit_distribution_amount content money
  output partner_income_amount content money
  output partner_liberality_amount content money
```
