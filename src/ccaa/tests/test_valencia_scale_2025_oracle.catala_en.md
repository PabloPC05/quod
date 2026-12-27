> Using Valencia_scale_2025

Blind Oracle: los resultados se calcularon desde la escala autonómica publicada para el ejercicio 2025.

```catala
#[test]
# Punto de frontera 0.
declaration scope Valencia_scale_2025_base_zero_Oracle_1:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_zero_Oracle_1:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $0.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $0.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $0.00)
```

```catala
#[test]
# Umbral u = $12000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_12000_below_Oracle_2:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_12000_below_Oracle_2:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $11999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1080.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1080.00)
```

```catala
#[test]
# Umbral u = $12000.00; punto u.
declaration scope Valencia_scale_2025_base_12000_at_Oracle_3:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_12000_at_Oracle_3:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $12000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1080.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1080.00)
```

```catala
#[test]
# Umbral u = $12000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_12000_above_Oracle_4:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_12000_above_Oracle_4:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $12000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1080.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1080.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_22000_below_Oracle_5:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_22000_below_Oracle_5:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $21999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2280.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2280.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u.
declaration scope Valencia_scale_2025_base_22000_at_Oracle_6:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_22000_at_Oracle_6:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $22000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2280.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2280.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_22000_above_Oracle_7:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_22000_above_Oracle_7:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $22000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2280.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2280.00)
```

```catala
#[test]
# Umbral u = $32000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_32000_below_Oracle_8:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_32000_below_Oracle_8:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $31999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $3780.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $3780.00)
```

```catala
#[test]
# Umbral u = $32000.00; punto u.
declaration scope Valencia_scale_2025_base_32000_at_Oracle_9:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_32000_at_Oracle_9:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $32000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $3780.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $3780.00)
```

```catala
#[test]
# Umbral u = $32000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_32000_above_Oracle_10:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_32000_above_Oracle_10:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $32000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $3780.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $3780.00)
```

```catala
#[test]
# Umbral u = $42000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_42000_below_Oracle_11:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_42000_below_Oracle_11:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $41999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $5530.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $5530.00)
```

```catala
#[test]
# Umbral u = $42000.00; punto u.
declaration scope Valencia_scale_2025_base_42000_at_Oracle_12:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_42000_at_Oracle_12:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $42000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $5530.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $5530.00)
```

```catala
#[test]
# Umbral u = $42000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_42000_above_Oracle_13:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_42000_above_Oracle_13:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $42000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $5530.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $5530.00)
```

```catala
#[test]
# Umbral u = $52000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_52000_below_Oracle_14:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_52000_below_Oracle_14:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $51999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $7530.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $7530.00)
```

```catala
#[test]
# Umbral u = $52000.00; punto u.
declaration scope Valencia_scale_2025_base_52000_at_Oracle_15:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_52000_at_Oracle_15:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $52000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $7530.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $7530.00)
```

```catala
#[test]
# Umbral u = $52000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_52000_above_Oracle_16:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_52000_above_Oracle_16:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $52000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $7530.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $7530.00)
```

```catala
#[test]
# Umbral u = $62000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_62000_below_Oracle_17:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_62000_below_Oracle_17:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $61999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $9780.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $9780.00)
```

```catala
#[test]
# Umbral u = $62000.00; punto u.
declaration scope Valencia_scale_2025_base_62000_at_Oracle_18:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_62000_at_Oracle_18:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $62000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $9780.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $9780.00)
```

```catala
#[test]
# Umbral u = $62000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_62000_above_Oracle_19:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_62000_above_Oracle_19:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $62000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $9780.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $9780.00)
```

```catala
#[test]
# Umbral u = $72000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_72000_below_Oracle_20:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_72000_below_Oracle_20:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $71999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $12280.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $12280.00)
```

```catala
#[test]
# Umbral u = $72000.00; punto u.
declaration scope Valencia_scale_2025_base_72000_at_Oracle_21:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_72000_at_Oracle_21:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $72000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $12280.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $12280.00)
```

```catala
#[test]
# Umbral u = $72000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_72000_above_Oracle_22:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_72000_above_Oracle_22:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $72000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $12280.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $12280.00)
```

```catala
#[test]
# Umbral u = $100000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_100000_below_Oracle_23:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_100000_below_Oracle_23:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $99999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $19700.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $19700.00)
```

```catala
#[test]
# Umbral u = $100000.00; punto u.
declaration scope Valencia_scale_2025_base_100000_at_Oracle_24:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_100000_at_Oracle_24:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $100000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $19700.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $19700.00)
```

