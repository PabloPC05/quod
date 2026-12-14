# Fixture del piloto `scripts/verify_symbolic.py`: conflicto alcanzable entre dos excepciones
# hermanas de la misma etiqueta. El texto legal no existe: es un módulo sintético de laboratorio.

```catala-metadata
declaration enumeration Level:
  -- None
  -- AtLeast65

declaration scope Disability_deduction:
  input completed_age content integer
  input disability_level content Level
  output deduction content money
```

```catala
scope Disability_deduction:
  label base
  definition deduction equals $1,000.00
  exception base
  definition deduction under condition completed_age >= 65 consequence equals $2,000.00
  exception base
  definition deduction under condition disability_level = AtLeast65 consequence equals $3,000.00
```
