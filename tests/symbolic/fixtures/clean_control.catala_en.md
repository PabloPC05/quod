# Fixture del piloto `scripts/verify_symbolic.py`: control negativo. Las dos excepciones
# hermanas son disjuntas por construcción (`completed_age >= 65` frente a
# `completed_age < 65`), la base es incondicional y ninguna regla queda tapada: el piloto no
# debe inventar ningún hallazgo.

```catala-metadata
declaration enumeration Level:
  -- None
  -- AtLeast65

declaration scope Disjoint_siblings:
  input completed_age content integer
  input disability_level content Level
  output deduction content money
```

```catala
scope Disjoint_siblings:
  label base
  definition deduction equals $1,000.00
  exception base
  definition deduction under condition completed_age >= 65 consequence equals $2,000.00
  exception base
  definition deduction
  under condition disability_level = AtLeast65 and completed_age < 65
  consequence equals $3,000.00
```
