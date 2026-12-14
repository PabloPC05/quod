# Fixture del piloto `scripts/verify_symbolic.py`: cadena de umbrales en `decimal`, como la escala
# de `ResidentialLeaseReduction` (arts. 23.2.a.3 LIRPF). Cada regla vive en su banda: ninguna es
# inalcanzable y no hay conflicto. Es la regresión de un defecto del decisor: con extremos
# estrictos en un dominio denso, el representante era el propio extremo, no cumplía sus átomos y
# el piloto publicaba `UNREACHABLE`/`DEAD_LEVEL` falsos sobre reglas que el runtime sí aplica.

```catala-metadata
declaration scope Decimal_chain:
  input initial_rent_variation_rate content decimal
  output rate_applied content decimal
```

```catala
scope Decimal_chain:
  label over_20_percent
  definition rate_applied equals initial_rent_variation_rate

  label up_to_20_percent
  exception over_20_percent
  definition rate_applied
  under condition initial_rent_variation_rate <= 0.2
  consequence equals 0.2

  label up_to_15_percent
  exception up_to_20_percent
  definition rate_applied
  under condition initial_rent_variation_rate <= 0.15
  consequence equals 0.15

  label up_to_10_percent
  exception up_to_15_percent
  definition rate_applied
  under condition initial_rent_variation_rate <= 0.1
  consequence equals 0.1
```
