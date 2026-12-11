> Module Asturias_qualification_and_relocation_deductions
> Using Fiscal_types

# W2-AS-13 — Gastos de formación de trabajos cualificados y traslado del domicilio fiscal por motivos laborales (arts. 14 septies y 14 octies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-13`; artículos: Asturias 14 septies, Asturias 14 octies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `cac4c6df18742139a4095daaec1f8209975db0a841e9d17953b08745de8d5bed`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasTrainingExpensesDeduction:
  # Art. 14 septies.1: el importe de los gastos de formación satisfechos para el desarrollo
  # de trabajos especialmente cualificados relacionados con actividades de investigación y
  # desarrollo, científicas o de carácter técnico, con el límite máximo de 2.000 euros, con
  # los requisitos de las letras a) a c), que el llamador acredita en
  # `training_requirements_met`: no más de tres años desde el fin de la formación académica,
  # residencia habitual en el Principado mantenida tres años y contrato de trabajo o alta en
  # el régimen especial. Art. 14 septies.2: la deducción se aplica una sola vez, en el
  # período de incorporación al mercado laboral. Art. 14 septies.4: incompatible con la
  # deducción del art. 14 octies.
  input qualifying_training_expenses content money
  input training_requirements_met content boolean
  output training_expenses_deduction content money

declaration scope AsturiasRelocationDeduction:
  # Art. 14 octies.1: el 15 por ciento de los gastos que se generen como consecuencia del
  # traslado del domicilio fiscal al Principado por motivos laborales, con el límite de
  # 1.000 euros, que pasa a 2.000 cuando el contribuyente desarrolla trabajos especialmente
  # cualificados de los definidos en el art. 14 septies.3. El Manual práctico de Renta 2025
  # precisa que en tributación conjunta el límite es por cada contribuyente con derecho a
  # su aplicación, y no por declaración. Art. 14 octies.2: la deducción se aplica en el
  # período del traslado y en los tres ejercicios posteriores. Art. 14 octies.5: es
  # incompatible con la del art. 14 septies para los trabajadores que desarrollen trabajos
  # especialmente cualificados, incompatibilidad que el Manual determina por contribuyente y
  # no por declaración.
  input relocation_expenses content money
  input relocation_period_applies content boolean
  input highly_qualified_work content boolean
  internal annual_cap content money
  output relocation_deduction content money
```
