> Module Cantabria_investment_deductions
> Using Fiscal_types

# W2-CB-12 — Deducción por inversión en acciones de nuevas entidades y deducciones por inversiones o donaciones a entidades de la Economía Social (arts. 2.6 y 2.12)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-12`; artículos: Cantabria 2.6, Cantabria 2.12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `043606a609196c10d3905c4742ff51d1298ab33f94117bdf1361a0361f571c17`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaNewCompanyInvestmentDeduction:
  # Art. 2.6.1: «Los contribuyentes podrán aplicar una deducción del 15% de las cantidades
  # invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como
  # consecuencia de acuerdos de constitución de sociedades o de ampliación de capital».
  input company_share_investment_amount content money
  # Art. 2.6.2: «El límite de deducción aplicable será de 1.000 euros anuales». El Manual 2025
  # precisa que el límite es «tanto en tributación individual como en conjunta».
  internal deduction_before_cap content decimal
  output new_company_investment_deduction content money

declaration scope CantabriaSocialEconomyDeduction:
  # Art. 2.12, letras a), b) y c): «El 20 por 100 de las cantidades invertidas durante el ejercicio
  # en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de
  # la Economía Social», «El 50 % de las cantidades donadas, con carácter irrevocable, a entidades
  # que formen parte de la Economía social para el desarrollo de actividades económicas» y «El 25 %
  # de las cantidades donadas [...] para la realización de actividades de fomento y difusión de la
  # Economía social».
  input partnership_contributions content money
  input donations_for_economic_activity content money
  input donations_for_promotion_and_dissemination content money
  # Art. 2.12.2: «El importe máximo de los tres supuestos contemplados de esta deducción es de
  # 3.000 euros, tanto en tributación individual como en tributación conjunta, y sin que ninguna
  # cantidad pueda ser objeto de deducción simultáneamente en dos o más de las modalidades».
  internal deduction_before_cap content decimal
  output social_economy_deduction content money
```
