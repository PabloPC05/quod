> Using Catalonia_scale_2024
> Using Catalonia_minimum_2024
> Using Fiscal_types

# IRPF autonómico de Catalonia — ejercicio 2024

## Escala autonómica: fronteras de cada tramo


```catala
#[test]
declaration scope Test_Catalonia_Scale_Zero_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_Zero_2024:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B2_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B2_Below_2024:
  definition result.general_taxable_base equals $12,449.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,307.25
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,307.25



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B2_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B2_At_2024:
  definition result.general_taxable_base equals $12,450.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,307.25
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,307.25



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B2_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B2_Above_2024:
  definition result.general_taxable_base equals $12,450.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,307.25
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,307.25



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B3_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B3_Below_2024:
  definition result.general_taxable_base equals $17,707.19
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,938.11
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,938.11



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B3_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B3_At_2024:
  definition result.general_taxable_base equals $17,707.20
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,938.11
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,938.11



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B3_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B3_Above_2024:
  definition result.general_taxable_base equals $17,707.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,938.11
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,938.11



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B4_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B4_Below_2024:
  definition result.general_taxable_base equals $20,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,399.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,399.10



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B4_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B4_At_2024:
  definition result.general_taxable_base equals $21,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,399.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,399.10



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B4_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B4_Above_2024:
  definition result.general_taxable_base equals $21,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,399.10
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,399.10



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B5_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B5_Below_2024:
  definition result.general_taxable_base equals $33,007.19
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,200.18
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,200.18



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B5_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B5_At_2024:
  definition result.general_taxable_base equals $33,007.20
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,200.18
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,200.18



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B5_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B5_Above_2024:
  definition result.general_taxable_base equals $33,007.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,200.18
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,200.18



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B6_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B6_Below_2024:
  definition result.general_taxable_base equals $53,407.19
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,035.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,035.38



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B6_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B6_At_2024:
  definition result.general_taxable_base equals $53,407.20
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,035.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,035.38



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B6_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B6_Above_2024:
  definition result.general_taxable_base equals $53,407.21
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,035.38
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,035.38



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B7_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B7_Below_2024:
  definition result.general_taxable_base equals $89,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $15,902.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $15,902.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B7_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B7_At_2024:
  definition result.general_taxable_base equals $90,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $15,902.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $15,902.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B7_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B7_Above_2024:
  definition result.general_taxable_base equals $90,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $15,902.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $15,902.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B8_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B8_Below_2024:
  definition result.general_taxable_base equals $119,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $22,952.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $22,952.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B8_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B8_At_2024:
  definition result.general_taxable_base equals $120,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $22,952.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $22,952.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B8_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B8_Above_2024:
  definition result.general_taxable_base equals $120,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $22,952.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $22,952.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B9_Below_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B9_Below_2024:
  definition result.general_taxable_base equals $174,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $36,427.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $36,427.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B9_At_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B9_At_2024:
  definition result.general_taxable_base equals $175,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $36,427.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $36,427.83



```

```catala
#[test]
declaration scope Test_Catalonia_Scale_B9_Above_2024:
  output result scope Catalonia_scale_2024.CataloniaGeneralScale2024
scope Test_Catalonia_Scale_B9_Above_2024:
  definition result.general_taxable_base equals $175,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $36,427.83
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $36,427.83



```

## Mínimo del contribuyente: fronteras de edad


```catala
#[test]
declaration scope Test_Catalonia_Minimum_Age64_2024:
  output result scope Catalonia_minimum_2024.CataloniaTaxpayerAllowance2024
scope Test_Catalonia_Minimum_Age64_2024:
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00



```

```catala
#[test]
declaration scope Test_Catalonia_Minimum_Age65_2024:
  output result scope Catalonia_minimum_2024.CataloniaTaxpayerAllowance2024
scope Test_Catalonia_Minimum_Age65_2024:
  definition result.taxpayer_birth_date equals |1959-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00



```

```catala
#[test]
declaration scope Test_Catalonia_Minimum_Age74_2024:
  output result scope Catalonia_minimum_2024.CataloniaTaxpayerAllowance2024
scope Test_Catalonia_Minimum_Age74_2024:
  definition result.taxpayer_birth_date equals |1950-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,700.00



```

```catala
#[test]
declaration scope Test_Catalonia_Minimum_Age75_2024:
  output result scope Catalonia_minimum_2024.CataloniaTaxpayerAllowance2024
scope Test_Catalonia_Minimum_Age75_2024:
  definition result.taxpayer_birth_date equals |1949-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,100.00
```
