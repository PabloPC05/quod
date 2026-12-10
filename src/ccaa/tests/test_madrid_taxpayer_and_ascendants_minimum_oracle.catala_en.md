> Using Madrid_taxpayer_and_ascendants_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-M-02 Mínimo del contribuyente y mínimo por ascendientes con las cuantías autonómicas (arts. 2 y 2 ter)

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto
fijado de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, commit
`3541f55f01fc55603cde3709eb2757139a51af09`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests.

## Cuentas de partida

Texto de los artículos (cita literal):

- Art. 2 a): «El mínimo del contribuyente será, con carácter general, de 5.956,65 euros anuales.»
- Art. 2 b): «Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en
  1.234,26 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará
  **adicionalmente** en 1.502,58 euros anuales.»
- Art. 2 ter a): «1.234,26 euros anuales.» (por ascendiente)
- Art. 2 ter b): «Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra
  anterior se aumentará en 1.502,58 euros anuales.»

Los dos artículos dicen «en sustitución de los establecidos en el artículo 57» y «en sustitución de
los establecidos en el artículo 59» de la LIRPF: la cuantía autonómica **sustituye**, no se suma a
la estatal. Por eso el mínimo general es $5,956.65 y no $5,550 + $5,956.65.

Aritmética a mano:

| Concepto | Cálculo | Importe |
| :--- | :--- | ---: |
| Contribuyente, hasta 64 años | 5.956,65 | $5,956.65 |
| Contribuyente, 65 a 74 años | 5.956,65 + 1.234,26 | $7,190.91 |
| Contribuyente, 75 o más años | 5.956,65 + 1.234,26 + 1.502,58 | $8,693.49 |
| Ascendiente hasta 74 años | 1.234,26 | $1,234.26 |
| Ascendiente de 75 o más años | 1.234,26 + 1.502,58 | $2,736.84 |

Fronteras: la palabra «adicionalmente» del art. 2 b) hace acumulativo el aumento de 75 sobre el de
65, de modo que el segundo tramo arrastra los dos incrementos. Las edades se comparan con la edad
cumplida a la fecha de devengo (art. 61.3.ª LIRPF) y «superior a 65» y «mayor de 75» se modelan
como `completed_age >= 65` y `completed_age >= 75` (ADR 002 y ADR 003 §1.3): el año exacto cumple.
Cada umbral se prueba por tanto en `u-1`, `u` y `u+1`, más el punto `0` del umbral de edad.

Los umbrales en dinero del ticket ($5,956.65, $1,234.26 y $1,502.58) son **cuantías legales, no
umbrales de entrada**: la ley no condiciona ningún resultado a superarlos, así que su frontera no
tiene `u-0.01` que probar. La prueba de que no se confunden entre sí es que cada escenario aísla
una sola condición (edad) y el importe esperado identifica sin ambigüedad qué cuantía se aplicó:
$5,956.65, $7,190.91 y $8,693.49 son tres resultados distintos y ninguna combinación de sumas
parciales reproduce otro.

El prorrateo del art. 61.1.ª se prueba por persona (art. 61.1.ª, primer párrafo): cada ascendiente
llega con su `taxpayers_sharing_minimum`, y la división se hace en `decimal` con un solo redondeo
por importe legal (ADR 003 §3.c.1 y §3.d.1). Los casos con división exacta usan 1/2, 1/3 y 1/4;
el caso 1/7 (176,322857… → $176.32) existe justamente para fijar el redondeo único.

La lista `allowance_generating_ascendants` llega ya depurada por `Minimo_personal`
(convivencia y rentas del art. 59.1 y declaración del art. 61.2.ª). Ningún escenario de este
fichero prueba ese filtrado: solo las cuantías autonómicas, el prorrateo y el art. 61.4.ª.

## Artículo 2 a) — cuantía general y punto 0 del umbral de edad

```catala
#[test]
declaration scope Test_Madrid_Art2a_Age_0:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2a_Age_0:
  # Punto 0 del umbral de edad: nacido el mismo día del devengo, 0 años cumplidos.
  definition result.taxpayer_birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```
```catala
#[test]
declaration scope Test_Madrid_Art2a_Age_1:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2a_Age_1:
  # Un año cumplido: sigue en la cuantía general (art. 2 a).
  definition result.taxpayer_birth_date equals |2025-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```
