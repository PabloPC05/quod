# Fixture del piloto `scripts/verify_symbolic.py`: hueco de definición. La única regla está
# condicionada, así que existe un abanico de entradas en el que la variable no vale nada.

```catala-metadata
declaration scope Conditional_only:
  input completed_age content integer
  output deduction content money
```

```catala
scope Conditional_only:
  definition deduction under condition completed_age >= 65 consequence equals $1,000.00
```
