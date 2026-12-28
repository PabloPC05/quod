> Using Alava_social_security_reductions

# W2-VI-06 · Previsión social y aportaciones a favor de personas con discapacidad

ADR 081 · CCAA_ALAVA 70 · CCAA_ALAVA 71 · CCAA_ALAVA 72

```catala
#[test]
declaration scope Test_Alava_06_Zero_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Zero_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit5000Below_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit5000Below_Oracle:
  definition result.personal_contributions equals $4,999.99
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $4,999.99)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $4,999.99)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit5000At_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit5000At_Oracle:
  definition result.personal_contributions equals $5,000.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $5,000.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $5,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit5000Above_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit5000Above_Oracle:
  definition result.personal_contributions equals $5,000.01
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $5,000.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $5,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit10000Below_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit10000Below_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $9,999.99
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $9,999.99)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $9,999.99)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit10000At_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit10000At_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $10,000.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $10,000.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $10,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit10000Above_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit10000Above_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $10,000.01
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $10,000.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $10,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit4000Below_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit4000Below_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $3,999.99
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $3,999.99)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $3,999.99)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit4000At_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit4000At_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $4,000.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $4,000.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $4,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit4000Above_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit4000Above_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $4,000.01
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $4,000.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $4,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit2400Below_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit2400Below_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $2,399.99
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $2,399.99)
  assertion (result.social_security_reduction = $2,399.99)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit2400At_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit2400At_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $2,400.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $2,400.00)
  assertion (result.social_security_reduction = $2,400.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Limit2400Above_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Limit2400Above_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $2,400.01
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $2,400.00)
  assertion (result.social_security_reduction = $2,400.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_SpouseIncomeBelow_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_SpouseIncomeBelow_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $7,999.99
  definition result.spouse_contributions equals $2,500.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $2,400.00)
  assertion (result.social_security_reduction = $2,400.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_SpouseIncomeAt_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_SpouseIncomeAt_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $8,000.00
  definition result.spouse_contributions equals $2,500.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_SpouseIncomeAbove_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_SpouseIncomeAbove_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $8,000.01
  definition result.spouse_contributions equals $2,500.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Priority_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Priority_Oracle:
  definition result.personal_contributions equals $5,000.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $4,500.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $5,000.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $4,000.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $8,500.00)
  assertion (result.personal_plan_reduction = $1,500.00)
  assertion (result.spouse_reduction = $2,400.00)
  assertion (result.social_security_reduction = $12,400.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_JointCap_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_JointCap_Oracle:
  definition result.personal_contributions equals $500.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $9,000.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $2,000.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $10,000.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $10,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Proportional_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Proportional_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $5,500.00
  definition result.proportional_contributions equals true
  definition result.self_employed_contributions equals $2,000.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $7,500.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $7,500.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_NotProportional_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_NotProportional_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $5,500.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $2,000.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $4,000.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $4,000.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_CapitalBenefit_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_CapitalBenefit_Oracle:
  definition result.personal_contributions equals $1,000.00
  definition result.capital_benefit_limited_contributions equals $1,600.00
  definition result.integrated_capital_benefit_limit equals $400.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $1,400.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $1,400.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_CapitalBelowLimit_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_CapitalBelowLimit_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $200.00
  definition result.integrated_capital_benefit_limit equals $600.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $200.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $200.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Prior_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Prior_Oracle:
  definition result.personal_contributions equals $400.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $200.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $600.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $300.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $200.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $300.00
  definition result.prior_spouse_excess equals $100.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $1,600.00)
  assertion (result.personal_plan_reduction = $600.00)
  assertion (result.spouse_reduction = $400.00)
  assertion (result.social_security_reduction = $2,600.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_RetiredThisYear_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_RetiredThisYear_Oracle:
  definition result.personal_contributions equals $400.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $200.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $600.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $300.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $200.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $300.00
  definition result.prior_spouse_excess equals $100.00
  definition result.retired_at_accrual equals true
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $800.00)
  assertion (result.personal_plan_reduction = $400.00)
  assertion (result.spouse_reduction = $400.00)
  assertion (result.social_security_reduction = $1,600.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_SpouseRetiredThisYear_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_SpouseRetiredThisYear_Oracle:
  definition result.personal_contributions equals $400.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $200.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $600.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $300.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $200.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $300.00
  definition result.prior_spouse_excess equals $100.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals true
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $1,600.00)
  assertion (result.personal_plan_reduction = $600.00)
  assertion (result.spouse_reduction = $300.00)
  assertion (result.social_security_reduction = $2,500.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_AlreadyRetired_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_AlreadyRetired_Oracle:
  definition result.personal_contributions equals $400.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $200.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $600.00
  definition result.retired_before_period equals true
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $300.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $200.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $300.00
  definition result.prior_spouse_excess equals $100.00
  definition result.retired_at_accrual equals true
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $400.00)
  assertion (result.social_security_reduction = $400.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_SpouseAlreadyRetired_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_SpouseAlreadyRetired_Oracle:
  definition result.personal_contributions equals $400.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $200.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $600.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $300.00
  definition result.spouse_retired_before_period equals true
  definition result.prior_personal_excess equals $200.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $300.00
  definition result.prior_spouse_excess equals $100.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals true
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $1,600.00)
  assertion (result.personal_plan_reduction = $600.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $2,200.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_NegativeContribution_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_NegativeContribution_Oracle:
  definition result.personal_contributions equals -$100.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $200.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $200.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $200.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Percent65Zero_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent65Zero_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Percent65Below_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent65Below_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.6499
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Percent65At_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent65At_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $1,000.00)

#[test]
declaration scope Test_Alava_06_Percent65Above_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent65Above_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.6501
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $1,000.00)

#[test]
declaration scope Test_Alava_06_Percent33Zero_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent33Zero_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Percent33Below_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent33Below_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.3299
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Percent33At_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent33At_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.33
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $1,000.00)

#[test]
declaration scope Test_Alava_06_Percent33Above_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Percent33Above_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.3301
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $1,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $1,000.00)

#[test]
declaration scope Test_Alava_06_BeneficiaryZero_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_BeneficiaryZero_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.0
      -- representative_guardianship: true
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_RemainderZero_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_RemainderZero_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $1,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $1,000.00)

#[test]
declaration scope Test_Alava_06_BeneficiaryBelow_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_BeneficiaryBelow_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.0
      -- representative_guardianship: true
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $24,249.99
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $24,249.99)

#[test]
declaration scope Test_Alava_06_RemainderBelow_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_RemainderBelow_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,249.99
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $1,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.01)

#[test]
declaration scope Test_Alava_06_BeneficiaryAt_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_BeneficiaryAt_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.0
      -- representative_guardianship: true
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $24,250.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $24,250.00)

#[test]
declaration scope Test_Alava_06_RemainderAt_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_RemainderAt_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,250.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $1,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_BeneficiaryAbove_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_BeneficiaryAbove_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.0
      -- representative_guardianship: true
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $24,250.01
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $24,250.00)

#[test]
declaration scope Test_Alava_06_RemainderAbove_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_RemainderAbove_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,250.01
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $1,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_ThirdPartyZero_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_ThirdPartyZero_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_ThirdPartyBelow_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_ThirdPartyBelow_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $7,999.99
      -- total_eligible_third_party_contributions: $7,999.99
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $7,999.99)

#[test]
declaration scope Test_Alava_06_ThirdPartyAt_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_ThirdPartyAt_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $8,000.00
      -- total_eligible_third_party_contributions: $8,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $8,000.00)

#[test]
declaration scope Test_Alava_06_ThirdPartyAbove_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_ThirdPartyAbove_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $8,000.01
      -- total_eligible_third_party_contributions: $8,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $8,000.00)

#[test]
declaration scope Test_Alava_06_NoDenominator_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_NoDenominator_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $0.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

#[test]
declaration scope Test_Alava_06_Unqualified_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Unqualified_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $1,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $0.00)

# (24250 − 20000) × 3000 / 9000 = 1416.666…
#[test]
declaration scope Test_Alava_06_Proportion_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_Proportion_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $20,000.00
      -- taxpayer_contribution: $3,000.00
      -- total_eligible_third_party_contributions: $9,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $1,416.67)

#[test]
declaration scope Test_Alava_06_TwoBeneficiaries_Oracle:
  result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_Alava_06_TwoBeneficiaries_Oracle:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $0.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals [
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0
      -- mental_percentage: 0.33
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $4,000.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    };
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.65
      -- mental_percentage: 0.0
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $23,250.00
      -- taxpayer_contribution: $4,000.00
      -- total_eligible_third_party_contributions: $8,000.00
    }
  ]
  assertion (result.employment_plan_reduction = $0.00)
  assertion (result.personal_plan_reduction = $0.00)
  assertion (result.spouse_reduction = $0.00)
  assertion (result.social_security_reduction = $0.00)
  assertion (result.disabled_person_reduction = $4,500.00)
```
