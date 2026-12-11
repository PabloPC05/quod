> Module LaRioja_foster_care_deduction
> Using Fiscal_types

# W2-LR-07 — Deducción por menor en acogimiento familiar de urgencia, temporal o permanente o guarda con fines de adopción (art. 32.4)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-07`; artículos: La Rioja 32.4). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5cf06ea9966fb8b02cbdb4a00b71048f5444648f5e8d1fdbb888ac938efd7ec3`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LaRiojaFosterPlacement:
  # Art. 32.4: «300 euros por cada menor siempre que el contribuyente conviva con el menor 183
  # días o más durante el período impositivo» y «150 euros por cada menor, si el tiempo de
  # convivencia ... fuera inferior a 183 días y superior a 90 días». Días de convivencia efectiva
  # en el período impositivo.
  data cohabitation_days content integer
  # «No procederá la deducción por acogimiento familiar cuando se hubiese producido la adopción
  # del menor por la misma familia durante el periodo impositivo».
  data adopted_by_same_family_in_period content boolean

declaration scope LaRiojaFosterCareDeduction:
  # Art. 32.4: un importe por menor. Los acogimientos de 90 días o menos se computan de forma
  # conjunta: «sin que la estancia de ninguno de ellos supere los 90 días, siempre que la suma de
  # los periodos de los distintos acogimientos sí supere, al menos, dicho plazo».
  input foster_placements content list of LaRiojaFosterPlacement
  # «Si se optase por declaraciones individuales, cada uno de los contribuyentes con derecho a la
  # deducción se aplicará el 50 % de la misma».
  input filing_mode content Fiscal_types.FilingMode
  # Contribuyentes con derecho a la deducción sobre los mismos menores. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal individual_placement_amounts content list of decimal
  internal short_stays_total_days content integer
  internal short_stays_amount content decimal
  output foster_care_deduction content money
```
