> Module Madrid_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-03 — Mínimo por descendientes con las cuantías autonómicas (art. 2 bis)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-03`; artículos: CCAA_MADRID 2 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder pega la
`catala-metadata` congelada **completa y sin cambios** (huella `8c87516331f58d5097bb2e2f63086bc5ee4932a256167a92f7dda658975ea025`) al escribir
el bloque `catala` que alimenta esos sub-scopes. La interfaz pública (`input`/`output`) ya está
expuesta para que el Oracle pueda escribir sus tests en paralelo.

```catala-metadata
declaration scope MadridDescendantsAllowance:
  # Art. 2 bis: 2.575,85 euros por el primero, 2.897,83 por el segundo, 4.400
  # por el tercero y 4.950 por el cuarto y siguientes, con un aumento de
  # 3.005,16 euros cuando el descendiente es menor de tres años.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # [sub-scope de la spec congelada; lo declara el Coder] descendants_generating_allowance scope Minimo_personal.AllowanceGeneratingDescendants
  internal entitled_descendants content list of Minimo_personal.Descendant
  internal amount_per_descendant content list of decimal
  output regional_descendants_allowance content money
```