```catala
#[test]
# Umbral u = $100000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_100000_above_Oracle_25:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_100000_above_Oracle_25:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $100000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $19700.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $19700.00)
```

```catala
#[test]
# Umbral u = $150000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_150000_below_Oracle_26:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_150000_below_Oracle_26:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $149999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $33450.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $33450.00)
```

```catala
#[test]
# Umbral u = $150000.00; punto u.
declaration scope Valencia_scale_2025_base_150000_at_Oracle_27:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_150000_at_Oracle_27:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $150000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $33450.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $33450.00)
```

```catala
#[test]
# Umbral u = $150000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_150000_above_Oracle_28:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_150000_above_Oracle_28:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $150000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $33450.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $33450.00)
```

```catala
#[test]
# Umbral u = $200000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_base_200000_below_Oracle_29:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_200000_below_Oracle_29:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $199999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $47700.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $47700.00)
```

```catala
#[test]
# Umbral u = $200000.00; punto u.
declaration scope Valencia_scale_2025_base_200000_at_Oracle_30:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_200000_at_Oracle_30:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $200000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $47700.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $47700.00)
```

```catala
#[test]
# Umbral u = $200000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_base_200000_above_Oracle_31:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_base_200000_above_Oracle_31:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $200000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $47700.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $47700.00)
```

```catala
#[test]
# Punto de frontera 0.
declaration scope Valencia_scale_2025_minimum_zero_Oracle_32:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_zero_Oracle_32:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $62450.00)
```

```catala
#[test]
# Umbral u = $12000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_12000_below_Oracle_33:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_12000_below_Oracle_33:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $11999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $1080.00)
  assertion (computation.regional_general_gross_tax = $61370.00)
```

```catala
#[test]
# Umbral u = $12000.00; punto u.
declaration scope Valencia_scale_2025_minimum_12000_at_Oracle_34:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_12000_at_Oracle_34:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $12000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $1080.00)
  assertion (computation.regional_general_gross_tax = $61370.00)
```

```catala
#[test]
# Umbral u = $12000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_12000_above_Oracle_35:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_12000_above_Oracle_35:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $12000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $1080.00)
  assertion (computation.regional_general_gross_tax = $61370.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_22000_below_Oracle_36:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_22000_below_Oracle_36:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $21999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $2280.00)
  assertion (computation.regional_general_gross_tax = $60170.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u.
declaration scope Valencia_scale_2025_minimum_22000_at_Oracle_37:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_22000_at_Oracle_37:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $22000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $2280.00)
  assertion (computation.regional_general_gross_tax = $60170.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_22000_above_Oracle_38:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_22000_above_Oracle_38:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $22000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $2280.00)
  assertion (computation.regional_general_gross_tax = $60170.00)
```

```catala
#[test]
# Umbral u = $32000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_32000_below_Oracle_39:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_32000_below_Oracle_39:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $31999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $3780.00)
  assertion (computation.regional_general_gross_tax = $58670.00)
```

```catala
#[test]
# Umbral u = $32000.00; punto u.
declaration scope Valencia_scale_2025_minimum_32000_at_Oracle_40:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_32000_at_Oracle_40:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $32000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $3780.00)
  assertion (computation.regional_general_gross_tax = $58670.00)
```

```catala
#[test]
# Umbral u = $32000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_32000_above_Oracle_41:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_32000_above_Oracle_41:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $32000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $3780.00)
  assertion (computation.regional_general_gross_tax = $58670.00)
```

```catala
#[test]
# Umbral u = $42000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_42000_below_Oracle_42:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_42000_below_Oracle_42:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $41999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $5530.00)
  assertion (computation.regional_general_gross_tax = $56920.00)
```

```catala
#[test]
# Umbral u = $42000.00; punto u.
declaration scope Valencia_scale_2025_minimum_42000_at_Oracle_43:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_42000_at_Oracle_43:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $42000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $5530.00)
  assertion (computation.regional_general_gross_tax = $56920.00)
```

```catala
#[test]
# Umbral u = $42000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_42000_above_Oracle_44:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_42000_above_Oracle_44:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $42000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $5530.00)
  assertion (computation.regional_general_gross_tax = $56920.00)
```

```catala
#[test]
# Umbral u = $52000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_52000_below_Oracle_45:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_52000_below_Oracle_45:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $51999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $7530.00)
  assertion (computation.regional_general_gross_tax = $54920.00)
```

