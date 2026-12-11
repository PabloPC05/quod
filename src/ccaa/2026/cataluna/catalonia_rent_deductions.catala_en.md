> Module Catalonia_rent_deductions
> Using Fiscal_types

# W2-CT-05 — Deducciones por alquiler de la vivienda habitual: regla general y víctimas de violencia machista (arts. 612-3 y 612-11)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-05`; artículos: Cataluña 612-3, Cataluña 612-11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bdf7530b0ddcf6d2dc3ea578047258bd99437c55f48a2ffab67608e217b1310b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaPrimaryResidenceRentDeduction:
  # Art. 612-3.1: 10 %, hasta un máximo de 500 euros anuales, de las cantidades satisfechas
  # por el alquiler de la vivienda habitual, con las circunstancias de la letra a) y el
  # límite de renta de la letra b). Art. 612-3.2: 10 %, hasta 1.000 euros, para familias
  # numerosas o monoparentales a la fecha de devengo. Art. 612-3.3: en tributación conjunta
  # el importe máximo de la deducción es de 1.000 euros y el de la suma de la base imponible
  # general y del ahorro, menos el mínimo personal y familiar, de la unidad familiar es de
  # 45.000 euros. Art. 612-3.4: la deducción se aplica una sola vez.
  # Art. 612-3.5: «el importe que se obtenga de dividir la cantidad resultante de la
  # aplicación del 10 % del gasto total o el límite máximo de 1.000 euros, si procede, por el
  # número de declarantes con derecho a la deducción». El dividendo es
  # min(10 % × gasto total de la vivienda; 1.000 euros) y se reparte entre los declarantes
  # con derecho; el tope individual del apartado 1 (500 euros) o del apartado 2 (1.000 euros)
  # se aplica después, sobre la parte de cada uno (ADR 005 §4). Caso de control: dos
  # declarantes del apartado 1 con 6.000 euros de gasto total dan 300,00 euros cada uno.
  # La entrada del alquiler es el gasto total de la vivienda, no lo que satisface cada
  # declarante; con un único declarante los dos importes coinciden (ADR 005 §4).
  # Precondición: los declarantes con derecho comparten una única vivienda habitual; el caso
  # de dos viviendas en una misma declaración queda fuera del dominio del scope (ADR 005 §5).
  input total_dwelling_rent_expenditure content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayer_birth_date content date
  # Art. 612-3.1.a): «en la fecha de devengo del impuesto».
  input accrual_date content date
  # Art. 612-3.1.a): «Haber estado en paro 183 días o más durante el ejercicio».
  input days_registered_as_unemployed content integer
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 612-3.1.a): «Ser viudo o viuda y tener 65 años o más».
  input widow_or_widower_aged_65_or_over content boolean
  # Art. 612-3.1.b) y 3: suma de la base imponible general y del ahorro menos el mínimo
  # personal y familiar, del contribuyente y de la unidad familiar en tributación conjunta.
  input taxpayer_income_minus_allowance content money
  input family_unit_income_minus_allowance content money
  # Art. 612-3.2 y 6: familia numerosa (Ley 40/2003) o monoparental a la fecha de devengo.
  input large_or_single_parent_family content boolean
  # Art. 612-3.5: número de declarantes con derecho a la deducción por la misma vivienda.
  # Precondición del llamador: >= 1, porque es el divisor del reparto.
  input taxpayers_with_right_for_same_dwelling content integer
  internal taxpayer_age content integer
  internal circumstances_of_letter_a_met content boolean
  internal income_limit_met content boolean
  # Art. 612-3.5: min(10 % × gasto total de la vivienda; 1.000 euros), el dividendo que se
  # reparte entre los declarantes con derecho (ADR 005 §4).
  internal dwelling_dividend content decimal
  # Art. 612-3.5: dividendo / número de declarantes con derecho, en `decimal` y con un único
  # redondeo al céntimo al pasar a `money` (ADR 003 §3.c.1 y §3.d.1).
  internal prorated_deduction content decimal
  # Art. 612-3.1 (500 euros), 612-3.2 (1.000 euros) y 612-3.3 (1.000 euros en tributación
  # conjunta, un solo tope para toda la declaración: ADR 005 §5).
  internal applicable_cap content money
  output primary_residence_rent_deduction content money

declaration scope CataloniaGenderViolenceRentDeduction:
  # Art. 612-11.1: 20 %, hasta un máximo de 1.000 euros anuales, de las cantidades
  # satisfechas por el alquiler de la vivienda habitual de la víctima de violencia
  # machista; el porcentaje y el tope se elevan al 25 % y 1.200 euros si además tiene una
  # discapacidad igual o superior al 65 % o algún hijo o hija menor de edad a cargo.
  input rent_amounts_paid content money
  # Art. 612-11.1 y 2: condición acreditada por los medios de la Ley 5/2008.
  input gender_violence_victim_accredited content boolean
  input disability_level content Fiscal_types.DisabilityLevel
  input has_dependent_minor_child content boolean
  # Art. 612-11.1: «siempre que su base imponible total, menos el mínimo personal y
  # familiar no sea superior a 30.000 euros anuales».
  input taxpayer_income_minus_allowance content money
  # Art. 612-11.1, párrafo tercero: máximo tres ejercicios consecutivos.
  input years_applying_deduction content integer
  internal enhanced_percentage_and_cap content boolean
  internal applicable_percentage content decimal
  internal applicable_cap content money
  internal deduction_after_income_limit content decimal
  output gender_violence_rent_deduction content money
```
