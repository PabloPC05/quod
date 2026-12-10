> Module Galicia_donations_and_agrarian_deductions

# W2-GA-09 — Deducción por donaciones para investigación e innovación y por inversión en empresas agrarias

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-09`; artículos: Galicia 5.Doce, Galicia 5.Quince). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `1d9c72f9f73ca148f292fbf8ef2a95ac8fe170d972af20eae2199d7300803b0c`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaResearchDonationsDeduction:
  # Art. 5.Doce.1: «el 25 %, hasta el límite del 10 % de dicha cuota, de los donativos
  # monetarios» a centros de investigación y entidades asimiladas.
  input donation_deduction_base content money
  # Art. 5.Doce.1: «dicha cuota» es la cuota íntegra autonómica (art. 73 LIRPF).
  input regional_gross_tax content money
  internal coefficient content decimal
  internal donation_limit content money
  output research_donations_deduction content money

declaration scope GaliciaAgrarianCompanyInvestmentDeduction:
  # Art. 5.Quince.1: «con un límite conjunto de 20.000 euros, el 20 % de las cantidades o,
  # en caso de aportaciones no dinerarias, del valor de los bienes».
  input investment_deduction_base content money
  # Art. 5.Quince.2: requisitos de las letras a) a c) (escritura pública, mantenimiento de
  # cinco años y ausencia de funciones ejecutivas).
  input requirements_met content boolean
  internal coefficient content decimal
  # Incompatible con los números nueve, diez y once de este artículo: se calcula y el
  # llamador decide cuál aplica.
  output agrarian_company_investment_deduction content money
```