```catala
#[test]
declaration scope Test_Madrid_Art2a_Age_64:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2a_Age_64:
  # u-1 del umbral 65: 5.956,65 sin ningún aumento.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```

## Artículo 2 b) — umbral 65 años

```catala
#[test]
declaration scope Test_Madrid_Art2b_Age_65:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Age_65:
  # u del umbral 65: 5.956,65 + 1.234,26 = 7.190,91 (ADR 002: el año exacto cumple).
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Age_66:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Age_66:
  # u+1 del umbral 65: el aumento no cambia por encima del umbral.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```

## Artículo 2 b) — umbral 75 años (el aumento es adicional)

```catala
#[test]
declaration scope Test_Madrid_Art2b_Age_74:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Age_74:
  # u-1 del umbral 75: sigue sin el aumento de 1.502,58.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Age_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Age_75:
  # u del umbral 75: 5.956,65 + 1.234,26 + 1.502,58 = 8.693,49. «Adicionalmente» acumula.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Age_76:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Age_76:
  # u+1 del umbral 75.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Age_100:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Age_100:
  # Techo de la escalera de edades: no hay un tercer aumento.
  definition result.taxpayer_birth_date equals |1926-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```

## Artículo 2 b) — fronteras de fecha (el día del aniversario es el que cambia el importe)

```catala
#[test]
declaration scope Test_Madrid_Art2b_Day_Before_65:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Day_Before_65:
  # Nacido el 31-12-1961 y devengo el 30-12-2026: 64 cumplidos, sin aumento (art. 61.3.ª).
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_On_65th_Birthday:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_On_65th_Birthday:
  # El mismo contribuyente, devengado el 31-12-2026: cumple 65 y pasa a 7.190,91.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Day_Before_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Day_Before_75:
  # Nacido el 31-12-1951 y devengo el 30-12-2026: 74 cumplidos, sin el aumento de 75.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_On_75th_Birthday:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_On_75th_Birthday:
  # El mismo contribuyente, devengado el 31-12-2026: cumple 75 y pasa a 8.693,49.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Month_End_Day_Before_65:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Month_End_Day_Before_65:
  # Nacido el 28-02-1961 (fin de mes) y devengo el 27-02-2026: 64 cumplidos.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_Month_End_On_65th_Birthday:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_Month_End_On_65th_Birthday:
  # Devengo el 28-02-2026: cumple 65 y aplica el aumento.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_29_February_Day_Before:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_29_February_Day_Before:
  # Nacido el 29-02-1960 (año bisiesto). En 2026, no bisiesto, el aniversario se recorta al
  # 28-02 (ADR 003 §2.2): el 27-02-2026 todavía tiene 65 cumplidos.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_29_February_On_Anniversary:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_29_February_On_Anniversary:
  # El 28-02-2026 cumple 66: el año se cumple el último día de febrero, no el 01-03.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Madrid_Art2b_29_February_Age_74:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Madrid_Art2b_29_February_Age_74:
  # Nacido el 29-02-1952: en 2026 tiene 74 cumplidos (recorte al 28-02), no 75.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```

## Artículo 2 ter a) — 1.234,26 euros por ascendiente

```catala
#[test]
declaration scope Test_Madrid_Art2ter_No_Ascendants:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_No_Ascendants:
  # Frontera inferior: lista vacía, ningún ascendiente con derecho al mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_Single_Under_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Single_Under_75:
  # Lista de un solo elemento, ascendiente de 70 años: 1.234,26 sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_Age_74:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Age_74:
  # u-1 del umbral 75 del art. 2 ter b).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_Age_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Age_75:
  # u del umbral 75: 1.234,26 + 1.502,58 = 2.736,84 (ADR 002: el año exacto cumple).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_Age_76:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Age_76:
  # u+1 del umbral 75.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_Two_Ascendants_Mixed:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Two_Ascendants_Mixed:
  # 1.234,26 (70 años) + 2.736,84 (76 años) = 3.971,10. Lista de dos elementos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,971.10
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_Three_Ascendants_All_Over_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Three_Ascendants_All_Over_75:
  # 2.736,84 × 3 = 8.210,52: el aumento del art. 2 ter b) es por cada ascendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $8,210.52
```

