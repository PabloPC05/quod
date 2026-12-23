> Using State_gross_tax_2023
> Using Employment_net_2023

# Oracle ciego 2023: arts. 20 y 66 LIRPF

Casos calculados directamente desde `sources/lirpf_35_2006/2023/BOE-A-2006-20764.md`. Se fija en cero
el mínimo personal y familiar para observar la escala estatal del ahorro completa.

```catala
#[test]
declaration scope Art20Zero1404750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20Zero1404750_Oracle_2023:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $6,498.00

#[test]
declaration scope Art20Below1404750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20Below1404750_Oracle_2023:
  definition result.gross_employment_income equals $14,047.49
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $6,498.00

#[test]
declaration scope Art20At1404750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20At1404750_Oracle_2023:
  definition result.gross_employment_income equals $14,047.50
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $6,498.00

#[test]
declaration scope Art20Above1404750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20Above1404750_Oracle_2023:
  definition result.gross_employment_income equals $14,047.51
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $6,497.99

#[test]
declaration scope Art20Zero1974750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20Zero1974750_Oracle_2023:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $6,498.00

#[test]
declaration scope Art20Below1974750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20Below1974750_Oracle_2023:
  definition result.gross_employment_income equals $19,747.49
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.01

#[test]
declaration scope Art20At1974750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20At1974750_Oracle_2023:
  definition result.gross_employment_income equals $19,747.50
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.00

#[test]
declaration scope Art20Above1974750_Oracle_2023:
  output result scope Employment_net_2023.EmploymentIncomeReduction2023

scope Art20Above1974750_Oracle_2023:
  definition result.gross_employment_income equals $19,747.51
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.00


#[test]
declaration scope Art20NetZero_Oracle_2023:
  output result scope Employment_net_2023.NetEmploymentIncome2023

scope Art20NetZero_Oracle_2023:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals $0.00
  definition result.employment_income_reduction equals $6,498.00
  assertion result.net_employment_income = $0.00

#[test]
declaration scope Art66SavingsBelow6000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsBelow6000_Oracle_2023:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsAt6000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAt6000_Oracle_2023:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsAbove6000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAbove6000_Oracle_2023:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsBelow50000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsBelow50000_Oracle_2023:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsAt50000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAt50000_Oracle_2023:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsAbove50000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAbove50000_Oracle_2023:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsBelow200000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsBelow200000_Oracle_2023:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsAt200000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAt200000_Oracle_2023:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsAbove200000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAbove200000_Oracle_2023:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsBelow300000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsBelow300000_Oracle_2023:
  definition result.savings_taxable_base equals $299,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $35,940.00

#[test]
declaration scope Art66SavingsAt300000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAt300000_Oracle_2023:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $35,940.00

#[test]
declaration scope Art66SavingsAbove300000_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsAbove300000_Oracle_2023:
  definition result.savings_taxable_base equals $300,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $35,940.00

#[test]
declaration scope Art66SavingsZero_Oracle_2023:
  output result scope State_gross_tax_2023.StateSavingsScale2023

scope Art66SavingsZero_Oracle_2023:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $0.00
```
