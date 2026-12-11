> Using Valencia_disabled_and_ascendants_deductions
> Using Fiscal_types

# Tests de frontera — W2-CV-07. Deducción por contribuyente con discapacidad y por ascendientes (art. 4.Uno.g y h de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

Umbrales del ticket y cómo se prueban:

- **65 años (letra g):** `age_at_accrual` en 64, 65 y 66.
- **65 años y 75 años (letra h):** fechas de nacimiento que cumplen 64, 65 y 66 años, y 74, 75 y 76
  años, el 31 de diciembre de 2026, que es la fecha de devengo que se pasa como `accrual_date`.
- **33 % y 65 %:** los tres constructores de `Fiscal_types.DisabilityLevel` —`None` (sin grado),
  `Between33And65` (33 % o más) y `AtLeast65` (65 % o más)—, con los dos valores del booleano
  `permanent_intellectual_or_mental_disability` del ascendiente (ADR 005 §19) en el tramo de 65 a 74
  años, que es donde el precepto exige que el 33 % sea intelectual o mental y permanente.
- **$8,000.00** de rentas anuales del ascendiente: `$7,999.99`, `$8,000.00` y `$8,000.01`.
- **$1,800.00** de renta declarada: `$1,799.99`, `$1,800.00` y `$1,800.01`.
- **$0:** `$0` y `$0.01` en las rentas del ascendiente, y las salidas nulas de cada supuesto que el
  texto deja sin deducción.

El `$197.00` se prueba con su frontera por los dos lados —`$196.99` y `$197.01`— en la letra g) y en
la letra h). Los tres puntos de cada umbral en dinero son literales de los bloques `catala`, no sumas
de dos entradas (`scripts/check_boundaries.py`). Un coeficiente del art. 4.Cinco fuera de
dominio —negativo— deja las dos deducciones en `$0.00`, nunca en un importe negativo (ADR 003 §4.1 y
ADR 005 §19).

Las tres clases de entrada del ticket se cubren en la última sección: `negative_money` con una renta
anual y una renta declarada negativas y la cota `> -$0.01` sobre la salida —el céntimo negativo más
próximo a cero que admite `money` con dos decimales, de modo que «> -$0.01» es exactamente «no es
negativo»—; `zero_divisor` con `taxpayers_sharing_deduction` a cero, que es la precondición del
contrato, y `empty_and_singleton_list` con la lista vacía y con listas de un solo ascendiente.

## 1. Letra g) — requisito de grado y de edad

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Grado33_Edad65:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Grado33_Edad65:
  # Art. 4.Uno.g): «con un grado de discapacidad igual o superior al 33 %, de edad igual o superior
  # a 65 años …: 197 euros por cada contribuyente». 65 años exactos cumplen el requisito.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $197.00
  assertion result.disabled_taxpayer_deduction > $196.99
  assertion result.disabled_taxpayer_deduction < $197.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Grado33_Edad64_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Grado33_Edad64_No_Devenga:
  # Frontera inferior de la edad: 64 años no son «igual o superior a 65 años».
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 64
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Grado65_Edad66:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Grado65_Edad66:
  # Frontera superior de la edad y grado del 65 % o más: la letra no distingue entre los dos grados
  # acreditados, los dos devengan los 197 euros.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 66
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Grado65_Edad65:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Grado65_Edad65:
  # El grado del 65 % con 65 años exactos también devenga: el umbral del grado no sustituye al de
  # la edad.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Sin_Grado_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Sin_Grado_No_Devenga:
  # Frontera inferior del 33 %: sin grado acreditado —`None`— no hay deducción aunque la edad sea
  # muy superior a 65 años.
  definition result.disability_level equals None
  definition result.age_at_accrual equals 90
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0
```

## 2. Letra g) — prestación exenta y límite de base liquidable

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Prestacion_Exenta_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Prestacion_Exenta_No_Devenga:
  # Art. 4.Uno.g), párrafo segundo: «no procederá esta deducción si … el contribuyente percibe algún
  # tipo de prestación que … se halle exenta».
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 70
  definition result.receives_exempt_disability_benefit equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Limite_Renta_No_Cumplido:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Limite_Renta_No_Cumplido:
  # Art. 4.Uno.g), párrafo primero, última oración: la deducción exige que la suma de las dos bases
  # liquidables «no sea superior a los límites» del apartado Cuatro.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 70
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Exenta_Y_Sin_Grado_Encadenadas:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Exenta_Y_Sin_Grado_Encadenadas:
  # Dos exclusiones que concurren —sin grado y con prestación exenta— no pueden hermanarse: las
  # excepciones van encadenadas en el orden del texto y el resultado es $0 sin `Conflict`
  # (ADR 003 §4.3).
  definition result.disability_level equals None
  definition result.age_at_accrual equals 80
  definition result.receives_exempt_disability_benefit equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0
```

