> Module Asturias_work_accident_descendants_deduction
> Using Fiscal_types

# W2-AS-18 — Descendientes en caso de fallecimiento de progenitor por accidente laboral (art. 14 septendecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-18`; artículos: Asturias 14 septendecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `41068e051e4b87204bb293064ad61a2651cf4feb9c3d3af222249dc1a5fe192a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasWorkAccidentDescendantsDeduction:
  # Art. 14 septendecies.1: 1.000 euros por cada descendiente que genere derecho a la
  # aplicación del mínimo por descendientes del art. 58 LIRPF, cuando se haya producido el
  # fallecimiento del otro progenitor como consecuencia de un accidente laboral.
  # Art. 14 septendecies.2: la deducción se aplica hasta la fecha en que el descendiente deje
  # de generar ese derecho. El Manual práctico de Renta 2025 precisa que solo se computan los
  # descendientes comunes con el progenitor difunto; el llamador entrega el número ya
  # filtrado por esa circunstancia y por el fallecimiento accidental.
  input entitled_descendants content integer
  input other_parent_death_by_work_accident content boolean
  output work_accident_descendants_deduction content money
```
