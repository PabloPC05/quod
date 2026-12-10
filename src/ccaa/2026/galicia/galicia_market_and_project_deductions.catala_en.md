> Module Galicia_market_and_project_deductions

# W2-GA-08 — Deducción por inversión en el mercado alternativo bolsista y en proyectos de especial interés

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-08`; artículos: Galicia 5.Once, Galicia 5.Veintiuno). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `4319ea307b11ff4189cd0989349548d6c5eba2ca6284c6ab39df29043294b859`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaExpansionMarketInvestmentDeduction:
  # Art. 5.Once.1: «con un límite de 4.000 euros, el 15 % de las cantidades invertidas
  # durante el ejercicio en la adquisición de acciones [...] del mercado alternativo
  # bolsista».
  input investment_deduction_base content money
  # Art. 5.Once.2: requisitos de las letras a) a d) (participación máxima del 10 %,
  # mantenimiento de tres años, domicilio en Galicia y escritura pública).
  input requirements_met content boolean
  internal coefficient content decimal
  internal total_deduction content money
  # Art. 5.Once.1, párrafo segundo: la deducción total «se prorrateará por partes iguales
  # en el ejercicio en que se realice la inversión y en los tres ejercicios siguientes».
  internal instalment_share content decimal
  output expansion_market_investment_deduction content money

declaration scope GaliciaSpecialInterestProjectInvestmentDeduction:
  # Art. 5.Veintiuno: «el 20 % de las cantidades invertidas [...] sobre una base máxima de
  # 10.000 euros para cada entidad».
  input investment_deduction_base content money
  # Art. 5.Veintiuno: proyecto declarado de especial interés público, social o económico
  # (arts. 17 y 20 de la Ley 2/2024) y objeto social exclusivo de la entidad.
  input requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output special_interest_project_investment_deduction content money
```
