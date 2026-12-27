> Using Lis_accounting_policy_change

# Tests (Coder) — W4-IS-09

```catala
#[test]
declaration scope Test_W4IS09_Default_Integrates:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Default_Integrates:
  definition result.reserve_charge_or_credit_amount equals -$125.00
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals false
  definition result.integrated_in_prior_period_taxable_base equals false
  assertion result.amount_integrated_in_period = -$125.00

#[test]
declaration scope Test_W4IS09_Prior_Period_Excluded:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Prior_Period_Excluded:
  definition result.reserve_charge_or_credit_amount equals $125.00
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals true
  definition result.integrated_in_prior_period_taxable_base equals true
  assertion result.amount_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS09_Not_Accounting_Change:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Not_Accounting_Change:
  definition result.reserve_charge_or_credit_amount equals $125.00
  definition result.arises_from_accounting_criterion_change equals false
  definition result.relates_to_prior_period_income_or_expense equals true
  definition result.integrated_in_prior_period_taxable_base equals true
  assertion result.amount_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS09_Negative_Amount:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Negative_Amount:
  definition result.reserve_charge_or_credit_amount equals -$0.01
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals false
  definition result.integrated_in_prior_period_taxable_base equals false
  assertion result.amount_integrated_in_period = -$0.01

```
