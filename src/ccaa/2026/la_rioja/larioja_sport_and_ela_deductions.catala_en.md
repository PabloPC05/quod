> Module LaRioja_sport_and_ela_deductions
> Using Fiscal_types

# W2-LR-12 — Deducciones para fomentar el ejercicio físico y la práctica deportiva y para los enfermos de ELA (art. 32.17 y 32.18)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-12`; artículos: La Rioja 32.17, La Rioja 32.18). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ad7d47586da417dd3d6d469be2cb9d30ddf65f718bd7754e3990fe9d003139be`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LaRiojaSportExpense:
  # Art. 32.17: «los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a
  # la aplicación del mínimo personal y familiar en servicios relativos al ejercicio físico y la
  # práctica deportiva»: un importe por cada una de esas personas.
  data amounts_paid content money
  # Art. 32.17: «una deducción del 30 % o del 100 % en el caso de mayores de 65 años y de quienes
  # acrediten un grado de discapacidad igual o superior al 33 %».
  data beneficiary_over_65 content boolean
  data beneficiary_disability_level content Fiscal_types.DisabilityLevel

declaration scope LaRiojaSportDeduction:
  # Art. 32.17: «El límite máximo de esta deducción será 300 euros anuales. Cuando varios
  # contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y
  # el límite de la misma se prorratearán por partes iguales».
  input expenses content list of LaRiojaSportExpense
  input accrual_date content date
  # Contribuyentes con derecho a la deducción. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal expense_amounts content list of decimal
  output sport_deduction content money

declaration scope LaRiojaElaDeduction:
  # Art. 32.18: «Los gastos del contribuyente, del cónyuge, y de aquellas personas que den derecho
  # a la aplicación del mínimo personal y familiar relacionados con el diagnóstico y tratamiento
  # de la esclerosis lateral amiotrófica darán derecho a una deducción del 50 %. El límite máximo
  # de esta deducción será 2.000 euros anuales»; «las cantidades satisfechas y el límite de la
  # misma se prorratearán por partes iguales».
  input amounts_paid content money
  # Contribuyentes con derecho a la deducción. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal deduction_before_proration content decimal
  output ela_deduction content money
```