```catala
#[test]
# Umbral u = $52000.00; punto u.
declaration scope Valencia_scale_2025_minimum_52000_at_Oracle_46:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_52000_at_Oracle_46:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $52000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $7530.00)
  assertion (computation.regional_general_gross_tax = $54920.00)
```

```catala
#[test]
# Umbral u = $52000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_52000_above_Oracle_47:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_52000_above_Oracle_47:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $52000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $7530.00)
  assertion (computation.regional_general_gross_tax = $54920.00)
```

```catala
#[test]
# Umbral u = $62000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_62000_below_Oracle_48:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_62000_below_Oracle_48:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $61999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $9780.00)
  assertion (computation.regional_general_gross_tax = $52670.00)
```

```catala
#[test]
# Umbral u = $62000.00; punto u.
declaration scope Valencia_scale_2025_minimum_62000_at_Oracle_49:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_62000_at_Oracle_49:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $62000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $9780.00)
  assertion (computation.regional_general_gross_tax = $52670.00)
```

```catala
#[test]
# Umbral u = $62000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_62000_above_Oracle_50:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_62000_above_Oracle_50:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $62000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $9780.00)
  assertion (computation.regional_general_gross_tax = $52670.00)
```

```catala
#[test]
# Umbral u = $72000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_72000_below_Oracle_51:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_72000_below_Oracle_51:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $71999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $12280.00)
  assertion (computation.regional_general_gross_tax = $50170.00)
```

```catala
#[test]
# Umbral u = $72000.00; punto u.
declaration scope Valencia_scale_2025_minimum_72000_at_Oracle_52:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_72000_at_Oracle_52:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $72000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $12280.00)
  assertion (computation.regional_general_gross_tax = $50170.00)
```

```catala
#[test]
# Umbral u = $72000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_72000_above_Oracle_53:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_72000_above_Oracle_53:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $72000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $12280.00)
  assertion (computation.regional_general_gross_tax = $50170.00)
```

```catala
#[test]
# Umbral u = $100000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_100000_below_Oracle_54:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_100000_below_Oracle_54:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $99999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $19700.00)
  assertion (computation.regional_general_gross_tax = $42750.00)
```

```catala
#[test]
# Umbral u = $100000.00; punto u.
declaration scope Valencia_scale_2025_minimum_100000_at_Oracle_55:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_100000_at_Oracle_55:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $100000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $19700.00)
  assertion (computation.regional_general_gross_tax = $42750.00)
```

```catala
#[test]
# Umbral u = $100000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_100000_above_Oracle_56:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_100000_above_Oracle_56:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $100000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $19700.00)
  assertion (computation.regional_general_gross_tax = $42750.00)
```

```catala
#[test]
# Umbral u = $150000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_150000_below_Oracle_57:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_150000_below_Oracle_57:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $149999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $33450.00)
  assertion (computation.regional_general_gross_tax = $29000.00)
```

```catala
#[test]
# Umbral u = $150000.00; punto u.
declaration scope Valencia_scale_2025_minimum_150000_at_Oracle_58:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_150000_at_Oracle_58:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $150000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $33450.00)
  assertion (computation.regional_general_gross_tax = $29000.00)
```

```catala
#[test]
# Umbral u = $150000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_150000_above_Oracle_59:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_150000_above_Oracle_59:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $150000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $33450.00)
  assertion (computation.regional_general_gross_tax = $29000.00)
```

```catala
#[test]
# Umbral u = $200000.00; punto u - $0.01.
declaration scope Valencia_scale_2025_minimum_200000_below_Oracle_60:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_200000_below_Oracle_60:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $199999.99
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $47700.00)
  assertion (computation.regional_general_gross_tax = $14750.00)
```

```catala
#[test]
# Umbral u = $200000.00; punto u.
declaration scope Valencia_scale_2025_minimum_200000_at_Oracle_61:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_200000_at_Oracle_61:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $200000.00
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $47700.00)
  assertion (computation.regional_general_gross_tax = $14750.00)
```

```catala
#[test]
# Umbral u = $200000.00; punto u + $0.01.
declaration scope Valencia_scale_2025_minimum_200000_above_Oracle_62:
  output computation content Valencia_scale_2025.ValenciaGeneralScale2025
scope Valencia_scale_2025_minimum_200000_above_Oracle_62:
  definition computation equals
    output of Valencia_scale_2025.ValenciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $200000.01
    }
  assertion (computation.base_scale_tax = $62450.00)
  assertion (computation.minimum_scale_tax = $47700.00)
  assertion (computation.regional_general_gross_tax = $14750.00)
```
