> Using Employment_net_2025
> Using Fiscal_types

```catala
#[test]
declaration scope Test_EmploymentNet_14852MinusCent_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_14852MinusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $14,851.99
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $7,302.00)

#[test]
declaration scope Test_EmploymentNet_ZeroIncome_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_ZeroIncome_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $0.00
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $7,302.00)

#[test]
declaration scope Test_EmploymentNet_14852_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_14852_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $14,852.00
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $7,302.00)

#[test]
declaration scope Test_EmploymentNet_14852PlusCent_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_14852PlusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $14,852.01
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $7,301.98)

#[test]
declaration scope Test_EmploymentNet_17673_51_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_17673_51_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $17,673.51
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $2,364.36)

#[test]
declaration scope Test_EmploymentNet_17673_52_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_17673_52_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $17,673.52
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $2,364.34)

#[test]
declaration scope Test_EmploymentNet_17673_53_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_17673_53_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $17,673.53
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $2,364.33)

#[test]
declaration scope Test_EmploymentNet_19747_49_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_19747_49_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $19,747.49
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $0.01)

#[test]
declaration scope Test_EmploymentNet_19747_50_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_19747_50_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $19,747.50
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $0.00)

#[test]
declaration scope Test_EmploymentNet_19747_51_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_19747_51_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $19,747.51
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $0.00
    }
  assertion (res.employment_income_reduction = $0.00)

#[test]
declaration scope Test_EmploymentNet_Art19ZeroIncome_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19ZeroIncome_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $0.00
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $0.00)

#[test]
declaration scope Test_EmploymentNet_6500OtherIncome_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_6500OtherIncome_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $10,000.00
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $6,500.00
    }
  assertion (res.employment_income_reduction = $7,302.00)

#[test]
declaration scope Test_EmploymentNet_6500PlusCentOtherIncome_Oracle_2025:
  output res content Employment_net_2025.EmploymentIncomeReduction2025

scope Test_EmploymentNet_6500PlusCentOtherIncome_Oracle_2025:
  definition res equals
    output of Employment_net_2025.EmploymentIncomeReduction2025 with {
      -- gross_employment_income: $10,000.00
      -- irregular_work_reduction: $0.00
      -- expenses_excluding_other_expenses: $0.00
      -- non_employment_income_excluding_exempt: $6,500.01
    }
  assertion (res.employment_income_reduction = $0.00)
```

```catala
#[test]
declaration scope Test_EmploymentNet_Art19BaseZero_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19BaseZero_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $0.00
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $0.00)

#[test]
declaration scope Test_EmploymentNet_Art19Base14852MinusCent_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base14852MinusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $14,851.99
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $14,851.99)

#[test]
declaration scope Test_EmploymentNet_Art19Base14852_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base14852_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $14,852.00
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $14,852.00)

#[test]
declaration scope Test_EmploymentNet_Art19Base14852PlusCent_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base14852PlusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $14,852.01
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $14,852.01)

#[test]
declaration scope Test_EmploymentNet_Art19Base17673_52MinusCent_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base17673_52MinusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $17,673.51
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $17,673.51)

#[test]
declaration scope Test_EmploymentNet_Art19Base17673_52_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base17673_52_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $17,673.52
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $17,673.52)

#[test]
declaration scope Test_EmploymentNet_Art19Base17673_52PlusCent_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base17673_52PlusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $17,673.53
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $17,673.53)

#[test]
declaration scope Test_EmploymentNet_Art19Base19747_50MinusCent_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base19747_50MinusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $19,747.49
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $19,747.49)

#[test]
declaration scope Test_EmploymentNet_Art19Base19747_50_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base19747_50_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $19,747.50
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $19,747.50)

#[test]
declaration scope Test_EmploymentNet_Art19Base19747_50PlusCent_Oracle_2025:
  output res content Employment_net_2025.NetEmploymentIncome2025

scope Test_EmploymentNet_Art19Base19747_50PlusCent_Oracle_2025:
  definition res equals
    output of Employment_net_2025.NetEmploymentIncome2025 with {
      -- gross_employment_income: $19,747.51
      -- irregular_work_reduction: $0.00
      -- deductible_employment_expenses: $0.00
      -- employment_income_reduction: $0.00
    }
  assertion (res.net_employment_income = $19,747.51)
```
