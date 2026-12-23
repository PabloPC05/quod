> Using Andalucia_scale_2023
> Using Fiscal_types
> Using Andalucia_minimum_2023

# IR23-AN — Andalucía 2023


```catala
#[test]
declaration scope Test_AN_Scale_base_01_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_01_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_base_02_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_02_2023:
  definition result.general_taxable_base equals $12,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_AN_Scale_base_03_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_03_2023:
  definition result.general_taxable_base equals $13,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_AN_Scale_base_04_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_04_2023:
  definition result.general_taxable_base equals $13,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $1,235.00

#[test]
declaration scope Test_AN_Scale_base_05_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_05_2023:
  definition result.general_taxable_base equals $21,099.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_AN_Scale_base_06_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_06_2023:
  definition result.general_taxable_base equals $21,100.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_AN_Scale_base_07_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_07_2023:
  definition result.general_taxable_base equals $21,100.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $2,207.00

#[test]
declaration scope Test_AN_Scale_base_08_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_08_2023:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_AN_Scale_base_09_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_09_2023:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_AN_Scale_base_10_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_10_2023:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $4,322.00

#[test]
declaration scope Test_AN_Scale_base_11_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_11_2023:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_AN_Scale_base_12_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_12_2023:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_AN_Scale_base_13_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_base_13_2023:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $8,910.00

#[test]
declaration scope Test_AN_Scale_minimum_14_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_14_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_15_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_15_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $12,999.99
  assertion result.minimum_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_16_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_16_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $13,000.00
  assertion result.minimum_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_17_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_17_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $13,000.01
  assertion result.minimum_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_18_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_18_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $21,099.99
  assertion result.minimum_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_19_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_19_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $21,100.00
  assertion result.minimum_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_20_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_20_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $21,100.01
  assertion result.minimum_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_21_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_21_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $35,199.99
  assertion result.minimum_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_22_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_22_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $35,200.00
  assertion result.minimum_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_23_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_23_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $35,200.01
  assertion result.minimum_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_24_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_24_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $59,999.99
  assertion result.minimum_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_25_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_25_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $60,000.00
  assertion result.minimum_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Scale_minimum_26_2023:
  output result scope Andalucia_scale_2023.AndaluciaGeneralScale2023
scope Test_AN_Scale_minimum_26_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $60,000.01
  assertion result.minimum_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_AN_Taxpayer_Minimum_Age_64_2023:
  output result scope Andalucia_minimum_2023.AndaluciaTaxpayerMinimum2023
scope Test_AN_Taxpayer_Minimum_Age_64_2023:
  definition result.taxpayer_birth_date equals |1959-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $5,790.00

#[test]
declaration scope Test_AN_Taxpayer_Minimum_Age_65_2023:
  output result scope Andalucia_minimum_2023.AndaluciaTaxpayerMinimum2023
scope Test_AN_Taxpayer_Minimum_Age_65_2023:
  definition result.taxpayer_birth_date equals |1958-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,990.00

#[test]
declaration scope Test_AN_Taxpayer_Minimum_Age_74_2023:
  output result scope Andalucia_minimum_2023.AndaluciaTaxpayerMinimum2023
scope Test_AN_Taxpayer_Minimum_Age_74_2023:
  definition result.taxpayer_birth_date equals |1949-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,990.00

#[test]
declaration scope Test_AN_Taxpayer_Minimum_Age_75_2023:
  output result scope Andalucia_minimum_2023.AndaluciaTaxpayerMinimum2023
scope Test_AN_Taxpayer_Minimum_Age_75_2023:
  definition result.taxpayer_birth_date equals |1948-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,450.00
```
