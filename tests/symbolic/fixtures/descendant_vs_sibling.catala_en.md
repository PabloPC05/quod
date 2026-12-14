# Fixture del piloto `scripts/verify_symbolic.py`: un descendiente (`senior_disabled_rule`) que
# **choca** con la hermana de su padre (`minor_rule`). La condición del padre (`adult_rule`) es
# disjunta de la de la hermana, así que ninguna hermana choca entre sí: el único choque posible
# cruza dos ramas de profundidad distinta y solo existe porque la condición del descendiente se
# evalúa por su cuenta (no exige la del padre). El agrupado por profundidad veía el nivel 2 por
# encima del nivel 1 y no podía verlo. Texto legal inexistente: módulo sintético de laboratorio.

```catala-metadata
declaration enumeration Level:
  -- None
  -- AtLeast65

declaration scope Descendant_vs_sibling:
  input completed_age content integer
  input disability_level content Level
  output deduction content money
```

```catala
scope Descendant_vs_sibling:
  label base_rule
  definition deduction equals $1,000.00

  label adult_rule
  exception base_rule
  definition deduction under condition completed_age >= 18 consequence equals $2,000.00

  label senior_disabled_rule
  exception adult_rule
  definition deduction under condition disability_level = AtLeast65 consequence equals $4,000.00

  label minor_rule
  exception base_rule
  definition deduction under condition completed_age < 18 consequence equals $3,000.00
```
