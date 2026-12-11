> Module BalearicIslands_company_investment_deduction
> Using Fiscal_types

# W2-IB-13 — Deducción por inversión en acciones o participaciones sociales de nuevas entidades o de reciente creación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-13`; artículos: Illes Balears 7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `71328af346ea6c357f12c5f9e7c575d0fc99729922659f166ec62da0ef0cacc7`) al implementar el bloque `catala`.

```catala-metadata
declaration structure BalearicIslandsCompanyInvestment:
  data investment_year content integer
  data invested_amount content money
  data university_or_research_center_participated content boolean
  data deduction_applied_in_prior_years content money

declaration scope BalearicIslandsCompanyInvestmentDeduction:
  # Art. 7.1, párrafo primero: «una deducción del 30 % de las cuantías invertidas durante el
  # ejercicio en la adquisición de acciones, de participaciones sociales o de aportaciones
  # obligatorias o voluntarias efectuadas por los socios como consecuencia de acuerdos de
  # constitución de sociedades o de ampliación de capital», y párrafo cuarto: «Cuando las
  # inversiones se lleven a cabo en sociedades participadas por centros de investigación o
  # universidades la deducción será del 50 % con un importe máximo de 12.000 euros por ejercicio
  # y por contribuyente».
  # La lista llega con una inversión por elemento y el ejercicio del hecho (la deducción se
  # aplica en el ejercicio de la inversión «y en los dos siguientes»), de modo que el scope
  # calcula el importe del año y el llamador arrastra las pendientes.
  input investments content list of BalearicIslandsCompanyInvestment
  input tax_year content integer
  # Art. 7.1, párrafos tercero y quinto: «Esta deducción se aplicará en el ejercicio en que se
  # materialice la inversión y en los dos siguientes con el límite de 6.000 euros anuales» y «La
  # deducción total aplicada no puede exceder de 6.000 euros por contribuyente». El límite de
  # 12.000 euros del párrafo cuarto «no es independiente del límite general de 6.000 euros»:
  # cuando el contribuyente hace las dos clases de inversión, «el límite máximo de deducción
  # será de 12.000 euros» (Manual de la AEAT).
  internal university_participation_present content boolean
  internal annual_cap content decimal
  internal pending_deduction_per_investment content list of decimal
  output company_investment_deduction content money
```
