> Using Alava_social_security_reductions

# W2-VI-06 · Previsión social y aportaciones a favor de personas con discapacidad · Coder

```catala
#[test]
declaration scope Test_VI06_personal_contributions_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_personal_contributions_0:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_personal_contributions_4999_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_personal_contributions_4999_99:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $4,999.99
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $4,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_personal_contributions_5000:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_personal_contributions_5000:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $5,000.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_personal_contributions_5000_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_personal_contributions_5000_01:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $5,000.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $5,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_employment_contributions_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_employment_contributions_0:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_employment_contributions_9999_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_employment_contributions_9999_99:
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
  assertion result.employment_plan_reduction = $9,999.99
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $9,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_employment_contributions_10000:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_employment_contributions_10000:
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
  assertion result.employment_plan_reduction = $10,000.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_employment_contributions_10000_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_employment_contributions_10000_01:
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
  assertion result.employment_plan_reduction = $10,000.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $10,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_self_employed_contributions_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_self_employed_contributions_0:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_self_employed_contributions_3999_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_self_employed_contributions_3999_99:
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
  assertion result.employment_plan_reduction = $3,999.99
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $3,999.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_self_employed_contributions_4000:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_self_employed_contributions_4000:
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
  assertion result.employment_plan_reduction = $4,000.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_self_employed_contributions_4000_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_self_employed_contributions_4000_01:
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
  assertion result.employment_plan_reduction = $4,000.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_contributions_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_contributions_0:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_contributions_2399_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_contributions_2399_99:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $2,399.99
  assertion result.social_security_reduction = $2,399.99
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_contributions_2400:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_contributions_2400:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $2,400.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_contributions_2400_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_contributions_2400_01:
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $2,400.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_income_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_income_0:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $3,000.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $2,400.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_income_7999_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_income_7999_99:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $7,999.99
  definition result.spouse_contributions equals $3,000.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $2,400.00
  assertion result.social_security_reduction = $2,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_income_8000:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_income_8000:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $8,000.00
  definition result.spouse_contributions equals $3,000.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_spouse_income_8000_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_spouse_income_8000_01:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $0.00
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $8,000.01
  definition result.spouse_contributions equals $3,000.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $0.00
  definition result.prior_employment_excess equals $0.00
  definition result.prior_self_employed_excess equals $0.00
  definition result.prior_spouse_excess equals $0.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_own_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_own_0:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $500.00
      -- total_eligible_third_party_contributions: $500.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_own_24249_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_own_24249_99:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,249.99
      -- taxpayer_contribution: $500.00
      -- total_eligible_third_party_contributions: $500.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,249.99
```

```catala
#[test]
declaration scope Test_VI06_own_24250:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_own_24250:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,250.00
      -- taxpayer_contribution: $500.00
      -- total_eligible_third_party_contributions: $500.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_VI06_own_24250_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_own_24250_01:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,250.01
      -- taxpayer_contribution: $500.00
      -- total_eligible_third_party_contributions: $500.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $24,250.00
```

```catala
#[test]
declaration scope Test_VI06_third_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_third_0:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_third_7999_99:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_third_7999_99:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $7,999.99
      -- total_eligible_third_party_contributions: $7,999.99
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $7,999.99
```

```catala
#[test]
declaration scope Test_VI06_third_8000:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_third_8000:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $8,000.00
      -- total_eligible_third_party_contributions: $8,000.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $8,000.00
```

```catala
#[test]
declaration scope Test_VI06_third_8000_01:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_third_8000_01:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $8,000.01
      -- total_eligible_third_party_contributions: $8,000.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $8,000.00
```

```catala
#[test]
declaration scope Test_VI06_physical_or_sensory_percentage_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_physical_or_sensory_percentage_0:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.0000
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_physical_or_sensory_percentage_0_6499:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_physical_or_sensory_percentage_0_6499:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.6499
      -- mental_percentage: 0.0000
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_physical_or_sensory_percentage_0_65:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_physical_or_sensory_percentage_0_65:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.6500
      -- mental_percentage: 0.0000
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $500.00
```

```catala
#[test]
declaration scope Test_VI06_physical_or_sensory_percentage_0_6501:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_physical_or_sensory_percentage_0_6501:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.6501
      -- mental_percentage: 0.0000
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $500.00
```

```catala
#[test]
declaration scope Test_VI06_mental_percentage_0:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_mental_percentage_0:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.0000
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_mental_percentage_0_3299:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_mental_percentage_0_3299:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3299
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_mental_percentage_0_33:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_mental_percentage_0_33:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $500.00
```

```catala
#[test]
declaration scope Test_VI06_mental_percentage_0_3301:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_mental_percentage_0_3301:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: true
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3301
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $500.00
      -- taxpayer_contribution: $0.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $500.00
```

