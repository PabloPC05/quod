# Fixture del piloto `scripts/verify_symbolic.py`: dos **raíces independientes** (ninguna es
# excepción de la otra). En Catala 1.3.2 no hay una prioridad común que las ordene: son
# incomparables, así que con las dos condiciones ciertas el runtime levanta un conflicto y con una
# sola devuelve su valor. Antes se declaraban «unknown» sin ejecutar nada; ahora se comprueba.

```catala-metadata
declaration scope Multiple_roots:
  input completed_age content integer
  output deduction content money
```

```catala
scope Multiple_roots:
  label contributory_rule
  definition deduction under condition completed_age >= 18 consequence equals $1,000.00

  label pensioner_rule
  definition deduction under condition completed_age >= 60 consequence equals $2,000.00
```