## 3. Letra g) — coeficiente del art. 4.Cinco y redondeo único

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Coeficiente_Mitad:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Coeficiente_Mitad:
  # La letra g) es una deducción de cuantía fija: el coeficiente del art. 4.Cinco multiplica el
  # importe de 197 euros y no un límite en euros (ADR 005 §12).
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 67
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.disabled_taxpayer_deduction = $98.50
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Coeficiente_Cero:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Coeficiente_Cero:
  # El coeficiente del art. 4.Cinco vale 0 en el techo del apartado cuatro: la deducción queda en
  # cero sin dejar de estar concedida.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 67
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.disabled_taxpayer_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Coeficiente_Fraccion:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Coeficiente_Fraccion:
  # 197 × 0,3333 = 65,6601, que redondea una sola vez a 65,66 (ADR 003 §3.d.1).
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.3333
  assertion result.disabled_taxpayer_deduction = $65.66
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Coeficiente_Centimo_Inferior:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Coeficiente_Centimo_Inferior:
  # 197 × 0,9999 = 196,9803 da 196,98: el céntimo inferior a los 197 euros se alcanza con el
  # coeficiente del art. 4.Cinco y no con un importe inventado.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9999
  assertion result.disabled_taxpayer_deduction = $196.98
```

## 4. Letra h) — fronteras de edad del ascendiente

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_74_Sin_Grado_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_74_Sin_Grado_No_Devenga:
  # Frontera inferior de los 75 años: 74 años cumplidos al devengo y sin grado acreditado no dan
  # derecho a la deducción.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1952-06-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_75_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_75_Devenga:
  # «Ascendientes mayores de 75 años» son 75 cumplidos o más (ADR 002): 75 años exactos devengan
  # los 197 euros sin necesidad de grado.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1951-06-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
  assertion result.ascendants_deduction > $196.99
  assertion result.ascendants_deduction < $197.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_76_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_76_Devenga:
  # Frontera superior de los 75 años: 76 años siguen en el tramo de los mayores de 75.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1950-06-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_65_Con_Grado_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_65_Con_Grado_Devenga:
  # «Mayores de 65 años que tengan un grado de discapacidad igual o superior al 65 %, o un grado de
  # discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %»
  # (ADR 005 §19): 65 años exactos con el grado del 33 % intelectual o mental permanente devengan.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1961-06-01|
       -- disability_level: Between33And65
       -- permanent_intellectual_or_mental_disability: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_65_Sin_Grado_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_65_Sin_Grado_No_Devenga:
  # 65 años exactos sin grado acreditado no llegan al tramo de los 75: no hay deducción.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1961-06-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_64_Con_Grado65_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_64_Con_Grado65_No_Devenga:
  # Frontera inferior de los 65 años: el grado del 65 % no suple la edad.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1962-06-01|
       -- disability_level: AtLeast65
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

## 5. Letra h) — fronteras de la renta anual del ascendiente

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Renta_7999_99:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Renta_7999_99:
  # «No tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros»: 7.999,99 euros no
  # son superiores al umbral.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $7,999.99
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Renta_8000_00:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Renta_8000_00:
  # 8.000,00 euros exactos no son «superiores a 8.000 euros»: el umbral incluye el importe exacto
  # (ADR 003 §1.1).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $8,000.00
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Renta_8000_01_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Renta_8000_01_No_Devenga:
  # Un céntimo por encima del umbral ya es «superior a 8.000 euros» y el ascendiente no devenga.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $8,000.01
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

## 6. Letra h) — regla 2.ª: declaración con rentas superiores a 1.800 euros

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Declara_1799_99:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Declara_1799_99:
  # Regla 2.ª: la exclusión exige «rentas superiores a 1.800 euros» declaradas; 1.799,99 no llegan.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $3,000.00
       -- files_declaration: true
       -- declaration_income: $1,799.99
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Declara_1800_00:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Declara_1800_00:
  # 1.800,00 euros exactos no son «superiores a 1.800 euros»: la deducción se mantiene (ADR 003
  # §1.1).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $3,000.00
       -- files_declaration: true
       -- declaration_income: $1,800.00
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Declara_1800_01_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Declara_1800_01_No_Devenga:
  # Un céntimo por encima de 1.800 euros declarados excluye la deducción aunque la renta anual esté
  # por debajo de los 8.000 euros: los dos umbrales se comprueban.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $3,000.00
       -- files_declaration: true
       -- declaration_income: $1,800.01
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_No_Declara_Renta_Alta:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_No_Declara_Renta_Alta:
  # La regla 2.ª solo opera si el ascendiente «presente declaración»: sin declaración, una renta
  # declarada alta es un dato sin efecto y la deducción se mantiene.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $3,000.00
       -- files_declaration: false
       -- declaration_income: $50,000.00
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

## 7. Letra h) — regla 3.ª: convivencia de al menos la mitad del período

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Sin_Convivencia_Suficiente:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Sin_Convivencia_Suficiente:
  # Regla 3.ª: «será necesario que los ascendientes convivan con el contribuyente, al menos, la
  # mitad del período impositivo». El cómputo llega resuelto del llamador (ADR 003 §2.3).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

## 8. Letra h) — reparto entre contribuyentes declarantes

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Dos_Declarantes:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Dos_Declarantes:
  # Regla 1.ª: «su importe se prorrateará entre ellos por partes iguales»: 197 / 2 = 98,50.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $98.50
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Dos_Ascendientes_Tres_Declarantes_Redondeo_Unico:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Dos_Ascendientes_Tres_Declarantes_Redondeo_Unico:
  # Dos ascendientes compartidos por tres declarantes cada uno: la cadena exacta es
  # (197 / 3) + (197 / 3) = 131,3333…, que redondea una sola vez a 131,33 (ADR 003 §3.d.1).
  # Redondear cada sumando por separado —65,67 + 65,67— daría 131,34 y fallaría el test.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 3
     };
     Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1940-01-01|
       -- disability_level: AtLeast65
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $131.33
  assertion result.ascendants_deduction < $131.34
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Reparto_Y_Coeficiente:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Reparto_Y_Coeficiente:
  # El coeficiente del art. 4.Cinco multiplica la cuantía fija y el reparto la divide: 197 × 0,5 / 2
  # = 49,25, con un solo redondeo (ADR 005 §12 y ADR 003 §3.d.1).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.ascendants_deduction = $49.25
```

