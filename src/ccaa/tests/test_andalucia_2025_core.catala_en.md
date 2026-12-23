> Using Andalucia_scale_2025
> Using Andalucia_minimum_2025

# IRPF 2025 — fronteras de escala y mínimo (Andalucia)

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_0:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_0:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_1:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_1:
  definition result.general_taxable_base equals $12,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $1,235.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_2:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_2:
  definition result.general_taxable_base equals $13,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $1,235.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_3:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_3:
  definition result.general_taxable_base equals $13,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,235.00
  assertion result.regional_general_gross_tax = $1,235.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_4:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_4:
  definition result.general_taxable_base equals $21,099.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $2,207.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_5:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_5:
  definition result.general_taxable_base equals $21,100.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $2,207.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_6:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_6:
  definition result.general_taxable_base equals $21,100.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,207.00
  assertion result.regional_general_gross_tax = $2,207.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_7:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_7:
  definition result.general_taxable_base equals $35,199.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $4,322.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_8:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_8:
  definition result.general_taxable_base equals $35,200.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $4,322.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_9:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_9:
  definition result.general_taxable_base equals $35,200.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,322.00
  assertion result.regional_general_gross_tax = $4,322.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_10:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_10:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $8,910.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_11:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_11:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $8,910.00
```

```catala
#[test]
declaration scope Test_Andalucia2025_Boundary_12:
  output result scope Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Test_Andalucia2025_Boundary_12:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $8,910.00
  assertion result.regional_general_gross_tax = $8,910.00
```

## Minimum taxpayer age boundaries
```catala
#[test]
declaration scope Test_Andalucia2025_Minimum_Age_64:
  output result scope Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Test_Andalucia2025_Minimum_Age_64:
  definition result.taxpayer_birth_date equals |1961-01-02|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $5,790
#[test]
declaration scope Test_Andalucia2025_Minimum_Age_65:
  output result scope Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Test_Andalucia2025_Minimum_Age_65:
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $6,990
#[test]
declaration scope Test_Andalucia2025_Minimum_Age_75:
  output result scope Andalucia_minimum_2025.AndaluciaTaxpayerAllowance2025
scope Test_Andalucia2025_Minimum_Age_75:
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2025-01-01|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```
