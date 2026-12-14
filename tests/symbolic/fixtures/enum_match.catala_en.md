# Fixture del piloto `scripts/verify_symbolic.py`: condiciones con `match` sobre una **enumeración
# cerrada**, con una rama con condición propia. El compilador ya comprobó que el match es
# exhaustivo, así que `⋁ (x = Ci ∧ condi)` es exactamente la condición y el piloto puede decidirla.

```catala-metadata
declaration enumeration Level:
  -- None
  -- AtLeast65
  -- AtLeast33

declaration scope Enum_match:
  input level content Level
  input completed_age content integer
  output deduction content money

declaration scope Enum_match_optional:
  input maybe_amount content optional of money
  output deduction content money
```

```catala
scope Enum_match:
  label base_rule
  definition deduction equals $1,000.00

  label senior_or_young_rule
  exception base_rule
  definition deduction
  under condition (match level with pattern -- None: false -- AtLeast65: true -- AtLeast33: completed_age >= 33)
  consequence equals $2,000.00

  label over_60_rule
  exception base_rule
  definition deduction under condition completed_age >= 60 consequence equals $3,000.00

scope Enum_match_optional:
  label base_rule
  definition deduction equals $1,000.00

  label maybe_rule
  exception base_rule
  definition deduction
  under condition (match maybe_amount with pattern -- Absent: false -- Present content amount: amount > $0.00)
  consequence equals $2,000.00
```
