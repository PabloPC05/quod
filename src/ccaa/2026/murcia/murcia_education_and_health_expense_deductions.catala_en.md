> Module Murcia_education_and_health_expense_deductions
> Using Fiscal_types

# W2-MU-16 — Deducciones por enseñanza de idiomas, cristales graduados y gastos de enfermedades raras

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-16`; artículos: Murcia 1.Diecisiete, Murcia 1.Veintiuno, Murcia 1.Veintitrés). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b15fb73e7bb3070b48df163974570caa5ebe0bc3c6ccced358452dc2d7fd7291`) al implementar el bloque `catala`.

```catala-metadata
declaration structure MurciaLanguageCourseExpense:
  # Art. 1.Diecisiete.1: cantidades pagadas por el aprendizaje extraescolar de idiomas
  # extranjeros de cada hijo que dé derecho al mínimo por descendientes.
  data language_course_expense content money

declaration scope MurciaLanguageLearningDeduction:
  # Art. 1.Diecisiete.1: «una deducción del 15 % de las cantidades pagadas por los gastos de
  # aprendizaje extraescolar de idiomas extranjeros [...] con el límite de 300 euros por
  # hijo». Un elemento por hijo, porque el límite es por hijo.
  input entitled_children content list of MurciaLanguageCourseExpense
  # Art. 1.Diecisiete.1: «El contribuyente cuya suma de la base imponible general y del
  # ahorro sea inferior a 25.000 euros en declaraciones individuales y 40.000 euros en
  # conjuntas»; el límite es estricto en las dos modalidades.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Diecisiete.2: «la deducción se prorratea por partes iguales en la declaración de
  # cada uno de ellos» cuando los hijos conviven con ambos padres y tributan individualmente.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_per_child content money
  internal amount_per_child content list of decimal
  internal income_limit_met content boolean
  output language_learning_deduction content money

declaration scope MurciaOpticalAidDeduction:
  # Art. 1.Veintiuno: «una deducción del 30 % de las cantidades satisfechas en el período
  # impositivo por la adquisición de cristales graduados, lentes de contacto y soluciones de
  # limpieza para los menores de doce años por los que se apliquen el mínimo por
  # descendientes. El importe máximo de la deducción será de 100 euros». El Manual 2025
  # precisa que la edad se mide al satisfacer las cantidades, no en la fecha de devengo.
  input optical_aid_expenses content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output optical_aid_deduction content money

declaration scope MurciaRareDiseaseDeduction:
  # Art. 1.Veintitrés: «podrán deducir las cantidades satisfechas en el periodo impositivo
  # con destino al tratamiento y cuidado de las personas afectadas por las enfermedades
  # denominadas «raras», con un límite de 300 euros». El Manual 2025 lo aplica al 100 por
  # 100 de las cantidades y fija el límite «por declaración».
  input rare_disease_expenses content money
  internal maximum_deduction content money
  output rare_disease_deduction content money
```
