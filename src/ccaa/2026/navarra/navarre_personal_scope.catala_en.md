> Module Navarre_personal_scope
> Using Fiscal_types

# W2-NA-04 — Ámbito de aplicación, sujetos pasivos y atribución de rentas (arts. 4, 10 y 11)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-04`; artículos: CCAA_NAVARRA 4, CCAA_NAVARRA 10, CCAA_NAVARRA 11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `00376c969b9579818c3b6c45da62be93f1e2fafc6189df2d6bb9e37763e05ec2`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreResidenceCheck:
  # Art. 4: la ley se aplica a quien tenga su residencia habitual en Navarra (art. 9 del
  # Convenio Económico). El territorio NO es una entrada más de cada scope del fragmento:
  # solo esta regla de residencia lo recibe, y como constructor de `ForalTerritory`.
  input taxpayer_foral_territory content Fiscal_types.ForalTerritory
  output navarra_regime_applies content boolean

declaration scope NavarreTaxpayerStatus:
  # Art. 10: los nacionales españoles que acrediten su nueva residencia en un paraíso
  # fiscal siguen siendo sujetos pasivos en el período del cambio y en los cuatro
  # períodos impositivos siguientes.
  input spanish_nationality content boolean
  input new_residence_in_tax_haven content boolean
  input years_since_residence_change content integer
  output is_taxpayer content boolean

declaration scope NavarreIncomeAttribution:
  # Art. 11: las rentas de las entidades del art. 25 de la Ley Foral 13/2000 se atribuyen a
  # socios, herederos, comuneros o partícipes.
  input entity_income content money
  input participation_share content decimal
  output attributed_income content money
```
