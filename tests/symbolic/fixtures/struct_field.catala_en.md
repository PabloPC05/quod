# Fixture del piloto `scripts/verify_symbolic.py`: condiciones sobre **campos de una estructura**.
# El tipo de cada campo lo publica `catala json-schema` (no `dcalc`), así que el decisor puede
# decidir `situation.special_category` como un booleano y el testigo se anida en el JSON de
# entrada. La segunda parte cubre el límite: `number of` sigue fuera del fragmento.

```catala-metadata
declaration structure Situation:
  data special_category content boolean
  data months_meeting_requirements content integer

declaration scope Struct_field:
  input situation content Situation
  output deduction content money

declaration scope Struct_field_limit:
  input amounts content list of money
  output deduction content money
```

```catala
scope Struct_field:
  label base_rule
  definition deduction equals $1,000.00

  label special_rule
  exception base_rule
  definition deduction
  under condition situation.special_category and situation.months_meeting_requirements >= 6
  consequence equals $2,000.00

  label full_year_rule
  exception base_rule
  definition deduction
  under condition situation.months_meeting_requirements >= 12
  consequence equals $3,000.00

scope Struct_field_limit:
  label base_rule
  definition deduction equals $1,000.00

  label sums_rule
  exception base_rule
  definition deduction
  under condition (number of amounts) >= 1
  consequence equals $2,000.00
```
