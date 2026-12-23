> Using Valencia_scale_2025
> Using Valencia_minimum_2025

# IRPF 2025 — fronteras de escala y mínimo (Valencia)

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_0:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_0:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_1:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_1:
  definition result.general_taxable_base equals $11,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $1,080.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_2:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_2:
  definition result.general_taxable_base equals $12,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $1,080.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_3:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_3:
  definition result.general_taxable_base equals $12,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,080.00
  assertion result.regional_general_gross_tax = $1,080.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_4:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_4:
  definition result.general_taxable_base equals $21,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $2,280.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_5:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_5:
  definition result.general_taxable_base equals $22,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $2,280.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_6:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_6:
  definition result.general_taxable_base equals $22,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,280.00
  assertion result.regional_general_gross_tax = $2,280.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_7:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_7:
  definition result.general_taxable_base equals $31,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $3,780.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_8:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_8:
  definition result.general_taxable_base equals $32,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $3,780.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_9:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_9:
  definition result.general_taxable_base equals $32,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $3,780.00
  assertion result.regional_general_gross_tax = $3,780.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_10:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_10:
  definition result.general_taxable_base equals $41,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $5,530.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_11:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_11:
  definition result.general_taxable_base equals $42,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $5,530.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_12:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_12:
  definition result.general_taxable_base equals $42,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $5,530.00
  assertion result.regional_general_gross_tax = $5,530.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_13:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_13:
  definition result.general_taxable_base equals $51,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $7,530.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_14:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_14:
  definition result.general_taxable_base equals $52,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $7,530.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_15:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_15:
  definition result.general_taxable_base equals $52,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,530.00
  assertion result.regional_general_gross_tax = $7,530.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_16:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_16:
  definition result.general_taxable_base equals $61,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $9,780.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_17:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_17:
  definition result.general_taxable_base equals $62,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $9,780.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_18:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_18:
  definition result.general_taxable_base equals $62,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $9,780.00
  assertion result.regional_general_gross_tax = $9,780.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_19:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_19:
  definition result.general_taxable_base equals $71,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $12,280.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_20:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_20:
  definition result.general_taxable_base equals $72,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $12,280.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_21:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_21:
  definition result.general_taxable_base equals $72,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $12,280.00
  assertion result.regional_general_gross_tax = $12,280.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_22:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_22:
  definition result.general_taxable_base equals $99,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $19,700.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_23:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_23:
  definition result.general_taxable_base equals $100,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $19,700.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_24:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_24:
  definition result.general_taxable_base equals $100,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $19,700.00
  assertion result.regional_general_gross_tax = $19,700.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_25:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_25:
  definition result.general_taxable_base equals $149,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $33,450.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_26:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_26:
  definition result.general_taxable_base equals $150,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $33,450.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_27:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_27:
  definition result.general_taxable_base equals $150,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $33,450.00
  assertion result.regional_general_gross_tax = $33,450.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_28:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_28:
  definition result.general_taxable_base equals $199,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $47,700.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_29:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_29:
  definition result.general_taxable_base equals $200,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $47,700.00
```

```catala
#[test]
declaration scope Test_Valencia2025_Boundary_30:
  output result scope Valencia_scale_2025.ValenciaGeneralScale2025
scope Test_Valencia2025_Boundary_30:
  definition result.general_taxable_base equals $200,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $47,700.00
  assertion result.regional_general_gross_tax = $47,700.00
```

## Minimum taxpayer age boundaries
```catala
#[test]
declaration scope Test_Valencia2025_Minimum_Age_64:
  output result scope Valencia_minimum_2025.ValenciaTaxpayerAllowance2025
scope Test_Valencia2025_Minimum_Age_64:
  definition result.taxpayer_birth_date equals |1961-01-02|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,105
#[test]
declaration scope Test_Valencia2025_Minimum_Age_65:
  output result scope Valencia_minimum_2025.ValenciaTaxpayerAllowance2025
scope Test_Valencia2025_Minimum_Age_65:
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $7,370
#[test]
declaration scope Test_Valencia2025_Minimum_Age_75:
  output result scope Valencia_minimum_2025.ValenciaTaxpayerAllowance2025
scope Test_Valencia2025_Minimum_Age_75:
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,910
```
