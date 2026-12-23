> Using State_gross_tax_2022
> Using Employment_net_2022

# Oracle ciego 2022: arts. 20 y 66 LIRPF

Casos calculados directamente desde `sources/lirpf_35_2006/2022/BOE-A-2006-20764.md`. Se fija en cero
el mínimo personal y familiar para observar la escala estatal del ahorro completa.

```catala
#[test]
declaration scope Art20Zero1311500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20Zero1311500_Oracle_2022:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $5,565.00

#[test]
declaration scope Art20Below1311500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20Below1311500_Oracle_2022:
  definition result.gross_employment_income equals $13,114.99
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $5,565.00

#[test]
declaration scope Art20At1311500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20At1311500_Oracle_2022:
  definition result.gross_employment_income equals $13,115.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $5,565.00

#[test]
declaration scope Art20Above1311500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20Above1311500_Oracle_2022:
  definition result.gross_employment_income equals $13,115.01
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $5,564.99

#[test]
declaration scope Art20Zero1682500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20Zero1682500_Oracle_2022:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $5,565.00

#[test]
declaration scope Art20Below1682500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20Below1682500_Oracle_2022:
  definition result.gross_employment_income equals $16,824.99
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.02

#[test]
declaration scope Art20At1682500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20At1682500_Oracle_2022:
  definition result.gross_employment_income equals $16,825.00
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.00

#[test]
declaration scope Art20Above1682500_Oracle_2022:
  output result scope Employment_net_2022.EmploymentIncomeReduction2022

scope Art20Above1682500_Oracle_2022:
  definition result.gross_employment_income equals $16,825.01
  definition result.irregular_work_reduction equals $0.00
  definition result.expenses_excluding_other_expenses equals $0.00
  definition result.non_employment_income_excluding_exempt equals $0.00
  assertion result.employment_income_reduction = $0.00


#[test]
declaration scope Art20NetZero_Oracle_2022:
  output result scope Employment_net_2022.NetEmploymentIncome2022

scope Art20NetZero_Oracle_2022:
  definition result.gross_employment_income equals $0.00
  definition result.irregular_work_reduction equals $0.00
  definition result.deductible_employment_expenses equals $0.00
  definition result.employment_income_reduction equals $5,565.00
  assertion result.net_employment_income = $0.00

#[test]
declaration scope Art66SavingsBelow6000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsBelow6000_Oracle_2022:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsAt6000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsAt6000_Oracle_2022:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsAbove6000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsAbove6000_Oracle_2022:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $570.00

#[test]
declaration scope Art66SavingsBelow50000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsBelow50000_Oracle_2022:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsAt50000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsAt50000_Oracle_2022:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsAbove50000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsAbove50000_Oracle_2022:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $5,190.00

#[test]
declaration scope Art66SavingsBelow200000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsBelow200000_Oracle_2022:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsAt200000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsAt200000_Oracle_2022:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsAbove200000_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsAbove200000_Oracle_2022:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $22,440.00

#[test]
declaration scope Art66SavingsZero_Oracle_2022:
  output result scope State_gross_tax_2022.StateSavingsScale2022

scope Art66SavingsZero_Oracle_2022:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_gross_tax = $0.00
```
