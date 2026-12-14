# Fixture del piloto `scripts/verify_symbolic.py`: un nodo con descendencia **debajo de una de las
# ramas**. La regla del descendiente (`age >= 65`) sólo puede aplicarse cuando la rama de su padre
# ya está activa, así que no puede tapar a la hermana del padre (`disability_level = AtLeast65 and
# age < 65`, disjunta de la condición del padre). Un recorrido en post-orden coloca al descendiente
# por encima de las dos ramas y ahí inventa reglas inalcanzables y huecos que no existen: el runtime
# devuelve siempre un valor en este módulo.

```catala-metadata
declaration enumeration Level:
  -- None
  -- AtLeast65

declaration scope Branch_with_descendant:
  input completed_age content integer
  input disability_level content Level
  output deduction content money
```

```catala
scope Branch_with_descendant:
  label base_rule
  definition deduction equals $1,000.00

  label adult_rule
  exception base_rule
  definition deduction under condition completed_age >= 18 consequence equals $2,000.00

  label senior_rule
  exception adult_rule
  definition deduction under condition completed_age >= 65 consequence equals $4,000.00

  label minor_disabled_rule
  exception base_rule
  definition deduction
  under condition disability_level = AtLeast65 and completed_age < 18
  consequence equals $3,000.00
```
