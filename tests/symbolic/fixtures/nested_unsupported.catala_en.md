# Fixture del piloto `scripts/verify_symbolic.py`: condición **mixta**, con la parte fuera del
# fragmento anidada detrás de un `and`. La raíz de la fórmula es `and`, así que mirar solo el nodo de
# arriba daba la condición por traducida y el límite se perdía en silencio: ni `unsupported` ni
# ninguna mención en el informe. Es la regresión de `NetRealEstateIncome` (relación de tres
# variables) y `MadridLowIncomeLargeFamilyDeduction` (suma de dos variables) del barrido.

```catala-metadata
declaration scope Nested_unknown:
  input flag content boolean
  input first_base content money
  input second_base content money
  output deduction content money
```

```catala
scope Nested_unknown:
  label base
  definition deduction equals $0

  label conditional
  exception base
  definition deduction
  under condition flag and first_base + second_base <= $24,744.00
  consequence equals $1,000.00
```
