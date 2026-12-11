> Using Valencia_cultural_and_music_deductions

# Tests de frontera — W2-CV-18. Deducción por abonos culturales y por gastos de fomento y formación musical (art. 4.Uno.x, 4.Uno.ae)

Los importes esperados están calculados a mano desde el texto del BOE, sin ejecutar el módulo.

- `ValenciaCulturalVoucherDeduction` (letra x): `21 % × min(gasto; 165,00)` solo si la suma de la
  base liquidable general y del ahorro es **inferior** a 50.000,00 euros; en el importe exacto y por
  encima, la deducción es cero (umbral estricto `<`, ADR 003 §1.1).
- `ValenciaMusicalEducationDeduction` (letra ae): `min(gasto / contribuyentes; 150,00 ×
  coeficiente)` cuando se cumple el requisito de renta; el tope de 150 euros es por contribuyente y
  no se divide, y el coeficiente del art. 4.Cinco minora el **límite** y no el resultado (ADR 005
  §12). Sin el requisito de renta, cero.

La cadena se arrastra en `decimal` y se redondea una sola vez al céntimo al convertirla a `money`
(ADR 003 §3.d.1).

Clases de entrada del ticket: `negative_money` —un gasto negativo no puede convertirse en una
minoración negativa, así que la base se acota en `$0` (ADR 003 §4.1)— y `zero_divisor` —el número
de contribuyentes que comparten la deducción es un divisor que se blinda con `Integer.max of (n,
1)`; con `0` el módulo reparte como si fuera un solo contribuyente—. Los umbrales de renta de
60.000, 54.000, 78.000 y 72.000 euros los calcula `Valencia_deduction_limits` (`W2-CV-03`); aquí
llegan resueltos como `high_income_limit_met` y `high_income_deduction_coefficient`, y los casos de
`$59,999.99`, `$60,000.00`, `$60,000.01`, `$71,999.99`, `$72,000.00`, `$72,000.01`, `$77,999.99`,
`$78,000.00` y `$78,000.01` se cubren en el ticket que los publica. En este módulo se prueba el
contrato: el booleano que cierra el derecho y el coeficiente 0,0 del importe exacto del techo.

## Letra x) — abonos culturales: el umbral de los 50.000 euros

```catala
#[test]
declaration scope Test_W2CV18_X_Gasto_Cero_Sin_Deduccion:
  # Art. 4.Uno.x): sin gasto no hay importe sobre el que aplicar el 21 por 100.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Gasto_Cero_Sin_Deduccion:
  definition result.culture_voucher_amount equals $0
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV18_X_Gasto_Un_Centimo_Sin_Deduccion:
  # El 21 % de un céntimo son 0,0021 euros: no alcanza el céntimo y la deducción es cero.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Gasto_Un_Centimo_Sin_Deduccion:
  definition result.culture_voucher_amount equals $0.01
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV18_X_Tipo_21_Por_Cien:
  # 21 % × 100,00 = 21,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Tipo_21_Por_Cien:
  definition result.culture_voucher_amount equals $100.00
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $21.00
```

```catala
#[test]
declaration scope Test_W2CV18_X_Renta_U_Menos_Conserva_El_Derecho:
  # «rentas inferiores a 50.000 €»: 49.999,99 euros son inferiores y la deducción se aplica.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Renta_U_Menos_Conserva_El_Derecho:
  definition result.culture_voucher_amount equals $100.00
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $21.00
```

```catala
#[test]
declaration scope Test_W2CV18_X_Renta_U_Exacta_No_Hay_Deduccion:
  # «inferiores a» es `<` (ADR 003 §1.1): a los 50.000,00 euros exactos ya no hay derecho.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Renta_U_Exacta_No_Hay_Deduccion:
  definition result.culture_voucher_amount equals $100.00
  definition result.combined_taxable_base equals $50,000.00
  assertion result.cultural_voucher_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV18_X_Renta_U_Mas_No_Hay_Deduccion:
  # Un céntimo por encima del umbral confirma que el corte es estricto y no `<=`.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Renta_U_Mas_No_Hay_Deduccion:
  definition result.culture_voucher_amount equals $100.00
  definition result.combined_taxable_base equals $50,000.01
  assertion result.cultural_voucher_deduction = $0.00
```

## Letra x) — la base máxima de 165 euros

```catala
#[test]
declaration scope Test_W2CV18_X_Base_Maxima_U_Menos:
  # 21 % × 164,99 = 34,6479 → 34,65 (un solo redondeo al céntimo).
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Base_Maxima_U_Menos:
  definition result.culture_voucher_amount equals $164.99
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_W2CV18_X_Base_Maxima_U:
  # «La base máxima ... será de 165 €»: 21 % × 165,00 = 34,65.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Base_Maxima_U:
  definition result.culture_voucher_amount equals $165.00
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_W2CV18_X_Base_Maxima_U_Mas:
  # 165,01 euros superan la base máxima: la deducción sigue topada en 21 % × 165,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Base_Maxima_U_Mas:
  definition result.culture_voucher_amount equals $165.01
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_W2CV18_X_Base_Maxima_Muerde:
  # Un gasto muy superior a 165,00 euros no aumenta la deducción: 21 % × 165,00 = 34,65.
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Base_Maxima_Muerde:
  definition result.culture_voucher_amount equals $1,000.00
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $34.65
```

