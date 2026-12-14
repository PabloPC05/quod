# Fixture del piloto `scripts/verify_symbolic.py`: un módulo con dos `scope` y una variable interna
# declarada y nunca definida en el primero. El aviso del compilador nombra su `scope`, así que
# analizar el segundo no debe publicarlo: el barrido lo contaba una vez por cada `scope` del
# fichero.

```catala-metadata
declaration scope Undefined_here:
  input completed_age content integer
  internal never_defined content boolean
  output deduction content money

declaration scope Defined_there:
  input completed_age content integer
  output deduction content money
```

```catala
scope Undefined_here:
  definition deduction equals $1,000.00

scope Defined_there:
  label base_rule
  definition deduction equals $1,000.00
  label adult_rule
  exception base_rule
  definition deduction under condition completed_age >= 18 consequence equals $2,000.00
```
