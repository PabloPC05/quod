> Module Asturias_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-AS-03 — Mínimo por descendientes y aumento por menor de tres años (art. 2 ter)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-03`; artículos: Asturias 2 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `418afc028f5d31dd8926260267ab4bf2747127ba1819f31251369cb57890c77c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasDescendantsMinimum:
  # Art. 2 ter.1: 2.640 euros anuales por el primero, 2.970 por el segundo, 4.400 por el
  # tercero y 4.950 por el cuarto y siguientes. Art. 2 ter.2: 3.080 euros anuales más si el
  # descendiente es menor de 3 años, y el mismo aumento, con independencia de la edad, en
  # el período impositivo en que se inscriba la adopción o el acogimiento y en los dos
  # siguientes.
  # El orden de la lista fija quién es «el primero», «el segundo»…: ni el art. 2 ter ni el
  # art. 61 LIRPF dan otro criterio (nota 2 de `Minimo_personal`). Precondición del
  # llamador: la lista llega ya filtrada por el art. 2 ter.1 (edad, discapacidad,
  # convivencia y rentas no superiores a 8.000 euros).
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal descendant_ages content list of integer
  internal amount_per_descendant content list of decimal
  internal increase_per_descendant content list of decimal
  output regional_descendants_allowance content money
```
