> Using State_gross_tax_2024
> Using Employment_net_2024

# Oracle ciego 2024: arts. 20 y 66 LIRPF

Casos calculados directamente desde `sources/lirpf_35_2006/2024/BOE-A-2006-20764.md`. Se fija en cero
el mínimo personal y familiar para observar la escala estatal del ahorro completa.

```catala
#[test]
declaration scope Art20Zero1485200_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Zero1485200_Oracle_2024:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $7,302.00

#[test]
declaration scope Art20Below1485200_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Below1485200_Oracle_2024:
  definition result.gross_employment_income equals $14,851.99
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $7,302.00

#[test]
declaration scope Art20At1485200_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20At1485200_Oracle_2024:
  definition result.gross_employment_income equals $14,852.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $7,302.00

#[test]
declaration scope Art20Above1485200_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Above1485200_Oracle_2024:
  definition result.gross_employment_income equals $14,852.01
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $7,301.98

#[test]
declaration scope Art20Zero1767352_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Zero1767352_Oracle_2024:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $7,302.00

#[test]
declaration scope Art20Below1767352_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Below1767352_Oracle_2024:
  definition result.gross_employment_income equals $17,673.51
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $2,364.36

#[test]
declaration scope Art20At1767352_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20At1767352_Oracle_2024:
  definition result.gross_employment_income equals $17,673.52
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $2,364.34

#[test]
declaration scope Art20Above1767352_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Above1767352_Oracle_2024:
  definition result.gross_employment_income equals $17,673.53
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $2,364.33

#[test]
declaration scope Art20Zero1974750_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Zero1974750_Oracle_2024:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $7,302.00

#[test]
declaration scope Art20Below1974750_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Below1974750_Oracle_2024:
  definition result.gross_employment_income equals $19,747.49
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.01

#[test]
declaration scope Art20At1974750_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20At1974750_Oracle_2024:
  definition result.gross_employment_income equals $19,747.50
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.00

#[test]
declaration scope Art20Above1974750_Oracle_2024:
  output result scope Employment_net_2024.EmploymentIncomeReduction2024

scope Art20Above1974750_Oracle_2024:
  definition result.gross_employment_income equals $19,747.51
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.00


#[test]
declaration scope Art20NetZero_Oracle_2024:
  output result scope Employment_net_2024.NetEmploymentIncome2024

scope Art20NetZero_Oracle_2024:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals $0.00
  definition result.employment_income_reduction equals $7,302.00
  assertion result.net_employment_income = $0.00

#[test]
declaration scope Art66SavingsBelow6000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsBelow6000_Oracle_2024:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsAt6000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAt6000_Oracle_2024:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsAbove6000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAbove6000_Oracle_2024:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsBelow50000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsBelow50000_Oracle_2024:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsAt50000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAt50000_Oracle_2024:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsAbove50000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAbove50000_Oracle_2024:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsBelow200000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsBelow200000_Oracle_2024:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsAt200000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAt200000_Oracle_2024:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsAbove200000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAbove200000_Oracle_2024:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsBelow300000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsBelow300000_Oracle_2024:
  definition result.savings_taxable_base equals $299,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $35,940.00

#[test]
declaration scope Art66SavingsAt300000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAt300000_Oracle_2024:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $35,940.00

#[test]
declaration scope Art66SavingsAbove300000_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsAbove300000_Oracle_2024:
  definition result.savings_taxable_base equals $300,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $35,940.00

#[test]
declaration scope Art66SavingsZero_Oracle_2024:
  output result scope State_gross_tax_2024.StateSavingsScale2024

scope Art66SavingsZero_Oracle_2024:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $0.00
```
