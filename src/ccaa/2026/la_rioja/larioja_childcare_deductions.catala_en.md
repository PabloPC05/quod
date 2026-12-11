> Module LaRioja_childcare_deductions
> Using Fiscal_types

# W2-LR-06 — Deducciones por hijos de 0 a 3 años: escuelas infantiles en pequeños municipios, 100 euros mensuales y escuelas infantiles de cualquier municipio (art. 32.3, 32.5 y 32.6)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-06`; artículos: La Rioja 32.3, La Rioja 32.5, La Rioja 32.6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ddabfa9945cebd26e63e29bd9bee6c27fcc58295827d5d3893f65471a569636e`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LaRiojaChildcareExpense:
  # Art. 32.3 y 32.6: «La base de esta deducción tendrá como límite para cada hijo el importe
  # total del gasto efectivo no subvencionado satisfecho en el ejercicio a la escuela o centro de
  # educación infantil»: cantidad ya acotada, no subvencionada y sin rendimientos en especie
  # exentos del art. 42.3.b) o d) LIRPF.
  data deductible_childcare_expenses content money

declaration structure LaRiojaUnderThreeChildMonths:
  # Art. 32.5: «el último día de cada mes deberán concurrir estas dos circunstancias: residir en
  # uno de los municipios mencionados y tener un hijo de 0 a 3 años con derecho a mínimo por
  # descendientes». Meses del período en que se cumplen ambas. Precondición: de 0 a 12.
  data qualifying_months content integer

declaration scope LaRiojaSmallMunicipalityChildcareDeduction:
  # Art. 32.3: «podrán deducir un 30 % de las cantidades abonadas en escuelas infantiles, centros
  # de educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años, con el
  # límite máximo de 600 euros por menor».
  input children content list of LaRiojaChildcareExpense
  # «En caso de declaraciones individuales, el importe de las cantidades abonadas y el límite
  # máximo a deducir se prorratearán por partes iguales entre los progenitores con derecho a su
  # aplicación». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Art. 32.3, último párrafo: «Solo podrán aplicarse esta deducción los contribuyentes cuya base
  # liquidable general ... no exceda de 18.030 euros en tributación individual o de 30.050 euros
  # en tributación conjunta, siempre que la base liquidable del ahorro ... no supere los 1.800
  # euros» (W2-LR-03).
  input income_limit_met content boolean
  # Un importe por menor en `decimal`, con el suelo en $0 y un único redondeo por sumando.
  internal child_amounts content list of decimal
  output small_municipality_childcare_deduction content money

declaration scope LaRiojaUnderThreeMonthlyDeduction:
  # Art. 32.5: «podrán deducir 100 euros mensuales por cada hijo de 0 a 3 años».
  input children content list of LaRiojaUnderThreeChildMonths
  # «En el caso de presentación de declaraciones individuales, el importe de 100 euros mensuales
  # se prorrateará por partes iguales entre los progenitores que cumplan los requisitos para
  # tener derecho a ello». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal child_amounts content list of decimal
  output under_three_monthly_deduction content money

declaration scope LaRiojaChildcareDeduction:
  # Art. 32.6: «podrán deducir un 20 % de los gastos de escolarización no subvencionados por cada
  # hijo de 0 a 3 años matriculado en una escuela o centro de educación infantil de cualquier
  # municipio de La Rioja, con el límite máximo de 600 euros por hijo».
  input children content list of LaRiojaChildcareExpense
  # «En el caso de progenitores con derecho a deducción por el mismo descendiente y que presenten
  # declaraciones individuales, el importe se prorrateará por partes iguales entre ambos».
  # Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Art. 32.6, párrafo quinto: el mismo límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal child_amounts content list of decimal
  output childcare_deduction content money
```
