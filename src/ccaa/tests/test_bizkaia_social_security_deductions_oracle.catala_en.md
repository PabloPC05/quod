> Using Bizkaia_social_security_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-BI-25 Previsión social preferente y empleo de autónomos

Valores esperados calculados a mano desde `sources/ccaa/2026/bizkaia/NF-13-2013.md`; no se han obtenido ejecutando la implementación. Los límites de importes se prueban en 0, u−$0.01, u y u+$0.01.

```catala
#[test]
declaration scope Test_W2BI25_ThreePercent_Zero:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_ThreePercent_Zero:
  definition result.contributions_and_employer_contributions equals $0.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI25_ThreePercent_Below:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_ThreePercent_Below:
  definition result.contributions_and_employer_contributions equals $2,999.99
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI25_ThreePercent_At:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_ThreePercent_At:
  definition result.contributions_and_employer_contributions equals $3,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2BI25_ThreePercent_Above:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_ThreePercent_Above:
  definition result.contributions_and_employer_contributions equals $3,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2BI25_FivePercent_Zero:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_FivePercent_Zero:
  definition result.contributions_and_employer_contributions equals $0.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI25_FivePercent_Below:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_FivePercent_Below:
  definition result.contributions_and_employer_contributions equals $4,999.99
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2BI25_FivePercent_At:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_FivePercent_At:
  definition result.contributions_and_employer_contributions equals $5,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2BI25_FivePercent_Above:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_FivePercent_Above:
  definition result.contributions_and_employer_contributions equals $5,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2BI25_EightPercent_Zero:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_EightPercent_Zero:
  definition result.contributions_and_employer_contributions equals $0.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI25_EightPercent_Below:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_EightPercent_Below:
  definition result.contributions_and_employer_contributions equals $7,999.99
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2BI25_EightPercent_At:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_EightPercent_At:
  definition result.contributions_and_employer_contributions equals $8,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2BI25_EightPercent_Above:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_EightPercent_Above:
  definition result.contributions_and_employer_contributions equals $8,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $1,000.00
  assertion result.preference_social_plan_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2BI25_Age35:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_Age35:
  definition result.contributions_and_employer_contributions equals $5,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 35
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2BI25_Age36:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_Age36:
  definition result.contributions_and_employer_contributions equals $5,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 36
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2BI25_Age37:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_Age37:
  definition result.contributions_and_employer_contributions equals $5,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 37
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2BI25_General10:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_W2BI25_General10:
  definition result.contributions_reducing_the_tax_base equals $100.00
  definition result.taxpayer_age equals 40
  definition result.contribution_to_preference_social_plan equals false
  assertion result.self_employed_employment_plan_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2BI25_Under36_15:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_W2BI25_Under36_15:
  definition result.contributions_reducing_the_tax_base equals $100.00
  definition result.taxpayer_age equals 35
  definition result.contribution_to_preference_social_plan equals false
  assertion result.self_employed_employment_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2BI25_PreferencePlan15:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_W2BI25_PreferencePlan15:
  definition result.contributions_reducing_the_tax_base equals $100.00
  definition result.taxpayer_age equals 40
  definition result.contribution_to_preference_social_plan equals true
  assertion result.self_employed_employment_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2BI25_Negative_Money:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_W2BI25_Negative_Money:
  definition result.contributions_reducing_the_tax_base equals -$100.00
  definition result.taxpayer_age equals 40
  definition result.contribution_to_preference_social_plan equals false
  assertion result.self_employed_employment_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI25_Negative_Preference_Social_Plan:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_W2BI25_Negative_Preference_Social_Plan:
  definition result.contributions_and_employer_contributions equals $5,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals -$100.00
  assertion result.preference_social_plan_deduction = $0.00
```
