> Using Andalucia_scale_2025

Blind Oracle: los resultados se calcularon desde la escala autonómica publicada para el ejercicio 2025.

```catala
#[test]
# Punto de frontera 0.
declaration scope Andalucia_scale_2025_base_zero_Oracle_1:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_zero_Oracle_1:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $0.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $0.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $0.00)
```

```catala
#[test]
# Umbral u = $13000.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_base_13000_below_Oracle_2:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_13000_below_Oracle_2:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $12999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1235.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1235.00)
```

```catala
#[test]
# Umbral u = $13000.00; punto u.
declaration scope Andalucia_scale_2025_base_13000_at_Oracle_3:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_13000_at_Oracle_3:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $13000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1235.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1235.00)
```

```catala
#[test]
# Umbral u = $13000.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_base_13000_above_Oracle_4:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_13000_above_Oracle_4:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $13000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $1235.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $1235.00)
```

```catala
#[test]
# Umbral u = $21100.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_base_21100_below_Oracle_5:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_21100_below_Oracle_5:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $21099.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2207.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2207.00)
```

```catala
#[test]
# Umbral u = $21100.00; punto u.
declaration scope Andalucia_scale_2025_base_21100_at_Oracle_6:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_21100_at_Oracle_6:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $21100.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2207.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2207.00)
```

```catala
#[test]
# Umbral u = $21100.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_base_21100_above_Oracle_7:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_21100_above_Oracle_7:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $21100.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $2207.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $2207.00)
```

```catala
#[test]
# Umbral u = $35200.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_base_35200_below_Oracle_8:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_35200_below_Oracle_8:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $35199.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $4322.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $4322.00)
```

```catala
#[test]
# Umbral u = $35200.00; punto u.
declaration scope Andalucia_scale_2025_base_35200_at_Oracle_9:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_35200_at_Oracle_9:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $35200.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $4322.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $4322.00)
```

```catala
#[test]
# Umbral u = $35200.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_base_35200_above_Oracle_10:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_35200_above_Oracle_10:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $35200.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $4322.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $4322.00)
```

```catala
#[test]
# Umbral u = $60000.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_base_60000_below_Oracle_11:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_60000_below_Oracle_11:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $59999.99
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $8910.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $8910.00)
```

```catala
#[test]
# Umbral u = $60000.00; punto u.
declaration scope Andalucia_scale_2025_base_60000_at_Oracle_12:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_60000_at_Oracle_12:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $60000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $8910.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $8910.00)
```

```catala
#[test]
# Umbral u = $60000.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_base_60000_above_Oracle_13:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_base_60000_above_Oracle_13:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $60000.01
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $8910.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $8910.00)
```

```catala
#[test]
# Punto de frontera 0.
declaration scope Andalucia_scale_2025_minimum_zero_Oracle_14:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_zero_Oracle_14:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $0.00
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $0.00)
  assertion (computation.regional_general_gross_tax = $51660.00)
```

```catala
#[test]
# Umbral u = $13000.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_minimum_13000_below_Oracle_15:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_13000_below_Oracle_15:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $12999.99
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $1235.00)
  assertion (computation.regional_general_gross_tax = $50425.00)
```

```catala
#[test]
# Umbral u = $13000.00; punto u.
declaration scope Andalucia_scale_2025_minimum_13000_at_Oracle_16:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_13000_at_Oracle_16:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $13000.00
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $1235.00)
  assertion (computation.regional_general_gross_tax = $50425.00)
```

```catala
#[test]
# Umbral u = $13000.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_minimum_13000_above_Oracle_17:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_13000_above_Oracle_17:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $13000.01
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $1235.00)
  assertion (computation.regional_general_gross_tax = $50425.00)
```

```catala
#[test]
# Umbral u = $21100.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_minimum_21100_below_Oracle_18:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_21100_below_Oracle_18:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $21099.99
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $2207.00)
  assertion (computation.regional_general_gross_tax = $49453.00)
```

```catala
#[test]
# Umbral u = $21100.00; punto u.
declaration scope Andalucia_scale_2025_minimum_21100_at_Oracle_19:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_21100_at_Oracle_19:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $21100.00
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $2207.00)
  assertion (computation.regional_general_gross_tax = $49453.00)
```

```catala
#[test]
# Umbral u = $21100.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_minimum_21100_above_Oracle_20:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_21100_above_Oracle_20:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $21100.01
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $2207.00)
  assertion (computation.regional_general_gross_tax = $49453.00)
```

```catala
#[test]
# Umbral u = $35200.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_minimum_35200_below_Oracle_21:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_35200_below_Oracle_21:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $35199.99
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $4322.00)
  assertion (computation.regional_general_gross_tax = $47338.00)
```

```catala
#[test]
# Umbral u = $35200.00; punto u.
declaration scope Andalucia_scale_2025_minimum_35200_at_Oracle_22:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_35200_at_Oracle_22:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $35200.00
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $4322.00)
  assertion (computation.regional_general_gross_tax = $47338.00)
```

```catala
#[test]
# Umbral u = $35200.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_minimum_35200_above_Oracle_23:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_35200_above_Oracle_23:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $35200.01
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $4322.00)
  assertion (computation.regional_general_gross_tax = $47338.00)
```

```catala
#[test]
# Umbral u = $60000.00; punto u - $0.01.
declaration scope Andalucia_scale_2025_minimum_60000_below_Oracle_24:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_60000_below_Oracle_24:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $59999.99
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $8910.00)
  assertion (computation.regional_general_gross_tax = $42750.00)
```

```catala
#[test]
# Umbral u = $60000.00; punto u.
declaration scope Andalucia_scale_2025_minimum_60000_at_Oracle_25:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_60000_at_Oracle_25:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $60000.00
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $8910.00)
  assertion (computation.regional_general_gross_tax = $42750.00)
```

```catala
#[test]
# Umbral u = $60000.00; punto u + $0.01.
declaration scope Andalucia_scale_2025_minimum_60000_above_Oracle_26:
  output computation content Andalucia_scale_2025.AndaluciaGeneralScale2025
scope Andalucia_scale_2025_minimum_60000_above_Oracle_26:
  definition computation equals
    output of Andalucia_scale_2025.AndaluciaGeneralScale2025 with {
      -- general_taxable_base: $250000.00
      -- minimum_in_general_base: $60000.01
    }
  assertion (computation.base_scale_tax = $51660.00)
  assertion (computation.minimum_scale_tax = $8910.00)
  assertion (computation.regional_general_gross_tax = $42750.00)
```
