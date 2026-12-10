> Module Madrid_taxpayer_and_ascendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-02 — Mínimo del contribuyente y mínimo por ascendientes con las cuantías autonómicas (arts. 2 y 2 ter)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-02`; artículos: CCAA_MADRID 2, CCAA_MADRID 2 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `20321f5713070a901bcfea99159297601cd74527cd7a06a168219fef06eaeaeb`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridTaxpayerPersonalAllowance:
  # Art. 2 a) y b): 5.956,65 euros anuales y los aumentos de 1.234,26 euros
  # (más de 65 años) y 1.502,58 euros (más de 75 años).
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope MadridAscendantsAllowance:
  # Art. 2 ter: 1.234,26 euros anuales por ascendiente, con un aumento de
  # 1.502,58 euros cuando es mayor de 75 años.
  input accrual_date content date
  input ascendants content list of Minimo_personal.Ascendant
  internal ascendant_ages content list of integer
  internal amount_per_ascendant content list of decimal
  output regional_ascendants_allowance content money
```
