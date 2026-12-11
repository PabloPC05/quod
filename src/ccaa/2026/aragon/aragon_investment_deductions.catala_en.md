> Module Aragon_investment_deductions
> Using Fiscal_types

# W2-AR-07 — Deducciones por inversión en el segmento de empresas en expansión del MAB, en entidades nuevas y en entidades de la economía social

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-07`; artículos: Aragón 110-8, Aragón 110-9, Aragón 110-19). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `86c19c330377e3845abd9e7e8cba23f528ba8c89d4dae8174c90ba16026a33b5`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonMABExpansionInvestmentDeduction:
  # Art. 110-8.1: 20 % de las cantidades invertidas en la suscripción de acciones por ampliación
  # de capital en el segmento de empresas en expansión del Mercado Alternativo Bursátil, con un
  # máximo de 10.000 euros. Los requisitos del apartado 2 los acredita el llamador.
  input investment_in_mab_expansion_segment content money
  internal coefficient content decimal
  internal maximum_deduction content money
  output mab_expansion_investment_deduction content money

declaration scope AragonNewCompanyInvestmentDeduction:
  # Art. 110-9.2: la deducción solo procede sobre la cuantía invertida que supere la base máxima
  # del art. 68.1 LIRPF (100.000 euros anuales), que el llamador entrega ya calculada y, en su
  # caso, depurada por la regla de reinversión del apartado 3. Máximo de 4.000 euros.
  input investment_exceeding_state_maximum_base content money
  internal coefficient content decimal
  internal maximum_deduction content money
  output new_company_investment_deduction content money

declaration scope AragonSocialEconomyInvestmentDeduction:
  # Art. 110-19.1: 20 % de las aportaciones realizadas con la finalidad de ser socio de
  # entidades de la economía social del apartado 2, con un máximo de 4.000 euros.
  input social_economy_contributions content money
  internal coefficient content decimal
  internal maximum_deduction content money
  output social_economy_investment_deduction content money
```
