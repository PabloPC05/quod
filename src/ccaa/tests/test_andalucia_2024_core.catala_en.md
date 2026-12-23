> Using Andalucia_scale_2024
> Using Andalucia_minimum_2024
> Using Fiscal_types

# IRPF autonómico de Andalucia — ejercicio 2024

## Escala autonómica: fronteras de cada tramo


```catala
#[test]
declaration scope Test_Andalucia_Scale_Zero_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_Zero_2024:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B2_Below_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B2_Below_2024:
  definition result.general_taxable_base equals $12,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,235.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B2_At_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B2_At_2024:
  definition result.general_taxable_base equals $13,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,235.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B2_Above_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B2_Above_2024:
  definition result.general_taxable_base equals $13,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $1,235.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B3_Below_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B3_Below_2024:
  definition result.general_taxable_base equals $21,099.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,207.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B3_At_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B3_At_2024:
  definition result.general_taxable_base equals $21,100.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,207.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B3_Above_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B3_Above_2024:
  definition result.general_taxable_base equals $21,100.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $2,207.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B4_Below_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B4_Below_2024:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,322.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B4_At_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B4_At_2024:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,322.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B4_Above_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B4_Above_2024:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $4,322.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B5_Below_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B5_Below_2024:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,910.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B5_At_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B5_At_2024:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,910.00



```

```catala
#[test]
declaration scope Test_Andalucia_Scale_B5_Above_2024:
  output result scope Andalucia_scale_2024.AndaluciaGeneralScale2024
scope Test_Andalucia_Scale_B5_Above_2024:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.minimum_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $8,910.00



```

## Mínimo del contribuyente: fronteras de edad


```catala
#[test]
declaration scope Test_Andalucia_Minimum_Age64_2024:
  output result scope Andalucia_minimum_2024.AndaluciaTaxpayerAllowance2024
scope Test_Andalucia_Minimum_Age64_2024:
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,790.00



```

```catala
#[test]
declaration scope Test_Andalucia_Minimum_Age65_2024:
  output result scope Andalucia_minimum_2024.AndaluciaTaxpayerAllowance2024
scope Test_Andalucia_Minimum_Age65_2024:
  definition result.taxpayer_birth_date equals |1959-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990.00



```

```catala
#[test]
declaration scope Test_Andalucia_Minimum_Age74_2024:
  output result scope Andalucia_minimum_2024.AndaluciaTaxpayerAllowance2024
scope Test_Andalucia_Minimum_Age74_2024:
  definition result.taxpayer_birth_date equals |1950-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990.00



```

```catala
#[test]
declaration scope Test_Andalucia_Minimum_Age75_2024:
  output result scope Andalucia_minimum_2024.AndaluciaTaxpayerAllowance2024
scope Test_Andalucia_Minimum_Age75_2024:
  definition result.taxpayer_birth_date equals |1949-12-31|
  definition result.accrual_date equals |2024-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,450.00
```
