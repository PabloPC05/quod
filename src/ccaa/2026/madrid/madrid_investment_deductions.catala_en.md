> Module Madrid_investment_deductions

# W2-M-15 — Deducciones por inversión en nuevas entidades, en entidades del Mercado Alternativo Bursátil y por inversiones de nuevos contribuyentes procedentes del extranjero (arts. 15, 17 y 17 bis)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-15`; artículos: CCAA_MADRID 15, CCAA_MADRID 17, CCAA_MADRID 17 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `79518c5ac9c455c9e40a5eb330f4a2eabb217762a3d412b8ff3635ae10e82615`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration structure MadridEntityInvestment:
  data investment_amount content money
  data university_or_research_entity content boolean
  data requirements_met content boolean

declaration scope MadridNewEntityInvestmentDeduction:
  # Art. 15: 40 % de las cantidades invertidas (50 % cuando la sociedad la
  # crean o participan universidades o centros de investigación), con los
  # límites de 9.279 euros y 12.372,00 euros anuales.
  input investments content list of MadridEntityInvestment
  internal amount_per_investment content list of decimal
  output new_entity_investment_deduction content money

declaration scope MadridMabInvestmentDeduction:
  # Art. 17: 20 % de las cantidades invertidas, con un máximo de 10.310 euros.
  input investment_amount content money
  input requirements_met content boolean
  internal deduction_amount content decimal
  output mab_investment_deduction content money

declaration scope MadridNewResidentInvestmentDeduction:
  # Art. 17 bis: 20 % del valor de adquisición de los elementos patrimoniales;
  # el precepto no fija máximo y el art. 17 bis.5 la declara incompatible con
  # las deducciones de los arts. 15 y 17 para las mismas inversiones.
  input acquisition_value content money
  input requirements_met content boolean
  input articles_15_and_17_deductions_applied content boolean
  internal deduction_amount content decimal
  output new_resident_investment_deduction content money
```
