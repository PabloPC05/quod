> Module Galicia_school_materials_deduction

# W2-GA-14 — Deducción por adquisición de libros de texto y material escolar

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-14`; artículos: Galicia 5.Veinticinco). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope GaliciaSchoolMaterialsDeduction:
  # Art. 5.Veinticinco.1: «el 15 % de las cantidades satisfechas en el periodo impositivo
  # para la adquisición de libros de texto [...] y del material escolar», con un límite de
  # 105 euros por descendiente matriculado.
  input school_materials_deduction_base content money
  input qualifying_descendants_count content integer
  # Art. 5.Veinticinco.4: «la renta per cápita de la unidad familiar sea igual o inferior a
  # 30.000 euros», calculada dividiendo la renta de la unidad familiar del ejercicio
  # anterior entre el número de miembros computables (los que acrediten discapacidad
  # igual o superior al 33 % computan por dos).
  input family_income content money
  # El cociente se calcula en `decimal` y se compara con 30.000 euros en `decimal`
  # (ADR 003 §3.a); precondición: número de miembros computables >= 1.
  input computable_family_members content decimal
  # Art. 5.Veinticinco.5: incompatibilidad con becas o ayudas públicas del mismo curso.
  input public_scholarship_for_same_school_year content boolean
  internal per_capita_family_income content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output school_materials_deduction content money
```
