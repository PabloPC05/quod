> Module Galicia_school_materials_deduction

# W2-GA-14 — Deducción por adquisición de libros de texto y material escolar

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-14`; artículos: Galicia 5.Veinticinco). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration structure GaliciaSchoolMaterialsExpense:
  # Art. 5.Veinticinco.1 y 5.Veinticinco.3: parte del gasto del descendiente que corresponde al
  # contribuyente. El llamador aplica antes los topes de gasto de la Orden de la Consellería de
  # Hacienda de 26 de marzo de 2026 (300 euros por periodo impositivo y 150 euros en material
  # escolar deportivo) y el prorrateo del apartado 3: la base es un gasto ya acotado y atribuido,
  # no el gasto bruto de las facturas.
  data deductible_expense content money
  # Art. 5.Veinticinco.5: «las personas beneficiarias [...] no podrán aplicar esta deducción con
  # respecto a los gastos correspondientes al mismo curso escolar». La beca se declara por
  # descendiente, que es como la lee el Manual (ADR 004 §8).
  data public_scholarship_for_same_school_year content boolean

declaration scope GaliciaSchoolMaterialsDeduction:
  # Art. 5.Veinticinco.1: «el 15 % de las cantidades satisfechas en el periodo impositivo para la
  # adquisición de libros de texto [...] y del material escolar [...] para sus descendientes
  # matriculados en centros docentes sostenidos con fondos públicos. La deducción tendrá como
  # límite 105 euros por descendiente matriculado». Un elemento por descendiente, porque el tope y
  # la beca del apartado 5 son por descendiente (ADR 004 §8); solo llegan los descendientes del
  # apartado 2, los que dan derecho al mínimo por descendientes.
  input descendants content list of GaliciaSchoolMaterialsExpense
  # Art. 5.Veinticinco.4: renta de la unidad familiar del ejercicio inmediatamente anterior y
  # número de miembros computables (los que acrediten discapacidad igual o superior al 33 % o
  # pensión por incapacidad permanente computan por dos). Precondición: miembros >= 1.
  input family_income content money
  input computable_family_members content decimal
  # El cociente se calcula en `decimal` y se compara exacto con 30.000 euros, sin redondearlo a
  # `money` (ADR 003 §3.c.2 y ADR 004 §8).
  internal per_capita_family_income content decimal
  internal maximum_deduction content money
  internal coefficient content decimal
  output school_materials_deduction content money
```