```catala
#[test]
declaration scope Test_W2CV18_X_Gasto_Negativo_Sin_Deduccion:
  # Clase `negative_money`: el 21 % de un gasto negativo restaría de la cuota; la base se acota en
  # `$0` (ADR 003 §4.1).
  output result scope Valencia_cultural_and_music_deductions.ValenciaCulturalVoucherDeduction
scope Test_W2CV18_X_Gasto_Negativo_Sin_Deduccion:
  definition result.culture_voucher_amount equals -$100.00
  definition result.combined_taxable_base equals $49,999.99
  assertion result.cultural_voucher_deduction = $0.00
```

## Letra ae) — fomento y formación musical: el gasto y el límite de 150 euros

```catala
#[test]
declaration scope Test_W2CV18_Ae_Gasto_Cero_Sin_Deduccion:
  # Sin gasto satisfecho no hay base que topar.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Gasto_Cero_Sin_Deduccion:
  definition result.musical_expenses_amount equals $0
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Gasto_Un_Centimo:
  # La letra deduce la cantidad satisfecha, no un porcentaje: un céntimo da un céntimo.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Gasto_Un_Centimo:
  definition result.musical_expenses_amount equals $0.01
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Gasto_Sin_Tope:
  # 100,00 euros no alcanzan el límite de 150: se deducen íntegros.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Gasto_Sin_Tope:
  definition result.musical_expenses_amount equals $100.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Limite_U_Menos:
  # 149,99 euros quedan por debajo del límite de 150.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Limite_U_Menos:
  definition result.musical_expenses_amount equals $149.99
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Limite_U:
  # «con el límite de 150 euros»: 150,00 exactos se deducen íntegros.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Limite_U:
  definition result.musical_expenses_amount equals $150.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Limite_U_Mas:
  # 150,01 euros se topan en 150,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Limite_U_Mas:
  definition result.musical_expenses_amount equals $150.01
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Limite_Muerde:
  # 300,00 euros de gasto no superan el tope de 150,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Limite_Muerde:
  definition result.musical_expenses_amount equals $300.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Gasto_Negativo_Sin_Deduccion:
  # Clase `negative_money`: un gasto negativo no puede restar de la cuota (ADR 003 §4.1).
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Gasto_Negativo_Sin_Deduccion:
  definition result.musical_expenses_amount equals -$100.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

## Letra ae) — el requisito de renta (contrato con `W2-CV-03`)

```catala
#[test]
declaration scope Test_W2CV18_Ae_Sin_Requisito_De_Renta:
  # Número 2.º: si la suma de bases supera el techo, `high_income_limit_met` llega a false y no hay
  # deducción. Los cuatro umbrales de renta son de `W2-CV-03`: techo $60,000.00 individual y
  # $78,000.00 conjunta, suelo de minoración $54,000.00 y $72,000.00; sus fronteras completas
  # —$59,999.99, $60,000.00, $60,000.01, $71,999.99, $72,000.00, $72,000.01, $77,999.99,
  # $78,000.00 y $78,000.01— se prueban en el ticket que los publica. Aquí se comprueba el efecto
  # del booleano: por encima del techo no hay deducción.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Sin_Requisito_De_Renta:
  definition result.musical_expenses_amount equals $100.00
  definition result.high_income_limit_met equals false
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Coeficiente_Cero_En_El_Techo:
  # En el importe exacto del techo de renta el coeficiente del art. 4.Cinco vale 0,0 y el límite
  # minorado de 150,00 euros deja la deducción en cero aunque haya gasto.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Coeficiente_Cero_En_El_Techo:
  definition result.musical_expenses_amount equals $300.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $0.00
```

## Letra ae) — el coeficiente minora el límite, no el resultado (ADR 005 §12)

```catala
#[test]
declaration scope Test_W2CV18_Ae_Coeficiente_Minora_El_Limite:
  # Con coeficiente 0,5 el límite de 150,00 pasa a 75,00: min(300,00; 75,00) = 75,00, no
  # min(300,00; 150,00) × 0,5 = 75,00 solo por coincidencia de los importes elegidos.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Coeficiente_Minora_El_Limite:
  definition result.musical_expenses_amount equals $300.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Coeficiente_Intermedio_Sobrepasa_El_Gasto:
  # Con coeficiente 0,5 y un gasto de 60,00 euros manda el gasto: min(60,00; 75,00) = 60,00. Si el
  # coeficiente minorara el resultado ya topado, daría min(60,00; 150,00) × 0,5 = 30,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Coeficiente_Intermedio_Sobrepasa_El_Gasto:
  definition result.musical_expenses_amount equals $60.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.musical_education_deduction = $60.00
```

## Letra ae) — el reparto entre declarantes (número 3.º) y el divisor blindado

```catala
#[test]
declaration scope Test_W2CV18_Ae_Dos_Declarantes_Reparten_La_Base:
  # «la base de la deducción se prorrateará entre ellos por partes iguales»: 200,00 / 2 = 100,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Dos_Declarantes_Reparten_La_Base:
  definition result.musical_expenses_amount equals $200.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.musical_education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_El_Limite_No_Se_Divide:
  # «El límite de deducción se establecerá por contribuyente»: 400,00 / 2 = 200,00 de base, pero el
  # tope sigue siendo 150,00 para cada uno y muerde en 150,00.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_El_Limite_No_Se_Divide:
  definition result.musical_expenses_amount equals $400.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.musical_education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CV18_Ae_Divisor_Cero_Blindado:
  # Clase `zero_divisor`: el número de contribuyentes es el divisor del reparto y se blinda con
  # `Integer.max of (n, 1)`; con 0 el módulo reparte como si fuera un solo contribuyente.
  output result scope Valencia_cultural_and_music_deductions.ValenciaMusicalEducationDeduction
scope Test_W2CV18_Ae_Divisor_Cero_Blindado:
  definition result.musical_expenses_amount equals $100.00
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.musical_education_deduction = $100.00
```
