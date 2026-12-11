> Module Cantabria_rent_deductions
> Using Fiscal_types

# W2-CB-02 — Deducción por arrendamiento de la vivienda habitual y su variante en municipios en riesgo de despoblamiento (arts. 2.1 y 2.11.1)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-02`; artículos: Cantabria 2.1, Cantabria 2.11.1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7c0e0f3af3d27a979e918e1fbb636527680de7d09d31980882aaba38d1dc256c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaPrimaryResidenceRentDeduction:
  # Art. 2.1: «El contribuyente podrá deducir el 10 por ciento, hasta un límite de 300 euros
  # anuales de las cantidades satisfechas en el periodo impositivo por el arrendamiento de su
  # vivienda habitual», con los requisitos de las letras a) y b).
  input rent_amounts_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.1.a): «Tener menos de treinta y seis años, o menos de cuarenta años y tener dos o más
  # hijos incluidos en su mínimo familiar, o tener sesenta y cinco o más años». Redacción de la
  # Ley 5/2026, vigente desde el 1-5-2026 (el Manual de Renta 2025 describe la anterior).
  input taxpayer_birth_date content date
  input children_in_taxpayer_personal_and_family_allowance content integer
  # Art. 2.1.a): la edad se mide a la fecha de devengo del Impuesto (art. 61.3.ª LIRPF).
  input accrual_date content date
  # Art. 2.1.a): «El contribuyente con discapacidad física, psíquica o sensorial que tenga la
  # consideración legal de persona con discapacidad con un grado de disminución igual o superior
  # al 65 % está exonerado de cumplir este requisito».
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 2.1.b): «Que las cantidades satisfechas en concepto de alquiler excedan del 10 por ciento
  # de la renta del contribuyente».
  input taxpayer_income content money
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal disability_exonerates_from_age_requirement content boolean
  internal rent_exceeds_ten_percent_of_income content boolean
  # Art. 2.1, párrafo segundo: 300 euros anuales en tributación individual y 600 en conjunta.
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output primary_residence_rent_deduction content money

declaration scope CantabriaDepopulationRentDeduction:
  # Art. 2.11.1: «El arrendatario podrá deducir el 20 por ciento, hasta un límite de 600 euros
  # anuales en tributación individual y 1.200 euros en tributación conjunta de las cantidades
  # satisfechas en el periodo impositivo por el arrendamiento de su vivienda habitual».
  input rent_amounts_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.11 y 2.11.1: vivienda situada en un municipio afectado por riesgo de despoblamiento
  # delimitado por la Consejería competente (Orden PRE/1/2025) que constituya o vaya a constituir
  # la vivienda habitual del arrendatario. La base es la del art. 2.11, párrafo tercero.
  input dwelling_in_depopulation_municipality content boolean
  # Art. 2.11.1, párrafo segundo: es incompatible con la deducción del art. 2.1 para la misma
  # vivienda; la elección es del contribuyente, que entrega $0 en la que no aplica.
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output depopulation_rent_deduction content money
```
