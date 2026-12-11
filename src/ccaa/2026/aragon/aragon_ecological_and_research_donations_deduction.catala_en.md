> Module Aragon_ecological_and_research_donations_deduction
> Using Fiscal_types

# W2-AR-05 — Deducción por donaciones con finalidad ecológica y en investigación y desarrollo científico y técnico

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-05`; artículos: Aragón 110-6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `41166e2115efb77a4c6b87049580a504e7b0f4cfc164055c44a74021b47fc801`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonEcologicalAndResearchDonationsDeduction:
  # Art. 110-6: donaciones dinerarias puras y simples a las entidades de las letras a) y b), ya
  # calificadas por el llamador (fin exclusivo o principal de defensa del medio ambiente o de
  # investigación y desarrollo científico y técnico e inscripción en los registros aragoneses).
  input donations_to_eligible_entities content money
  # Art. 110-6: «hasta el límite del 10 por 100 de dicha cuota»; la cuota es la íntegra
  # autonómica total (art. 73 LIRPF, casilla [0546] del Manual).
  input regional_gross_tax content money
  internal coefficient content decimal
  internal maximum_deduction content money
  internal donation_deduction content money
  output ecological_and_research_donations_deduction content money
```
