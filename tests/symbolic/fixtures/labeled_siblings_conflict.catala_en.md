# Fixture del piloto `scripts/verify_symbolic.py`: dos excepciones hermanas de **etiquetas
# distintas** y condiciones solapadas. En Catala 1.3.2 los hermanos de un mismo nodo comparten
# prioridad, así que las dos reglas pueden aplicarse a la vez y el runtime levanta un conflicto
# (`conflict between multiple valid consequences`); aplanar el árbol en una cadena total escondía
# una detrás de la otra. El texto legal no existe: es un módulo sintético de laboratorio.

```catala-metadata
declaration scope Labeled_siblings_conflict:
  input completed_age content integer
  output deduction content money
```

```catala
scope Labeled_siblings_conflict:
  label base_rule
  definition deduction equals $1,000.00

  label over_60_rule
  exception base_rule
  definition deduction under condition completed_age >= 60 consequence equals $2,000.00

  label over_50_rule
  exception base_rule
  definition deduction under condition completed_age >= 50 consequence equals $3,000.00
```
