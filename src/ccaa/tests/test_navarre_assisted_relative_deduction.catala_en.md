> Using Navarre_assisted_relative_deduction

# Tests de frontera — W2-NA-36

La cuantía anual fija es 550 euros por familiar. Estos casos cubren el requisito de renta frente al IPREM, la exclusión por mínimo familiar, el prorrateo en `decimal` y `negative_money`.

```catala
#[test]
declaration scope Test_W2NA36_Cuantia_Anual:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_W2NA36_Cuantia_Anual:
  definition result.relative_considered_assisted equals true
  definition result.relative_income equals $20,000.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $550.00
```

```catala
#[test]
declaration scope Test_W2NA36_Prorrateo:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_W2NA36_Prorrateo:
  definition result.relative_considered_assisted equals true
  definition result.relative_income equals $20,000.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 0.5
  assertion result.assisted_relative_deduction = $275.00
```

```catala
#[test]
declaration scope Test_W2NA36_IPREM_Igual:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_W2NA36_IPREM_Igual:
  definition result.relative_considered_assisted equals true
  definition result.relative_income equals $10,000.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA36_Minimo_Incompatible:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_W2NA36_Minimo_Incompatible:
  definition result.relative_considered_assisted equals true
  definition result.relative_income equals $20,000.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals true
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA36_No_Asistido:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_W2NA36_No_Asistido:
  definition result.relative_considered_assisted equals false
  definition result.relative_income equals $20,000.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA36_Dinero_Negativo:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_W2NA36_Dinero_Negativo:
  definition result.relative_considered_assisted equals true
  definition result.relative_income equals -$1.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $0.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
