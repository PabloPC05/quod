> Module Canarias_company_investment_deduction
> Using Fiscal_types

# W2-CA-15 — Deducción por inversión en acciones y participaciones sociales de nuevas entidades o de reciente creación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-15`; artículos: Canarias 9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `aa7eab1f3086b36bb91af7d9caae134fe00fd8649b4c721fe2f1a34d68f7fb87`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasCompanyInvestmentDeduction:
  # Art. 9.1 y 9.2: el 20 % de las cantidades invertidas en la constitución o ampliación de
  # capital de sociedades anónimas y de responsabilidad limitada, con el límite de 4.000
  # euros anuales.
  input general_investment_amount content money
  # Art. 9.4: el 30 %, con un límite de 6.000 euros, en sociedades creadas o participadas por
  # universidades o centros de investigación.
  input university_or_research_company_investment_amount content money
  # Art. 9.5: el mismo porcentaje y límite del apartado 4 para sociedades anónimas laborales,
  # sociedades de responsabilidad limitada laborales y sociedades cooperativas.
  input labour_company_or_cooperative_investment_amount content money
  internal general_investment_deduction content decimal
  internal university_investment_deduction content decimal
  internal labour_investment_deduction content decimal
  output company_investment_deduction content money
```