```catala
#[test]
declaration scope Test_VI06_no_denominator:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_no_denominator:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $0.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_guardianship:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_guardianship:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.0000
      -- representative_guardianship: true
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $22,750.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $3,000.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $500.00
```

```catala
#[test]
declaration scope Test_VI06_relationship:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_relationship:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: false
      -- beneficiary_contributions: $0.00
      -- taxpayer_contribution: $1,000.00
      -- total_eligible_third_party_contributions: $3,000.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_round_after_sum:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_round_after_sum:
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
  definition result.disability_plans equals
    [Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,249.99
      -- taxpayer_contribution: $1.00
      -- total_eligible_third_party_contributions: $3.00
    };
    Alava_social_security_reductions.AlavaDisabilityPlan {
      -- beneficiary_is_taxpayer: false
      -- physical_or_sensory_percentage: 0.0000
      -- mental_percentage: 0.3300
      -- representative_guardianship: false
      -- qualified_contributor_and_beneficiary: true
      -- beneficiary_contributions: $24,249.99
      -- taxpayer_contribution: $1.00
      -- total_eligible_third_party_contributions: $3.00
    }]
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.01
```

```catala
#[test]
declaration scope Test_VI06_proportional_True:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_proportional_True:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $5,500.00
  definition result.proportional_contributions equals true
  definition result.self_employed_contributions equals $1,000.00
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
  assertion result.employment_plan_reduction = $6,500.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $6,500.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_proportional_False:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_proportional_False:
  definition result.personal_contributions equals $0.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $0.00
  definition result.entrepreneur_contributions equals $5,500.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $1,000.00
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
  assertion result.employment_plan_reduction = $4,000.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $4,000.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_priority:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_priority:
  definition result.personal_contributions equals $4,000.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $5,000.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals $7,000.00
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
  assertion result.employment_plan_reduction = $9,000.00
  assertion result.personal_plan_reduction = $1,000.00
  assertion result.spouse_reduction = $2,400.00
  assertion result.social_security_reduction = $12,400.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_capital_limit:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_capital_limit:
  definition result.personal_contributions equals $400.00
  definition result.capital_benefit_limited_contributions equals $900.00
  definition result.integrated_capital_benefit_limit equals $500.00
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
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $900.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $900.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_before:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_before:
  definition result.personal_contributions equals $500.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $1,000.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals (-$200.00)
  definition result.retired_before_period equals true
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $100.00
  definition result.spouse_retired_before_period equals true
  definition result.prior_personal_excess equals $250.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $100.00
  definition result.prior_spouse_excess equals $50.00
  definition result.retired_at_accrual equals true
  definition result.spouse_retired_at_accrual equals true
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $0.00
  assertion result.personal_plan_reduction = $0.00
  assertion result.spouse_reduction = $0.00
  assertion result.social_security_reduction = $0.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_during:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_during:
  definition result.personal_contributions equals $500.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $1,000.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals (-$200.00)
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $100.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $250.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $100.00
  definition result.prior_spouse_excess equals $50.00
  definition result.retired_at_accrual equals true
  definition result.spouse_retired_at_accrual equals true
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $1,000.00
  assertion result.personal_plan_reduction = $500.00
  assertion result.spouse_reduction = $100.00
  assertion result.social_security_reduction = $1,600.00
  assertion result.disabled_person_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI06_pending:
  output result scope Alava_social_security_reductions.AlavaSocialSecurityReductions

scope Test_VI06_pending:
  definition result.personal_contributions equals $500.00
  definition result.capital_benefit_limited_contributions equals $0.00
  definition result.integrated_capital_benefit_limit equals $0.00
  definition result.employment_contributions equals $1,000.00
  definition result.entrepreneur_contributions equals $0.00
  definition result.proportional_contributions equals false
  definition result.self_employed_contributions equals (-$200.00)
  definition result.retired_before_period equals false
  definition result.spouse_general_income equals $0.00
  definition result.spouse_contributions equals $100.00
  definition result.spouse_retired_before_period equals false
  definition result.prior_personal_excess equals $250.00
  definition result.prior_employment_excess equals $500.00
  definition result.prior_self_employed_excess equals $100.00
  definition result.prior_spouse_excess equals $50.00
  definition result.retired_at_accrual equals false
  definition result.spouse_retired_at_accrual equals false
  definition result.disability_plans equals []
  assertion result.employment_plan_reduction = $1,600.00
  assertion result.personal_plan_reduction = $750.00
  assertion result.spouse_reduction = $150.00
  assertion result.social_security_reduction = $2,500.00
  assertion result.disabled_person_reduction = $0.00
```
