> Module Madrid_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-03 — Mínimo por descendientes con las cuantías autonómicas (art. 2 bis)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-03`; artículos: CCAA_MADRID 2 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `9028c985c3aa503e73333ce0846ae333475f99abde81af59286546cb75b48f4f`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridDescendantsAllowance:
  # Art. 2 bis: 2.575,85 euros por el primero, 2.897,83 por el segundo, 4.400
  # por el tercero y 4.950 por el cuarto y siguientes, con un aumento de
  # 3.005,16 euros cuando el descendiente es menor de tres años.
  input accrual_date content date
  input descendants content list of Minimo_personal.Descendant
  descendants_generating_allowance scope Minimo_personal.AllowanceGeneratingDescendants
  internal entitled_descendants content list of Minimo_personal.Descendant
  internal amount_per_descendant content list of decimal
  output regional_descendants_allowance content money
```
