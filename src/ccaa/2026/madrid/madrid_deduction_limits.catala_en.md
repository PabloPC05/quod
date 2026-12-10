> Module Madrid_deduction_limits
> Using Fiscal_types

# W2-M-17 — Límites y requisitos formales aplicables a determinadas deducciones (art. 18)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-17`; artículos: CCAA_MADRID 18). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MadridDeductionsIncomeLimits:
  # Art. 18.1: base imponible del contribuyente (general más ahorro) y suma de
  # las bases imponibles de todos los miembros de la unidad familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input family_unit_tax_bases_sum content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 18.2: base imponible del contribuyente y del resto de miembros de su
  # unidad familiar, frente a 30.930 euros por miembro.
  input family_unit_members content integer
  # Art. 18.3: base liquidable general más la del ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  output articles_6_7_8_income_limit_met content boolean
  output article_4_income_limit_met content boolean
  output family_unit_income_limit_met content boolean
  output articles_10_to_13_bis_income_limit_met content boolean
  output donations_base_limit content money
```
