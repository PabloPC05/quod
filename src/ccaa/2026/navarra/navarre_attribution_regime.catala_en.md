> Module Navarre_attribution_regime

# W2-NA-21 — Entidades en régimen de atribución de rentas (arts. 47, 48 y 49)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-21`; artículos: CCAA_NAVARRA 47, CCAA_NAVARRA 48, CCAA_NAVARRA 49). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c65e8f2f71725caad23a60145f6b1c0e8c63e63b8b6ea1c74c66d50d668f5992`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreAttributionRegime:
  # Art. 47: entidades en régimen de atribución, incluidas las constituidas en el extranjero.
  input entity_is_income_attribution_regime content boolean
  # Art. 48: la renta atribuida conserva la naturaleza de su fuente.
  input attributed_income_amount content money
  # Art. 49.1.3.ª: las rentas negativas que excedan de las positivas del mismo país y fuente
  # no se computan y el exceso se computa en los cuatro años siguientes.
  input positive_income_by_country_and_source content money
  input negative_income_by_country_and_source content money
  input carryforward_negative_income content money
  # Art. 49.2: reparto por partes iguales a falta de pactos fehacientes.
  input members_count content integer
  internal equal_share content decimal
  internal attributable_amount content decimal
  output attributable_income_per_member content money
  output pending_negative_income content money
```
