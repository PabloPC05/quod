# Fixture del piloto `scripts/verify_symbolic.py`: control negativo de hermanos con etiquetas
# distintas y condiciones disjuntas. El árbol tiene dos nodos en la profundidad 1 (prioridad
# compartida) cuyas condiciones no se solapan ni cubren todo el dominio —la base sigue siendo
# alcanzable—, así que el piloto no debe inventar ningún hallazgo.

```catala-metadata
declaration enumeration Level:
  -- None
  -- AtLeast65

declaration scope Labeled_siblings_disjoint:
  input completed_age content integer
  input disability_level content Level
  output deduction content money
```

```catala
scope Labeled_siblings_disjoint:
  label base_rule
  definition deduction equals $1,000.00

  label adult_rule
  exception base_rule
  definition deduction under condition completed_age >= 18 consequence equals $2,000.00

  label minor_disabled_rule
  exception base_rule
  definition deduction
  under condition disability_level = AtLeast65 and completed_age < 18
  consequence equals $3,000.00
```
