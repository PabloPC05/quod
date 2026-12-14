# Fixture del piloto `scripts/verify_symbolic.py`: condición fuera del fragmento decidible. La
# condición recorre una lista con `exists … among …`, que el decisor no sabe razonar; el piloto
# debe decirlo (`unknown`) y no inventar ni un conflicto ni un hueco.

```catala-metadata
declaration scope List_condition:
  input amounts content list of money
  output deduction content money
```

```catala
scope List_condition:
  label base
  definition deduction equals $0
  exception base
  definition deduction
  under condition exists amount among amounts such that amount > $0
  consequence equals $1,000.00
```
