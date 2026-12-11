> Module Murcia_sport_veterinary_and_internet_deductions
> Using Fiscal_types

# W2-MU-17 — Deducciones por acceso a internet en municipios pequeños, práctica deportiva y gastos veterinarios

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-17`; artículos: Murcia 1.Dieciocho, Murcia 1.Veintidós, Murcia 1.Veinticinco). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `48ae91c784dc54ddd612ff2cede2b97d34aa00dd8929a01d966a73696fd5ba2b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaInternetAccessDeduction:
  # Art. 1.Dieciocho.1: «pueden deducir el 30 % de las cantidades satisfechas, en concepto de
  # cuota de alta y cuotas mensuales, con un límite máximo de 300 euros».
  input internet_access_amounts content money
  # Art. 1.Dieciocho.1.a): residencia habitual en un municipio cuya «población de derecho a
  # 31 de diciembre sea inferior a 15.000 habitantes».
  input municipality_population content integer
  # Art. 1.Dieciocho.2 y 3: el límite se aplica a todas las cantidades del ejercicio y se
  # prorratea a partes iguales entre los contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction content money
  internal coefficient content decimal
  output internet_access_deduction content money

declaration scope MurciaSportAndHealthyActivitiesDeduction:
  # Art. 1.Veintidós.1: «podrán deducir un 30 % de las cantidades satisfechas en el periodo
  # impositivo en gastos asociados a los servicios relativos al ejercicio físico y a la
  # práctica deportiva»; «En el caso de mayores de sesenta y cinco años la deducción
  # ascenderá al 100 % de estas cantidades».
  input sport_expenses content money
  # Art. 1.Veintidós.1 y ADR 002: la edad se mide en años cumplidos a la fecha de devengo
  # (65 o más).
  input taxpayer_age content integer
  # Art. 1.Veintidós.2: la suma de las bases imponibles no puede superar 25.000 euros en
  # individual ni 40.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Veintidós.1, párrafo cuarto: «Esta deducción tendrá un límite máximo anual de 150
  # euros. El límite de deducción se establecerá por contribuyente».
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output sport_and_healthy_activities_deduction content money

declaration scope MurciaVeterinaryExpensesDeduction:
  # Art. 1.Veinticinco.1: «una deducción del 30 % de las cantidades satisfechas en el período
  # impositivo en concepto de gastos por servicios veterinarios prestados a sus animales
  # domésticos. El importe máximo de la deducción será de 100 euros».
  input veterinary_expenses content money
  # Art. 1.Veinticinco.2: la suma de las bases imponibles no puede superar 25.000 euros en
  # individual ni 40.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output veterinary_expenses_deduction content money
```
