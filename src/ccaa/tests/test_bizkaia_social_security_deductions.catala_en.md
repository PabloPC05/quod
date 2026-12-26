> Using Bizkaia_social_security_deductions
> Using Fiscal_types

# Tests de frontera — W2-BI-25

- 3 %
- 5 %
- 8 %
- 15 %
- 20 %
- 25 %
- 10 %
- 36 años

```catala
#[test]
declaration scope Test_BI25_tier3_0:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier3_0:
  # Art. 91 bis.1: frontera del 3 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $2,999.99
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI25_tier3_1:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier3_1:
  # Art. 91 bis.1: frontera del 3 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $3,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_BI25_tier3_2:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier3_2:
  # Art. 91 bis.1: frontera del 3 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $3,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_BI25_tier5_0:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier5_0:
  # Art. 91 bis.1: frontera del 5 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $4,999.99
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_BI25_tier5_1:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier5_1:
  # Art. 91 bis.1: frontera del 5 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $5,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $20.00
```

```catala
#[test]
declaration scope Test_BI25_tier5_2:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier5_2:
  # Art. 91 bis.1: frontera del 5 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $5,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $20.00
```

```catala
#[test]
declaration scope Test_BI25_tier8_0:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier8_0:
  # Art. 91 bis.1: frontera del 8 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $7,999.99
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $20.00
```

```catala
#[test]
declaration scope Test_BI25_tier8_1:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier8_1:
  # Art. 91 bis.1: frontera del 8 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $8,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $25.00
```

```catala
#[test]
declaration scope Test_BI25_tier8_2:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_tier8_2:
  # Art. 91 bis.1: frontera del 8 %; base de la deducción del apartado 2 = 100 euros.
  definition result.contributions_and_employer_contributions equals $8,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $25.00
```

```catala
#[test]
declaration scope Test_BI25_under36:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_under36:
  # Art. 91 bis.1.c): con edad inferior a 36 se aplica el 25 % incluso si el conjunto es menor del 3 %.
  definition result.contributions_and_employer_contributions equals -$1.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 35
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $25.00
```

```catala
#[test]
declaration scope Test_BI25_age36:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_age36:
  # Art. 91 bis: 36 años exactos no activan la regla de menor de 36; el 8 % sí da 25 %.
  definition result.contributions_and_employer_contributions equals $8,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 36
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $25.00
```

```catala
#[test]
declaration scope Test_BI25_zero_salary:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_zero_salary:
  # Salario cero no permite calcular una proporción; sin una condición de porcentaje aplicable el resultado es cero.
  definition result.contributions_and_employer_contributions equals $0.00
  definition result.annual_gross_salary equals $0.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI25_negative_base:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_negative_base:
  # Clase negative_money: aportación negativa fuera de dominio queda en cero (ADR 003 §4.1).
  definition result.contributions_and_employer_contributions equals $8,000.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals -$1.00
  assertion result.preference_social_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI25_self_35false:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_BI25_self_35false:
  # Art. 91 ter: 15 % si es menor de 36 o contribuye a plan preferente; en otro caso 10 %.
  definition result.contributions_reducing_the_tax_base equals $100.00
  definition result.taxpayer_age equals 35
  definition result.contribution_to_preference_social_plan equals false
  assertion result.self_employed_employment_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_BI25_self_36false:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_BI25_self_36false:
  # Art. 91 ter: 15 % si es menor de 36 o contribuye a plan preferente; en otro caso 10 %.
  definition result.contributions_reducing_the_tax_base equals $100.00
  definition result.taxpayer_age equals 36
  definition result.contribution_to_preference_social_plan equals false
  assertion result.self_employed_employment_plan_deduction = $10.00
```

```catala
#[test]
declaration scope Test_BI25_self_60true:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_BI25_self_60true:
  # Art. 91 ter: 15 % si es menor de 36 o contribuye a plan preferente; en otro caso 10 %.
  definition result.contributions_reducing_the_tax_base equals $100.00
  definition result.taxpayer_age equals 60
  definition result.contribution_to_preference_social_plan equals true
  assertion result.self_employed_employment_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_BI25_self_negative:
  output result scope Bizkaia_social_security_deductions.BizkaiaSelfEmployedEmploymentPlanDeduction

scope Test_BI25_self_negative:
  # Clase negative_money: no se genera una deducción negativa.
  definition result.contributions_reducing_the_tax_base equals -$1.00
  definition result.taxpayer_age equals 40
  definition result.contribution_to_preference_social_plan equals false
  assertion result.self_employed_employment_plan_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI25_above_3:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_above_3:
  # Art. 91 bis: u + 0,01 euros sobre el 3 % del salario anual; la tasa aplicable es 15 %.
  definition result.contributions_and_employer_contributions equals $3,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $15.00
```

```catala
#[test]
declaration scope Test_BI25_above_5:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_above_5:
  # Art. 91 bis: u + 0,01 euros sobre el 5 % del salario anual; la tasa aplicable es 20 %.
  definition result.contributions_and_employer_contributions equals $5,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $20.00
```

```catala
#[test]
declaration scope Test_BI25_above_8:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_above_8:
  # Art. 91 bis: u + 0,01 euros sobre el 8 % del salario anual; la tasa aplicable es 25 %.
  definition result.contributions_and_employer_contributions equals $8,000.01
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 40
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $25.00
```

```catala
#[test]
declaration scope Test_BI25_age37:
  output result scope Bizkaia_social_security_deductions.BizkaiaPreferenceSocialPlanDeduction

scope Test_BI25_age37:
  # Art. 91 bis: a los 37 años y sin alcanzar el 3 %, no se aplica el porcentaje preferente.
  definition result.contributions_and_employer_contributions equals $0.00
  definition result.annual_gross_salary equals $100,000.00
  definition result.taxpayer_age equals 37
  definition result.contributions_from_collective_bargaining_reducing_the_tax_base equals $100.00
  assertion result.preference_social_plan_deduction = $0.00
```
