> Using Catalonia_scale_2025

Blind Oracle: los resultados se calcularon desde la escala autonómica publicada para el ejercicio 2025.

```catala
#[test]
# Punto de frontera 0.
declaration scope Catalonia_scale_2025_base_zero_Oracle_1:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_zero_Oracle_1:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $0.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $0.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $0.00)
```

```catala
#[test]
# Umbral u = $12500.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_12500_below_Oracle_2:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_12500_below_Oracle_2:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $12499.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1187.50)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1187.50)
```

```catala
#[test]
# Umbral u = $12500.00; punto u.
declaration scope Catalonia_scale_2025_base_12500_at_Oracle_3:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_12500_at_Oracle_3:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $12500.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1187.50)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1187.50)
```

```catala
#[test]
# Umbral u = $12500.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_12500_above_Oracle_4:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_12500_above_Oracle_4:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $12500.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1187.50)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1187.50)
```

```catala
#[test]
# Umbral u = $22000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_22000_below_Oracle_5:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_22000_below_Oracle_5:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $21999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2375.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2375.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u.
declaration scope Catalonia_scale_2025_base_22000_at_Oracle_6:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_22000_at_Oracle_6:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $22000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2375.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2375.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_22000_above_Oracle_7:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_22000_above_Oracle_7:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $22000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2375.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2375.00)
```

```catala
#[test]
# Umbral u = $33000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_33000_below_Oracle_8:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_33000_below_Oracle_8:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $32999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $4135.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $4135.00)
```

```catala
#[test]
# Umbral u = $33000.00; punto u.
declaration scope Catalonia_scale_2025_base_33000_at_Oracle_9:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_33000_at_Oracle_9:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $33000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $4135.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $4135.00)
```

```catala
#[test]
# Umbral u = $33000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_33000_above_Oracle_10:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_33000_above_Oracle_10:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $33000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $4135.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $4135.00)
```

```catala
#[test]
# Umbral u = $53000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_53000_below_Oracle_11:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_53000_below_Oracle_11:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $52999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $7935.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $7935.00)
```

```catala
#[test]
# Umbral u = $53000.00; punto u.
declaration scope Catalonia_scale_2025_base_53000_at_Oracle_12:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_53000_at_Oracle_12:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $53000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $7935.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $7935.00)
```

```catala
#[test]
# Umbral u = $53000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_53000_above_Oracle_13:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_53000_above_Oracle_13:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $53000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $7935.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $7935.00)
```

```catala
#[test]
# Umbral u = $90000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_90000_below_Oracle_14:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_90000_below_Oracle_14:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $89999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $15890.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $15890.00)
```

```catala
#[test]
# Umbral u = $90000.00; punto u.
declaration scope Catalonia_scale_2025_base_90000_at_Oracle_15:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_90000_at_Oracle_15:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $90000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $15890.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $15890.00)
```

```catala
#[test]
# Umbral u = $90000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_90000_above_Oracle_16:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_90000_above_Oracle_16:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $90000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $15890.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $15890.00)
```

```catala
#[test]
# Umbral u = $120000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_120000_below_Oracle_17:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_120000_below_Oracle_17:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $119999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $22940.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $22940.00)
```

```catala
#[test]
# Umbral u = $120000.00; punto u.
declaration scope Catalonia_scale_2025_base_120000_at_Oracle_18:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_120000_at_Oracle_18:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $120000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $22940.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $22940.00)
```

```catala
#[test]
# Umbral u = $120000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_120000_above_Oracle_19:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_120000_above_Oracle_19:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $120000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $22940.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $22940.00)
```

```catala
#[test]
# Umbral u = $175000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_base_175000_below_Oracle_20:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_175000_below_Oracle_20:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $174999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $36415.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $36415.00)
```

```catala
#[test]
# Umbral u = $175000.00; punto u.
declaration scope Catalonia_scale_2025_base_175000_at_Oracle_21:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_175000_at_Oracle_21:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $175000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $36415.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $36415.00)
```

```catala
#[test]
# Umbral u = $175000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_base_175000_above_Oracle_22:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_base_175000_above_Oracle_22:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $175000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $36415.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $36415.00)
```

```catala
#[test]
# Punto de frontera 0.
declaration scope Catalonia_scale_2025_minimum_zero_Oracle_23:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_zero_Oracle_23:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $55540.00)
```

```catala
#[test]
# Umbral u = $12500.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_12500_below_Oracle_24:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_12500_below_Oracle_24:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $12499.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $1187.50)
  assertion (computation.regional_general_gross_tax = $54352.50)
```

```catala
#[test]
# Umbral u = $12500.00; punto u.
declaration scope Catalonia_scale_2025_minimum_12500_at_Oracle_25:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_12500_at_Oracle_25:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $12500.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $1187.50)
  assertion (computation.regional_general_gross_tax = $54352.50)
```