## 9. Letra h) — varios ascendientes y límite de base liquidable

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Dos_Ascendientes_Uno_Sin_Derecho:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Dos_Ascendientes_Uno_Sin_Derecho:
  # Un ascendiente de 74 años sin grado no devenga y no impide el importe del de 80: la suma es
  # 0 + 197 = 197 euros.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1952-06-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     };
     Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Tres_Ascendientes_Devengan:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Tres_Ascendientes_Devengan:
  # «197 euros por cada ascendiente»: tres ascendientes con derecho y sin reparto son 591 euros.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     };
     Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1944-01-01|
       -- disability_level: AtLeast65
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     };
     Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1940-01-01|
       -- disability_level: Between33And65
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $591.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Limite_Renta_No_Cumplido:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Limite_Renta_No_Cumplido:
  # La letra h) exige, como la g), que la suma de las dos bases liquidables no supere los límites
  # del apartado cuatro: con el límite sin cumplir no hay deducción aunque el ascendiente cumpla
  # todos sus requisitos.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

## 10. Clases de entrada del ticket

### `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2CV07_Coder_Lista_Vacia:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_Lista_Vacia:
  # Sin ascendientes con derecho no hay importe que sumar: la suma de la lista vacía es $0.
  definition result.ascendants equals []
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_Lista_Un_Solo_Ascendiente:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_Lista_Un_Solo_Ascendiente:
  # Lista de un solo elemento: el extremo opuesto de la lista y el importe completo de la letra h).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

### `zero_divisor`

