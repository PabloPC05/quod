> Using Bizkaia_double_taxation_and_dues_deductions

# Tests (Coder) — W2-BI-27

El ADR 076 fija que 183 días no satisface «más de ciento ochenta y tres» y que los porcentajes del 50 % y 20 % son constantes legales, no entradas umbral. La metadata no contiene la elección exigida por el art. 92.2; por eso estos casos fijan el cálculo disponible del art. 92.1, la elegibilidad registral del art. 93 y las clases `negative_money` y `zero_divisor`.

```catala
#[test]
declaration scope Test_W2BI27_Art92_1_Lower_Of_Foreign_Tax_And_Rate_Limit:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction

scope Test_W2BI27_Art92_1_Lower_Of_Foreign_Tax_And_Rate_Limit:
  definition result.foreign_income equals $1,000.00
  definition result.tax_paid_abroad equals $180.00
  definition result.general_average_tax_rate equals Present content 0.20
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $0.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals false
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $0.00
  assertion result.double_taxation_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2BI27_Art92_1_Rate_Limit_Is_The_Lower_Amount:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction

scope Test_W2BI27_Art92_1_Rate_Limit_Is_The_Lower_Amount:
  definition result.foreign_income equals $1,000.00
  definition result.tax_paid_abroad equals $250.00
  definition result.general_average_tax_rate equals Present content 0.20
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $0.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals false
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $100.00
  assertion result.double_taxation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2BI27_Zero_Total_Gross_Tax_Does_Not_Create_A_Division:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction

scope Test_W2BI27_Zero_Total_Gross_Tax_Does_Not_Create_A_Division:
  definition result.foreign_income equals $100.00
  definition result.tax_paid_abroad equals $5.00
  definition result.general_average_tax_rate equals Absent
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $0.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals false
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $0.00
  assertion result.double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI27_Art93_Twenty_Percent_And_Informative_Returns:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaUnionAndPartyDuesDeduction

scope Test_W2BI27_Art93_Twenty_Percent_And_Informative_Returns:
  definition result.union_dues_paid equals $100.00
  definition result.party_dues_and_contributions_paid equals $50.00
  definition result.included_in_informative_returns equals true
  assertion result.union_and_party_dues_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2BI27_Art93_Without_Informative_Returns_No_Deduction:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaUnionAndPartyDuesDeduction

scope Test_W2BI27_Art93_Without_Informative_Returns_No_Deduction:
  definition result.union_dues_paid equals $100.00
  definition result.party_dues_and_contributions_paid equals $50.00
  definition result.included_in_informative_returns equals false
  assertion result.union_and_party_dues_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI27_Negative_Dues_Are_Not_A_Deduction:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaUnionAndPartyDuesDeduction

scope Test_W2BI27_Negative_Dues_Are_Not_A_Deduction:
  definition result.union_dues_paid equals -$10.00
  definition result.party_dues_and_contributions_paid equals $0.00
  definition result.included_in_informative_returns equals true
  assertion result.union_and_party_dues_deduction = $0.00
```