```catala
#[test]
# Umbral u = $12500.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_12500_above_Oracle_26:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_12500_above_Oracle_26:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $12500.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $1187.50)
  assertion (computation.regional_general_gross_tax = $54352.50)
```

```catala
#[test]
# Umbral u = $22000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_22000_below_Oracle_27:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_22000_below_Oracle_27:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $21999.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $2375.00)
  assertion (computation.regional_general_gross_tax = $53165.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u.
declaration scope Catalonia_scale_2025_minimum_22000_at_Oracle_28:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_22000_at_Oracle_28:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $22000.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $2375.00)
  assertion (computation.regional_general_gross_tax = $53165.00)
```

```catala
#[test]
# Umbral u = $22000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_22000_above_Oracle_29:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_22000_above_Oracle_29:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $22000.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $2375.00)
  assertion (computation.regional_general_gross_tax = $53165.00)
```

```catala
#[test]
# Umbral u = $33000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_33000_below_Oracle_30:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_33000_below_Oracle_30:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $32999.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $4135.00)
  assertion (computation.regional_general_gross_tax = $51405.00)
```

```catala
#[test]
# Umbral u = $33000.00; punto u.
declaration scope Catalonia_scale_2025_minimum_33000_at_Oracle_31:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_33000_at_Oracle_31:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $33000.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $4135.00)
  assertion (computation.regional_general_gross_tax = $51405.00)
```

```catala
#[test]
# Umbral u = $33000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_33000_above_Oracle_32:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_33000_above_Oracle_32:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $33000.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $4135.00)
  assertion (computation.regional_general_gross_tax = $51405.00)
```

```catala
#[test]
# Umbral u = $53000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_53000_below_Oracle_33:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_53000_below_Oracle_33:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $52999.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $7935.00)
  assertion (computation.regional_general_gross_tax = $47605.00)
```

```catala
#[test]
# Umbral u = $53000.00; punto u.
declaration scope Catalonia_scale_2025_minimum_53000_at_Oracle_34:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_53000_at_Oracle_34:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $53000.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $7935.00)
  assertion (computation.regional_general_gross_tax = $47605.00)
```

```catala
#[test]
# Umbral u = $53000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_53000_above_Oracle_35:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_53000_above_Oracle_35:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $53000.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $7935.00)
  assertion (computation.regional_general_gross_tax = $47605.00)
```

```catala
#[test]
# Umbral u = $90000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_90000_below_Oracle_36:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_90000_below_Oracle_36:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $89999.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $15890.00)
  assertion (computation.regional_general_gross_tax = $39650.00)
```

```catala
#[test]
# Umbral u = $90000.00; punto u.
declaration scope Catalonia_scale_2025_minimum_90000_at_Oracle_37:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_90000_at_Oracle_37:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $90000.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $15890.00)
  assertion (computation.regional_general_gross_tax = $39650.00)
```

```catala
#[test]
# Umbral u = $90000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_90000_above_Oracle_38:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_90000_above_Oracle_38:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $90000.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $15890.00)
  assertion (computation.regional_general_gross_tax = $39650.00)
```

```catala
#[test]
# Umbral u = $120000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_120000_below_Oracle_39:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_120000_below_Oracle_39:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $119999.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $22940.00)
  assertion (computation.regional_general_gross_tax = $32600.00)
```

```catala
#[test]
# Umbral u = $120000.00; punto u.
declaration scope Catalonia_scale_2025_minimum_120000_at_Oracle_40:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_120000_at_Oracle_40:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $120000.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $22940.00)
  assertion (computation.regional_general_gross_tax = $32600.00)
```

```catala
#[test]
# Umbral u = $120000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_120000_above_Oracle_41:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_120000_above_Oracle_41:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $120000.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $22940.00)
  assertion (computation.regional_general_gross_tax = $32600.00)
```

```catala
#[test]
# Umbral u = $175000.00; punto u - $0.01.
declaration scope Catalonia_scale_2025_minimum_175000_below_Oracle_42:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_175000_below_Oracle_42:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $174999.99
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $36415.00)
  assertion (computation.regional_general_gross_tax = $19125.00)
```

```catala
#[test]
# Umbral u = $175000.00; punto u.
declaration scope Catalonia_scale_2025_minimum_175000_at_Oracle_43:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_175000_at_Oracle_43:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $175000.00
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $36415.00)
  assertion (computation.regional_general_gross_tax = $19125.00)
```

```catala
#[test]
# Umbral u = $175000.00; punto u + $0.01.
declaration scope Catalonia_scale_2025_minimum_175000_above_Oracle_44:
  output computation content Catalonia_scale_2025.CataloniaGeneralScale2025
scope Catalonia_scale_2025_minimum_175000_above_Oracle_44:
  definition computation equals
    output of Catalonia_scale_2025.CataloniaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $175000.01
    }
  assertion (computation.base_scale_tax = $55540.00)
  assertion (computation.minimum_scale_tax = $36415.00)
  assertion (computation.regional_general_gross_tax = $19125.00)
```
