> Using Valencia_scale_2024
> Using Valencia_minimum_2024
> Using Fiscal_types

# IRPF autonómico de Valencia — ejercicio 2024

## Escala autonómica: fronteras de cada tramo


```catala
#[test]
declaration scope Test_Valencia_Scale_Zero_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_Zero_2024:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B2_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B2_Below_2024:
  definition result.general_taxable_base equals $11,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,080.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B2_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B2_At_2024:
  definition result.general_taxable_base equals $12,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,080.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B2_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B2_Above_2024:
  definition result.general_taxable_base equals $12,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,080.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B3_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B3_Below_2024:
  definition result.general_taxable_base equals $21,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,280.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B3_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B3_At_2024:
  definition result.general_taxable_base equals $22,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,280.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B3_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B3_Above_2024:
  definition result.general_taxable_base equals $22,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,280.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B4_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B4_Below_2024:
  definition result.general_taxable_base equals $31,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,780.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B4_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B4_At_2024:
  definition result.general_taxable_base equals $32,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,780.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B4_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B4_Above_2024:
  definition result.general_taxable_base equals $32,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $3,780.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B5_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B5_Below_2024:
  definition result.general_taxable_base equals $41,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $5,530.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B5_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B5_At_2024:
  definition result.general_taxable_base equals $42,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $5,530.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B5_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B5_Above_2024:
  definition result.general_taxable_base equals $42,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $5,530.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B6_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B6_Below_2024:
  definition result.general_taxable_base equals $51,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,530.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B6_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B6_At_2024:
  definition result.general_taxable_base equals $52,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,530.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B6_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B6_Above_2024:
  definition result.general_taxable_base equals $52,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $7,530.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B7_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B7_Below_2024:
  definition result.general_taxable_base equals $61,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $9,780.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B7_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B7_At_2024:
  definition result.general_taxable_base equals $62,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $9,780.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B7_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B7_Above_2024:
  definition result.general_taxable_base equals $62,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $9,780.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B8_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B8_Below_2024:
  definition result.general_taxable_base equals $71,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $12,280.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B8_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B8_At_2024:
  definition result.general_taxable_base equals $72,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $12,280.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B8_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B8_Above_2024:
  definition result.general_taxable_base equals $72,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $12,280.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B9_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B9_Below_2024:
  definition result.general_taxable_base equals $99,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $19,700.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B9_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B9_At_2024:
  definition result.general_taxable_base equals $100,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $19,700.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B9_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B9_Above_2024:
  definition result.general_taxable_base equals $100,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $19,700.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B10_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B10_Below_2024:
  definition result.general_taxable_base equals $149,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $33,450.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B10_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B10_At_2024:
  definition result.general_taxable_base equals $150,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $33,450.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B10_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B10_Above_2024:
  definition result.general_taxable_base equals $150,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $33,450.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B11_Below_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B11_Below_2024:
  definition result.general_taxable_base equals $199,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $47,700.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B11_At_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B11_At_2024:
  definition result.general_taxable_base equals $200,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $47,700.00



```

```catala
#[test]
declaration scope Test_Valencia_Scale_B11_Above_2024:
  output result scope Valencia_scale_2024.ValenciaGeneralScale2024
scope Test_Valencia_Scale_B11_Above_2024:
  definition result.general_taxable_base equals $200,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $47,700.00



```

## Mínimo del contribuyente: fronteras de edad


```catala
#[test]
declaration scope Test_Valencia_Minimum_Age64_2024:
  output result scope Valencia_minimum_2024.ValenciaTaxpayerAllowance2024
scope Test_Valencia_Minimum_Age64_2024:
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,105.00



```

```catala
#[test]
declaration scope Test_Valencia_Minimum_Age65_2024:
  output result scope Valencia_minimum_2024.ValenciaTaxpayerAllowance2024
scope Test_Valencia_Minimum_Age65_2024:
  definition result.taxpayer_birth_date equals |1959-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370.00



```

```catala
#[test]
declaration scope Test_Valencia_Minimum_Age74_2024:
  output result scope Valencia_minimum_2024.ValenciaTaxpayerAllowance2024
scope Test_Valencia_Minimum_Age74_2024:
  definition result.taxpayer_birth_date equals |1950-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,370.00



```

```catala
#[test]
declaration scope Test_Valencia_Minimum_Age75_2024:
  output result scope Valencia_minimum_2024.ValenciaTaxpayerAllowance2024
scope Test_Valencia_Minimum_Age75_2024:
  definition result.taxpayer_birth_date equals |1949-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,910.00
```
