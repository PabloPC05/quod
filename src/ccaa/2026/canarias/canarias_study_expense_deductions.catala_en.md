> Module Canarias_study_expense_deductions
> Using Fiscal_types

# W2-CA-14 — Deducciones por gastos de estudios de educación superior y por gastos de estudios no superiores

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-14`; artículos: Canarias 7, Canarias 7 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a365a524175d0b06157e2a429cd361c0e1541ab283fa8c72b91814714921abc9`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasHigherEducationStudent:
  # Art. 7.1.a): «cuando cursen los estudios de educación superior fuera de la isla en la que
  # se encuentre la residencia habitual de la contribuyente»; art. 7.1.b): cuando los cursen
  # en la misma isla trasladando su domicilio a una vivienda arrendada, colegio mayor o
  # residencia de estudiantes.
  data studies_outside_residence_island content boolean
  data moved_domicile_within_the_island content boolean
  # Art. 7.3.a) y b): «los estudios no abarquen un curso académico completo o un mínimo de 30
  # créditos» y «en la isla de residencia del contribuyente exista oferta educativa pública
  # ... para la realización de los estudios que determinen el traslado».
  data full_course_or_minimum_30_credits content boolean
  data public_offering_on_residence_island content boolean
  # Art. 7.3.d): rentas del descendiente no superiores a 8.000 euros, entendidas como la base
  # imponible general y del ahorro.
  data student_income content money
  # Art. 7.1 y Manual de Renta 2025: descendiente o adoptado soltero, menor de 25 años a la
  # fecha de devengo y que dependa económicamente del contribuyente.
  data completed_age content integer
  data single content boolean
  data economically_dependent content boolean
  # Art. 7.4: «la deducción se prorrateará entre ellos» los contribuyentes con derecho.
  data taxpayers_sharing_deduction content integer

declaration structure CanariasSchoolExpense:
  # Art. 7 bis.1: libros de texto y material didáctico, transporte, uniforme y comedores
  # escolares de los descendientes escolarizados que dan derecho al mínimo por
  # descendientes.
  data deductible_expenses content money
  # Art. 7 bis.2: la deducción «y el límite de la deducción» se prorratean por partes iguales.
  data taxpayers_sharing_deduction content integer

declaration scope CanariasHigherEducationDeduction:
  # Art. 7.1: 1.800 euros con carácter general en el supuesto de la letra a) y 900 euros en
  # el de la letra b); art. 7.2: la cuantía de la letra a) es de 1.920 euros para los
  # contribuyentes cuya base liquidable sea inferior a 37.062 euros.
  input students content list of CanariasHigherEducationStudent
  # Art. 7.2: la base liquidable que se compara con 37.062 euros es la suma de la base
  # liquidable general y la del ahorro de la declaración (en conjunta, la de la unidad
  # familiar); el umbral se compara con `<`, de modo que 37.062,00 exactos no dan la cuantía
  # de 1.920 euros (ADR 006 §6).
  input taxpayer_taxable_base content money
  # Art. 7.3.c): renta del contribuyente no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 7.2: «tendrán como límite el 40 % de la cuota íntegra autonómica».
  input regional_gross_tax content money
  internal income_limit_met content boolean
  internal student_deductions content list of decimal
  internal study_deduction_before_limit content decimal
  internal quota_limit content money
  output higher_education_deduction content money

declaration scope CanariasNonHigherEducationDeduction:
  # Art. 7 bis.1: el 100 por 100 de las cantidades satisfechas, con el límite de 133 euros
  # por el primer descendiente o adoptado y 66 euros adicionales por cada uno de los
  # restantes.
  input school_expenses content list of CanariasSchoolExpense
  # Art. 7 bis.1, párrafo segundo: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal entitled_descendants_count content integer
  internal taxpayers_sharing_limit content integer
  internal deduction_limit content decimal
  internal school_expense_deduction content decimal
  output non_higher_education_deduction content money
```
