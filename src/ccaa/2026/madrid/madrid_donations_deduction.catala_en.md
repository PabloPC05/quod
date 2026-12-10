> Module Madrid_donations_deduction

# W2-M-16 — Deducción por donativos a fundaciones y clubes deportivos (art. 9)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-16`; artículos: CCAA_MADRID 9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MadridDonationsDeduction:
  # Art. 9.1 y 9.2: 15 % de las cantidades donadas a fundaciones y a clubes
  # deportivos elementales y básicos, con el límite de base del art. 18.3
  # (10 % de la base liquidable, general más ahorro).
  input donations_to_foundations content money
  input donations_to_sports_clubs content money
  input donations_base_limit content money
  internal donations_base content decimal
  internal deduction_amount content decimal
  output donations_deduction content money
```
