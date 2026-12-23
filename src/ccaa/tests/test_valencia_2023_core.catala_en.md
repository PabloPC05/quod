> Using Valencia_scale_2023
> Using Fiscal_types
> Using Valencia_minimum_2023

# IR23-CV — Comunitat Valenciana 2023


```catala
#[test]
declaration scope Test_CV_Scale_base_01_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_01_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_base_02_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_02_2023:
  definition result.general_taxable_base equals $11,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $1,080.00

#[test]
declaration scope Test_CV_Scale_base_03_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_03_2023:
  definition result.general_taxable_base equals $12,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $1,080.00

#[test]
declaration scope Test_CV_Scale_base_04_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_04_2023:
  definition result.general_taxable_base equals $12,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $1,080.00

#[test]
declaration scope Test_CV_Scale_base_05_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_05_2023:
  definition result.general_taxable_base equals $21,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $2,280.00

#[test]
declaration scope Test_CV_Scale_base_06_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_06_2023:
  definition result.general_taxable_base equals $22,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $2,280.00

#[test]
declaration scope Test_CV_Scale_base_07_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_07_2023:
  definition result.general_taxable_base equals $22,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $2,280.00

#[test]
declaration scope Test_CV_Scale_base_08_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_08_2023:
  definition result.general_taxable_base equals $31,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $3,780.00

#[test]
declaration scope Test_CV_Scale_base_09_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_09_2023:
  definition result.general_taxable_base equals $32,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $3,780.00

#[test]
declaration scope Test_CV_Scale_base_10_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_10_2023:
  definition result.general_taxable_base equals $32,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $3,780.00

#[test]
declaration scope Test_CV_Scale_base_11_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_11_2023:
  definition result.general_taxable_base equals $41,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $5,530.00

#[test]
declaration scope Test_CV_Scale_base_12_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_12_2023:
  definition result.general_taxable_base equals $42,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $5,530.00

#[test]
declaration scope Test_CV_Scale_base_13_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_13_2023:
  definition result.general_taxable_base equals $42,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $5,530.00

#[test]
declaration scope Test_CV_Scale_base_14_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_14_2023:
  definition result.general_taxable_base equals $51,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $7,530.00

#[test]
declaration scope Test_CV_Scale_base_15_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_15_2023:
  definition result.general_taxable_base equals $52,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $7,530.00

#[test]
declaration scope Test_CV_Scale_base_16_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_16_2023:
  definition result.general_taxable_base equals $52,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $7,530.00

#[test]
declaration scope Test_CV_Scale_base_17_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_17_2023:
  definition result.general_taxable_base equals $61,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $9,780.00

#[test]
declaration scope Test_CV_Scale_base_18_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_18_2023:
  definition result.general_taxable_base equals $62,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $9,780.00

#[test]
declaration scope Test_CV_Scale_base_19_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_19_2023:
  definition result.general_taxable_base equals $62,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $9,780.00

#[test]
declaration scope Test_CV_Scale_base_20_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_20_2023:
  definition result.general_taxable_base equals $71,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $12,280.00

#[test]
declaration scope Test_CV_Scale_base_21_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_21_2023:
  definition result.general_taxable_base equals $72,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $12,280.00

#[test]
declaration scope Test_CV_Scale_base_22_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_22_2023:
  definition result.general_taxable_base equals $72,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $12,280.00

#[test]
declaration scope Test_CV_Scale_base_23_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_23_2023:
  definition result.general_taxable_base equals $99,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $19,700.00

#[test]
declaration scope Test_CV_Scale_base_24_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_24_2023:
  definition result.general_taxable_base equals $100,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $19,700.00

#[test]
declaration scope Test_CV_Scale_base_25_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_25_2023:
  definition result.general_taxable_base equals $100,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $19,700.00

#[test]
declaration scope Test_CV_Scale_base_26_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_26_2023:
  definition result.general_taxable_base equals $149,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $33,450.00

#[test]
declaration scope Test_CV_Scale_base_27_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_27_2023:
  definition result.general_taxable_base equals $150,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $33,450.00

#[test]
declaration scope Test_CV_Scale_base_28_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_28_2023:
  definition result.general_taxable_base equals $150,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $33,450.00

#[test]
declaration scope Test_CV_Scale_base_29_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_29_2023:
  definition result.general_taxable_base equals $199,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $47,700.00

#[test]
declaration scope Test_CV_Scale_base_30_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_30_2023:
  definition result.general_taxable_base equals $200,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $47,700.00

#[test]
declaration scope Test_CV_Scale_base_31_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_base_31_2023:
  definition result.general_taxable_base equals $200,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $47,700.00

#[test]
declaration scope Test_CV_Scale_minimum_32_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_32_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_33_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_33_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $11,999.99
  assertion result.minimum_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_34_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_34_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $12,000.00
  assertion result.minimum_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_35_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_35_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $12,000.01
  assertion result.minimum_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_36_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_36_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $21,999.99
  assertion result.minimum_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_37_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_37_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $22,000.00
  assertion result.minimum_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_38_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_38_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $22,000.01
  assertion result.minimum_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_39_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_39_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $31,999.99
  assertion result.minimum_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_40_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_40_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $32,000.00
  assertion result.minimum_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_41_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_41_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $32,000.01
  assertion result.minimum_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_42_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_42_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $41,999.99
  assertion result.minimum_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_43_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_43_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $42,000.00
  assertion result.minimum_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_44_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_44_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $42,000.01
  assertion result.minimum_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_45_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_45_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $51,999.99
  assertion result.minimum_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_46_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_46_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $52,000.00
  assertion result.minimum_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_47_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_47_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $52,000.01
  assertion result.minimum_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_48_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_48_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $61,999.99
  assertion result.minimum_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_49_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_49_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $62,000.00
  assertion result.minimum_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_50_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_50_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $62,000.01
  assertion result.minimum_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_51_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_51_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $71,999.99
  assertion result.minimum_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_52_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_52_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $72,000.00
  assertion result.minimum_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_53_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_53_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $72,000.01
  assertion result.minimum_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_54_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_54_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $99,999.99
  assertion result.minimum_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_55_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_55_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $100,000.00
  assertion result.minimum_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_56_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_56_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $100,000.01
  assertion result.minimum_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_57_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_57_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $149,999.99
  assertion result.minimum_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_58_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_58_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $150,000.00
  assertion result.minimum_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_59_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_59_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $150,000.01
  assertion result.minimum_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_60_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_60_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $199,999.99
  assertion result.minimum_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_61_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_61_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $200,000.00
  assertion result.minimum_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Scale_minimum_62_2023:
  output result scope Valencia_scale_2023.ValenciaGeneralScale2023
scope Test_CV_Scale_minimum_62_2023:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $200,000.01
  assertion result.minimum_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CV_Taxpayer_Minimum_Age_64_2023:
  output result scope Valencia_minimum_2023.ValenciaTaxpayerMinimum2023
scope Test_CV_Taxpayer_Minimum_Age_64_2023:
  definition result.taxpayer_birth_date equals |1959-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,105.00

#[test]
declaration scope Test_CV_Taxpayer_Minimum_Age_65_2023:
  output result scope Valencia_minimum_2023.ValenciaTaxpayerMinimum2023
scope Test_CV_Taxpayer_Minimum_Age_65_2023:
  definition result.taxpayer_birth_date equals |1958-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $7,370.00

#[test]
declaration scope Test_CV_Taxpayer_Minimum_Age_74_2023:
  output result scope Valencia_minimum_2023.ValenciaTaxpayerMinimum2023
scope Test_CV_Taxpayer_Minimum_Age_74_2023:
  definition result.taxpayer_birth_date equals |1949-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $7,370.00

#[test]
declaration scope Test_CV_Taxpayer_Minimum_Age_75_2023:
  output result scope Valencia_minimum_2023.ValenciaTaxpayerMinimum2023
scope Test_CV_Taxpayer_Minimum_Age_75_2023:
  definition result.taxpayer_birth_date equals |1948-01-01|
  definition result.accrual_date equals |2023-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,910.00
```
