# Fixture del piloto `scripts/verify_symbolic.py`: dos formas de regla inalcanzable. En
# `dead_rule` la regla base queda tapada por una excepción incondicional; en `impossible_rule`
# la condición de la excepción es insatisfacible.

```catala-metadata
declaration scope Shadowed:
  output deduction content money

declaration scope Impossible:
  input completed_age content integer
  output deduction content money
```

```catala
scope Shadowed:
  label base
  definition deduction equals $1,000.00
  label always
  exception base
  definition deduction equals $2,000.00

scope Impossible:
  label base
  definition deduction equals $1,000.00
  exception base
  definition deduction
  under condition completed_age > 100 and completed_age < 50
  consequence equals $2,000.00
```