## Artículo 2 ter b) — fronteras de fecha del umbral 75

```catala
#[test]
declaration scope Test_Madrid_Art2ter_Day_Before_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Day_Before_75:
  # Nacido el 31-12-1951, devengo el 30-12-2026: 74 cumplidos, sin aumento.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_On_75th_Birthday:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_On_75th_Birthday:
  # Devengo el 31-12-2026: cumple 75 y pasa a 2.736,84.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_Madrid_Art2ter_29_February_Age_74:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_29_February_Age_74:
  # Nacido el 29-02-1952: en 2026 el aniversario se recorta al 28-02 y cumple 74, no 75.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
```

## Artículo 61.1.ª — prorrateo por persona, con un solo redondeo

```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Two_Under_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_Sharing_Two_Under_75:
  # 1.234,26 / 2 = 617,13 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $617.13
```
```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Two_Over_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_Sharing_Two_Over_75:
  # (1.234,26 + 1.502,58) / 2 = 2.736,84 / 2 = 1.368,42: el aumento también se prorratea,
  # porque el art. 61.1.ª divide «el mínimo» del ascendiente, no la cuantía base.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $1,368.42
```
```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Three_Over_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_Sharing_Three_Over_75:
  # 2.736,84 / 3 = 912,28 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $912.28
```
```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Per_Person:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_Sharing_Per_Person:
  # El prorrateo es por persona: 1.234,26 / 2 = 617,13 y 2.736,84 / 4 = 684,21. Total 1.301,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_ascendants_allowance = $1,301.34
```
```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Seven_Single_Rounding:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_Sharing_Seven_Single_Rounding:
  # 1.234,26 / 7 = 176,322857… → 176,32 con un solo redondeo al céntimo (ADR 003 §3.c.1 y §3.d.1).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_ascendants_allowance = $176.32
```
```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Zero_Clamped_To_One:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
  internal sharing_divisor content integer

scope Test_Madrid_Art61_Sharing_Zero_Clamped_To_One:
  # Un 0 está fuera de la precondición del scope (entero ≥ 1) y se acota a 1: no hay división
  # por cero ni un importe negativo, y el ascendiente computa por su cuantía íntegra.
  definition sharing_divisor equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Madrid_Art61_Sharing_Negative_Clamped_To_One:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
  internal sharing_divisor content integer

scope Test_Madrid_Art61_Sharing_Negative_Clamped_To_One:
  # Un divisor negativo tampoco está en el contrato: se acota a 1 y no invierte el signo del
  # importe.
  definition sharing_divisor equals -3
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_ascendants_allowance = $1,234.26
```

## Artículo 61.4.ª — ascendiente fallecido (ADR 004 §4)

```catala
#[test]
declaration scope Test_Madrid_Art61_4_Deceased_Over_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_4_Deceased_Over_75:
  # Fallecido el 15-03-2026 con 75 años: el art. 61.4.ª sustituye la cuantía del art. 59 por
  # 1.150 euros anuales, sin el aumento autonómico de 1.502,58 (ADR 004 §4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-15| } -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Madrid_Art61_4_Deceased_Under_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_4_Deceased_Under_75:
  # Fallecido el 30-06-2026 con 70 años: 1.150 euros, no 1.234,26.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Madrid_Art61_4_Deceased_Sharing_Two:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_4_Deceased_Sharing_Two:
  # 1.150 / 2 = 575,00: el prorrateo del art. 61.1.ª se aplica sobre la cuantía del art. 61.4.ª.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575
```
```catala
#[test]
declaration scope Test_Madrid_Art61_4_Deceased_And_Living:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art61_4_Deceased_And_Living:
  # 1.150 (fallecido) + 2.736,84 (vivo de 76 años) = 3.886,84.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,886.84
```

## Clases de entrada — importes negativos

```catala
#[test]
declaration scope Test_Madrid_Art2ter_Negative_Income_Literal:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Madrid_Art2ter_Negative_Income_Literal:
  # Importe negativo literal en los datos de rentas del ascendiente. El scope no filtra (la
  # depuración es de Minimo_personal), así que la cuantía no cambia: 1.234,26.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
