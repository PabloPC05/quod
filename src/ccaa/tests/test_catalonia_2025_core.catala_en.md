> Using Catalonia_scale_2025
> Using Catalonia_minimum_2025

# IRPF 2025 — fronteras de escala y mínimo (Catalonia)

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_0:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_0:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $0.00
  assertion result.regional_general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_1:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_1:
  definition result.general_taxable_base equals $12,499.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,187.50
  assertion result.regional_general_gross_tax = $1,187.50
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_2:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_2:
  definition result.general_taxable_base equals $12,500.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,187.50
  assertion result.regional_general_gross_tax = $1,187.50
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_3:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_3:
  definition result.general_taxable_base equals $12,500.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $1,187.50
  assertion result.regional_general_gross_tax = $1,187.50
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_4:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_4:
  definition result.general_taxable_base equals $21,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,375.00
  assertion result.regional_general_gross_tax = $2,375.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_5:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_5:
  definition result.general_taxable_base equals $22,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,375.00
  assertion result.regional_general_gross_tax = $2,375.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_6:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_6:
  definition result.general_taxable_base equals $22,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $2,375.00
  assertion result.regional_general_gross_tax = $2,375.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_7:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_7:
  definition result.general_taxable_base equals $32,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,135.00
  assertion result.regional_general_gross_tax = $4,135.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_8:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_8:
  definition result.general_taxable_base equals $33,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,135.00
  assertion result.regional_general_gross_tax = $4,135.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_9:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_9:
  definition result.general_taxable_base equals $33,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $4,135.00
  assertion result.regional_general_gross_tax = $4,135.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_10:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_10:
  definition result.general_taxable_base equals $52,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,935.00
  assertion result.regional_general_gross_tax = $7,935.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_11:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_11:
  definition result.general_taxable_base equals $53,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,935.00
  assertion result.regional_general_gross_tax = $7,935.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_12:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_12:
  definition result.general_taxable_base equals $53,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $7,935.00
  assertion result.regional_general_gross_tax = $7,935.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_13:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_13:
  definition result.general_taxable_base equals $89,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $15,890.00
  assertion result.regional_general_gross_tax = $15,890.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_14:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_14:
  definition result.general_taxable_base equals $90,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $15,890.00
  assertion result.regional_general_gross_tax = $15,890.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_15:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_15:
  definition result.general_taxable_base equals $90,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $15,890.00
  assertion result.regional_general_gross_tax = $15,890.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_16:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_16:
  definition result.general_taxable_base equals $119,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $22,940.00
  assertion result.regional_general_gross_tax = $22,940.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_17:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_17:
  definition result.general_taxable_base equals $120,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $22,940.00
  assertion result.regional_general_gross_tax = $22,940.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_18:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_18:
  definition result.general_taxable_base equals $120,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $22,940.00
  assertion result.regional_general_gross_tax = $22,940.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_19:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_19:
  definition result.general_taxable_base equals $174,999.99
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $36,415.00
  assertion result.regional_general_gross_tax = $36,415.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_20:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_20:
  definition result.general_taxable_base equals $175,000.00
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $36,415.00
  assertion result.regional_general_gross_tax = $36,415.00
```

```catala
#[test]
declaration scope Test_Catalonia2025_Boundary_21:
  output result scope Catalonia_scale_2025.CataloniaGeneralScale2025
scope Test_Catalonia2025_Boundary_21:
  definition result.general_taxable_base equals $175,000.01
  definition result.minimum_in_general_base equals $0.00
  assertion result.base_scale_tax = $36,415.00
  assertion result.regional_general_gross_tax = $36,415.00
```

## Minimum taxpayer amount

```catala
#[test]
declaration scope Test_Catalonia2025_Minimum_Taxpayer:
  output result scope Catalonia_minimum_2025.CataloniaTaxpayerAllowance2025
scope Test_Catalonia2025_Minimum_Taxpayer:
  assertion result.regional_taxpayer_personal_allowance = $5,550
```
