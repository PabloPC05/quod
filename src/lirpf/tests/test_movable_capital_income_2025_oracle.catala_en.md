> Using Movable_capital_income_2025

# Oracle ciego 2025: arts. 25–26 LIRPF

Texto fijado: `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`, arts. 25 y 26. El rendimiento
por dividendos e intereses y por cesión de capitales propios va a la base del ahorro; los
rendimientos del art. 25.4 van a la base general. Solo se deducen los gastos de administración y
depósito de valores negociables, y los de asistencia técnica y arrendamiento en sus supuestos.

```catala
#[test]
declaration scope SavingsMovableIncomeOracle_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope SavingsMovableIncomeOracle_2025:
  definition result.profit_participation_income equals $1,000.00
  definition result.share_premium_distribution_amount equals $0.00
  definition result.share_acquisition_value equals $0.00
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0.00
  definition result.benefits_distributed_from_equity_reserves equals $0.00
  definition result.unavailable_reserves_generated_after_acquisition equals $0.00
  definition result.interest_income equals $200.00
  definition result.price_deferral_consideration equals $0.00
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $1,050.00
  definition result.debt_securities_acquisition_value equals $1,000.00
  definition result.debt_securities_accessory_expenses equals $5.00
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0.00
  assertion result.gross_savings_movable_capital_income = $1,245.00
```

```catala
#[test]
declaration scope GeneralMovableIncomeOracle_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope GeneralMovableIncomeOracle_2025:
  definition result.intellectual_property_income equals $1,000.00
  definition result.intellectual_property_author_is_taxpayer equals false
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $200.00
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $300.00
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $400.00
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $1,900.00
```

```catala
#[test]
declaration scope NetMovableExpensesOracle_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope NetMovableExpensesOracle_2025:
  definition result.gross_movable_capital_income equals $3,100.00
  definition result.gross_general_movable_capital_income equals $1,900.00
  definition result.administration_and_deposit_expenses equals $40.00
  definition result.assistance_technical_and_lease_expenses equals $150.00
  definition result.generation_period_exceeds_two_years equals false
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals false
  assertion result.net_general_movable_capital_income = $1,750.00
  assertion result.movable_capital_income_reduction = $0.00
  assertion result.net_movable_capital_income = $2,910.00
```

```catala
#[test]
declaration scope NetMovableNoAdminExpenseDeductionOracle_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope NetMovableNoAdminExpenseDeductionOracle_2025:
  definition result.gross_movable_capital_income equals $1,200.00
  definition result.gross_general_movable_capital_income equals $0.00
  definition result.administration_and_deposit_expenses equals $40.00
  definition result.assistance_technical_and_lease_expenses equals $0.00
  definition result.generation_period_exceeds_two_years equals false
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals false
  assertion result.net_general_movable_capital_income = $0.00
  assertion result.net_movable_capital_income = $1,160.00
```

```catala
#[test]
declaration scope NetMovableIrregularReductionOracle_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope NetMovableIrregularReductionOracle_2025:
  definition result.gross_movable_capital_income equals $10,000.00
  definition result.gross_general_movable_capital_income equals $10,000.00
  definition result.administration_and_deposit_expenses equals $0.00
  definition result.assistance_technical_and_lease_expenses equals $900.00
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals true
  definition result.accrued_in_single_tax_period equals true
  assertion result.net_general_movable_capital_income = $9,100.00
  assertion result.movable_capital_income_reduction = $2,730.00
  assertion result.net_movable_capital_income = $6,370.00
```
