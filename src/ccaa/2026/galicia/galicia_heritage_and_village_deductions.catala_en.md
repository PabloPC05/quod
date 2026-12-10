> Module Galicia_heritage_and_village_deductions

# W2-GA-11 — Deducción por rehabilitación en centros históricos y por viviendas en aldeas modelo

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-11`; artículos: Galicia 5.Catorce, Galicia 5.Veinte). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `c5136097953c856d2d31b262b5aabdb0df27ae99487e077a8bb786d9bce3f973`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaHistoricCentreRehabilitationDeduction:
  # Art. 5.Catorce: «el 15 % de las cantidades invertidas en el ejercicio en la
  # rehabilitación de inmuebles situados en los centros históricos [...] con un límite de
  # 9.000 euros».
  input rehabilitation_deduction_base content money
  # Art. 5.Catorce, letras a) y b): permisos y autorizaciones y coste global de las
  # operaciones superior al 25 % del precio de adquisición o del valor de mercado.
  input requirements_met content boolean
  internal coefficient content decimal
  output historic_centre_rehabilitation_deduction content money

declaration scope GaliciaModelVillageHousingDeduction:
  # Art. 5.Veinte.1: «el 15 % de las cantidades satisfechas en el ejercicio para la
  # adquisición o rehabilitación de viviendas» en proyectos de aldeas modelo.
  input acquisition_deduction_base content money
  # Art. 5.Veinte.1, párrafo tercero: base máxima de 9.000 euros anuales si la vivienda es
  # la habitual del contribuyente y de 4.500 euros anuales en otro caso.
  input housing_is_habitual_residence content boolean
  # Art. 5.Veinte.1.a) y b) y número 2: terreno integrado en el proyecto, destino a
  # residencia y requisitos de las obras de rehabilitación.
  input requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output model_village_housing_deduction content money
```
