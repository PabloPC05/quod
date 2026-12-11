> Module Valencia_household_employee_deduction
> Using Fiscal_types

# W2-CV-08 — Deducción por contratar personal del Sistema Especial de Empleados del Hogar (art. 4.Uno.i)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-08`; artículos: Valencia 4.Uno.i). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c5c1efae1fd9a47b286c375778999905d1d9e77bff0c54cb272251adcb4f68c3`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaHouseholdEmployeeDeduction:
  # Art. 4.Uno.i): «el 50 % de las cuotas satisfechas por las cotizaciones efectuadas durante el
  # periodo impositivo por los meses en cuyo último día se cumplan los siguientes requisitos», con
  # contrato indefinido en el Sistema Especial de Empleados del Hogar.
  input household_employee_contributions content money
  # «El límite de la deducción será de 660 euros en caso de que el contribuyente tenga a su cargo
  # un menor, y de 1.100 euros en el supuesto de que sean dos menores o más o se trate de
  # familias monoparentales»; «Cuando el contribuyente tenga a su cargo un ascendiente el límite
  # será de 330 euros, aumentando a 550 euros en el supuesto de que sean dos o más».
  input dependent_minors_under_five content integer
  input dependent_ascendants content integer
  input single_parent_family content boolean
  # Art. 4.Uno.i).b: los contribuyentes desarrollan actividades por cuenta propia o ajena.
  input taxpayer_works_for_third_parties content boolean
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.i): el coeficiente minora el LÍMITE de la deducción, no el
  # resultado (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # «Cuando dos contribuyentes tengan derecho a la aplicación de esta deducción, su límite se
  # prorrateará entre ellos por partes iguales». Precondición: >= 1. El prorrateo solo procede
  # cuando dos contribuyentes han contratado durante el año: con un solo empleador vale 1
  # (ADR 005 §13).
  input taxpayers_sharing_deduction content integer
  # Tramo de descendientes (0, 660 o 1.100 euros) y tramo de ascendientes (0, 330 o 550 euros), en
  # `decimal`: el límite es la SUMA de los dos tramos, no el mayor de ellos (ADR 005 §13, con el
  # ejemplo del Manual de Renta 2025: «Límite máximo: 1.430 euros (1.100 por los dos hijos + 330
  # por ascendiente…)»).
  internal descendants_limit content decimal
  internal ascendants_limit content decimal
  # (tramos × coeficiente) / contribuyentes con derecho, en `decimal`; el resultado se topa con
  # el 50 % de las cotizaciones satisfechas y se redondea una sola vez.
  internal deduction_limit content decimal
  output household_employee_deduction content money
```
