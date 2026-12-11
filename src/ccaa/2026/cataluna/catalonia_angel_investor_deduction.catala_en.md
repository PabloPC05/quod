> Module Catalonia_angel_investor_deduction
> Using Fiscal_types

# W2-CT-10 — Deducción por inversión de un ángel inversor en entidades nuevas o de creación reciente (art. 612-9)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-10`; artículos: Cataluña 612-9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `19379d1ca351ff9199544c03ea0e4dc6e742d8cf7925137ae727b8051a94c5d9`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaAngelInvestorDeduction:
  # Art. 612-9.1 del Decreto Legislativo 1/2024: 40 % de las cantidades invertidas en la
  # adquisición de acciones o participaciones sociales como consecuencia de acuerdos de
  # constitución o de ampliación de capital, con un importe máximo de 12.000 euros que se
  # aplica a cada persona contribuyente también en declaración conjunta. Art. 612-9.4: 50 %
  # con un límite de 12.000 euros si la sociedad está creada o participada por universidades
  # o centros de investigación.
  input investment_amount content money
  input university_or_research_created_or_participated_company content boolean
  internal applicable_percentage content decimal
  internal deduction_before_cap content decimal
  internal maximum_amount content money
  output angel_investor_deduction content money
```
