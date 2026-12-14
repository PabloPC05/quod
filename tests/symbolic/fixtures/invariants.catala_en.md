# Fixture del piloto `scripts/verify_symbolic.py`: invariantes sobre las salidas. `Flored` no
# puede ser negativo (suelo en cero); `Unflored` sí, y el piloto debe encontrar el contraejemplo
# ejecutándolo en el runtime.

```catala-metadata
declaration scope Flored:
  input taxable_base content money
  input exemption_applies content boolean
  output total content money

declaration scope Unflored:
  input taxable_base content money
  output total content money
```

```catala
scope Flored:
  label base
  definition total equals Money.max of $0, (taxable_base)
  exception base
  definition total under condition exemption_applies consequence equals $0

scope Unflored:
  label base
  definition total equals $1,000.00
  exception base
  definition total under condition taxable_base < $0 consequence equals taxable_base
```
