# Oracle ciego — W4-IS-09

Los casos se calculan desde el art. 11.3.2.º LIS y la regla congelada en ADR 038 §11. El cargo o abono conserva el signo y se integra íntegro, salvo que concurran las tres condiciones: procede del cambio contable, se refiere a un ingreso o gasto de período anterior y este ya se integró en la base de aquellos períodos. En ese caso no vuelve a integrarse.

> Using Lis_accounting_policy_change

```catala
#[test]
declaration scope Test_W4IS09_Threshold_NegativeCent_Oracle:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Threshold_NegativeCent_Oracle:
  definition result.reserve_charge_or_credit_amount equals -$0.01
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals false
  definition result.integrated_in_prior_period_taxable_base equals false
  assertion result.amount_integrated_in_period = -$0.01

#[test]
declaration scope Test_W4IS09_Threshold_Zero_Oracle:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Threshold_Zero_Oracle:
  definition result.reserve_charge_or_credit_amount equals $0.00
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals false
  definition result.integrated_in_prior_period_taxable_base equals false
  assertion result.amount_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS09_Threshold_PositiveCent_Oracle:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_Threshold_PositiveCent_Oracle:
  definition result.reserve_charge_or_credit_amount equals $0.01
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals false
  definition result.integrated_in_prior_period_taxable_base equals false
  assertion result.amount_integrated_in_period = $0.01

#[test]
declaration scope Test_W4IS09_AlreadyIntegratedPriorItem_IsExcluded_Oracle:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_AlreadyIntegratedPriorItem_IsExcluded_Oracle:
  definition result.reserve_charge_or_credit_amount equals $125.00
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals true
  definition result.integrated_in_prior_period_taxable_base equals true
  assertion result.amount_integrated_in_period = $0.00

#[test]
declaration scope Test_W4IS09_NegativeCredit_RelatedToPriorButNotPreviouslyIntegrated_Oracle:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_NegativeCredit_RelatedToPriorButNotPreviouslyIntegrated_Oracle:
  definition result.reserve_charge_or_credit_amount equals -$125.00
  definition result.arises_from_accounting_criterion_change equals true
  definition result.relates_to_prior_period_income_or_expense equals true
  definition result.integrated_in_prior_period_taxable_base equals false
  assertion result.amount_integrated_in_period = -$125.00

#[test]
declaration scope Test_W4IS09_NotFromCriterionChange_IsOutsideOrdinal_Oracle:
  output result scope Lis_accounting_policy_change.LisAccountingPolicyChange

scope Test_W4IS09_NotFromCriterionChange_IsOutsideOrdinal_Oracle:
  definition result.reserve_charge_or_credit_amount equals $125.00
  definition result.arises_from_accounting_criterion_change equals false
  definition result.relates_to_prior_period_income_or_expense equals true
  definition result.integrated_in_prior_period_taxable_base equals true
  assertion result.amount_integrated_in_period = $0.00
```
