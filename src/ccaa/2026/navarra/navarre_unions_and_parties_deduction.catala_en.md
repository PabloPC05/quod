> Module Navarre_unions_and_parties_deduction

# W2-NA-29 — Deducción por cuotas sindicales y por aportaciones a partidos políticos (arts. 62.6 y 62.8)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-29`; artículos: CCAA_NAVARRA 62.6, CCAA_NAVARRA 62.8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ade289ea806e70dacfe8b2558f62689e444ce3e06a0cb2764e550f1db07f02f0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreUnionAndPartyDeduction:
  # Art. 62.6: 15 por 100 de las cuotas sindicales, con una base máxima de 600 euros anuales.
  input union_dues content money
  input dues_declared_by_the_organization content boolean
  # Art. 62.8: 15 por 100 de las cuotas y aportaciones a partidos, con la misma base máxima.
  input political_party_contributions content money
  input contributions_declared_by_the_party content boolean
  internal union_base content decimal
  internal party_base content decimal
  output union_dues_deduction content money
  output political_party_deduction content money
```
