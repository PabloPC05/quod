> Using Bizkaia_double_taxation_and_dues_deductions

# Oracle — W2-BI-27 (arts. 92 y 93)

Los valores se calculan desde el texto fijado de la Norma Foral 13/2013, arts. 92 y 93, líneas 2822–2846 de `sources/ccaa/2026/bizkaia/NF-13-2013.md`.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_International_General:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_International_General:
  # Mínimo entre 300 satisfechos y 1.000 x 20 % = 200.
  definition result.foreign_income equals $1,000.00
  definition result.tax_paid_abroad equals $300.00
  definition result.general_average_tax_rate equals Present content 0.20
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $0.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals false
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $1,000.00
  assertion result.double_taxation_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_International_Savings:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_International_Savings:
  # Mínimo entre 600 satisfechos y 1.000 x 50 % = 500.
  definition result.foreign_income equals $1,000.00
  definition result.tax_paid_abroad equals $600.00
  definition result.general_average_tax_rate equals Absent
  definition result.savings_average_tax_rate equals Present content 0.50
  definition result.income_taxed_in_the_savings_base equals true
  definition result.employment_income_gross_tax equals $0.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals false
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $1,000.00
  assertion result.double_taxation_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_International_Zero:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_International_Zero:
  definition result.foreign_income equals $0.00
  definition result.tax_paid_abroad equals $0.00
  definition result.general_average_tax_rate equals Present content 0.50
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
declaration scope Test_Oracle_Bizkaia_W2BI27_International_Negative:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_International_Negative:
  # Un importe negativo no representa impuesto efectivamente satisfecho.
  definition result.foreign_income equals $100.00
  definition result.tax_paid_abroad equals -$20.00
  definition result.general_average_tax_rate equals Present content 0.50
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $0.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals false
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $100.00
  assertion result.double_taxation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_Employment_Eligible:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_Employment_Eligible:
  # Sin una entrada de opción, el scope no elige la modalidad alternativa del art. 92.2.
  definition result.foreign_income equals $0.00
  definition result.tax_paid_abroad equals $0.00
  definition result.general_average_tax_rate equals Absent
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $100.00
  definition result.more_than_183_days_abroad equals true
  definition result.exclusive_functions_abroad equals true
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $0.00
  assertion result.double_taxation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_Employment_At_183:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_Employment_At_183:
  # El input booleano false representa que no se supera 183 días; no habilita el apartado 2.
  definition result.foreign_income equals $0.00
  definition result.tax_paid_abroad equals $0.00
  definition result.general_average_tax_rate equals Absent
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $100.00
  definition result.more_than_183_days_abroad equals false
  definition result.exclusive_functions_abroad equals true
  definition result.work_abroad_exemption_applied equals false
  definition result.total_gross_tax equals $100.00
  assertion result.double_taxation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_Employment_Exemption_Bar:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaDoubleTaxationDeduction
scope Test_Oracle_Bizkaia_W2BI27_Employment_Exemption_Bar:
  definition result.foreign_income equals $0.00
  definition result.tax_paid_abroad equals $0.00
  definition result.general_average_tax_rate equals Absent
  definition result.savings_average_tax_rate equals Absent
  definition result.income_taxed_in_the_savings_base equals false
  definition result.employment_income_gross_tax equals $100.00
  definition result.more_than_183_days_abroad equals true
  definition result.exclusive_functions_abroad equals true
  definition result.work_abroad_exemption_applied equals true
  definition result.total_gross_tax equals $100.00
  assertion result.double_taxation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_Dues_Eligible:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaUnionAndPartyDuesDeduction
scope Test_Oracle_Bizkaia_W2BI27_Dues_Eligible:
  # 20 % x (100 + 50) = 30; el artículo no fija tope.
  definition result.union_dues_paid equals $100.00
  definition result.party_dues_and_contributions_paid equals $50.00
  definition result.included_in_informative_returns equals true
  assertion result.union_and_party_dues_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI27_Dues_Not_Reported:
  output result scope Bizkaia_double_taxation_and_dues_deductions.BizkaiaUnionAndPartyDuesDeduction
scope Test_Oracle_Bizkaia_W2BI27_Dues_Not_Reported:
  definition result.union_dues_paid equals $100.00
  definition result.party_dues_and_contributions_paid equals $50.00
  definition result.included_in_informative_returns equals false
  assertion result.union_and_party_dues_deduction = $0.00
```