```catala
#[test]
declaration scope Test_W2CV07_Coder_Divisor_Cero:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_Divisor_Cero:
  # `taxpayers_sharing_deduction` es una precondición del contrato (>= 1): un cero fuera de
  # dominio se acota a 1 y no llega al denominador (ADR 003 §4.4), así que el reparto no se aplica.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

### `negative_money`

```catala
#[test]
declaration scope Test_W2CV07_Coder_Renta_Anual_Negativa:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_Renta_Anual_Negativa:
  # Una renta anual negativa no es «superior a 8.000 euros» y el ascendiente devenga; la salida es
  # una minoración en cuota y nunca negativa (ADR 003 §4.1), de modo que se cumple «> -$0.01».
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: -$1,000.00
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
  assertion result.ascendants_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_Renta_Declarada_Negativa:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_Renta_Declarada_Negativa:
  # Una renta declarada negativa no es «superior a 1.800 euros»: la regla 2.ª no excluye y el
  # importe sigue siendo positivo.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $3,000.00
       -- files_declaration: true
       -- declaration_income: -$500.00
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
  assertion result.ascendants_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Salida_No_Negativa:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Salida_No_Negativa:
  # La salida de la letra g) es una minoración en cuota: con el coeficiente del art. 4.Cinco más
  # bajo que se puede dar en el dominio del precepto el importe sigue siendo positivo.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0001
  assertion result.disabled_taxpayer_deduction = $0.02
  assertion result.disabled_taxpayer_deduction > -$0.01
```

### `$0` y `$0.01` en las rentas del ascendiente

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Renta_Cero:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Renta_Cero:
  # El extremo inferior del umbral: sin rentas anuales el ascendiente devenga los 197 euros.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Renta_Un_Centimo:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Renta_Un_Centimo:
  # Un céntimo de renta anual, muy por debajo del umbral de 8.000 euros: devenga igual.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0.01
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

## 11. Cruce del ADR 005 §19 y acotación en `$0` del coeficiente

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_66_Grado33_Intelectual_Permanente_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_66_Grado33_Intelectual_Permanente_Devenga:
  # Caso de control del ADR 005 §19: ascendiente de 66 años, grado del 33 % al 65 % acreditado como
  # discapacidad intelectual o mental permanente, coeficiente 1 y sin reparto → 197,00 euros.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1960-06-01|
       -- disability_level: Between33And65
       -- permanent_intellectual_or_mental_disability: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
  assertion result.ascendants_deduction > $196.99
  assertion result.ascendants_deduction < $197.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_66_Grado33_Sin_Intelectual_No_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_66_Grado33_Sin_Intelectual_No_Devenga:
  # El otro lado del caso de control del ADR 005 §19: con 66 años, el grado del 33 % que no es
  # intelectual o mental permanente no da derecho → 0,00 euros.
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1960-06-01|
       -- disability_level: Between33And65
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Ascendiente_66_Grado65_Sin_Intelectual_Devenga:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Ascendiente_66_Grado65_Sin_Intelectual_Devenga:
  # Con 66 años, el grado igual o superior al 65 % da derecho sin necesidad del booleano: el texto
  # admite las dos vías y solo la del 33 % exige que la discapacidad sea intelectual o mental
  # permanente (ADR 005 §19).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1960-06-01|
       -- disability_level: AtLeast65
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
  assertion result.ascendants_deduction > $196.99
  assertion result.ascendants_deduction < $197.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_G_Coeficiente_Negativo_Acotado:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction

scope Test_W2CV07_Coder_G_Coeficiente_Negativo_Acotado:
  # Un coeficiente del art. 4.Cinco negativo está fuera del dominio del precepto (ADR 003 §4.4): la
  # deducción es una minoración en cuota y se acota en `$0.00`, nunca negativa (ADR 003 §4.1 y
  # ADR 005 §19).
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 66
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.disabled_taxpayer_deduction = $0
  assertion result.disabled_taxpayer_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV07_Coder_H_Coeficiente_Negativo_Acotado:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction

scope Test_W2CV07_Coder_H_Coeficiente_Negativo_Acotado:
  # El máximo se aplica a cada sumando decimal de la letra h) antes de la suma: con el coeficiente
  # negativo el ascendiente con derecho aporta 0 y el total es `$0.00` (ADR 003 §4.1 y ADR 005 §19).
  definition result.ascendants equals
    [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction {
       -- ascendant_birth_date: |1946-01-01|
       -- disability_level: None
       -- permanent_intellectual_or_mental_disability: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabited_at_least_half_period: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.ascendants_deduction = $0
  assertion result.ascendants_deduction > -$0.01
```
