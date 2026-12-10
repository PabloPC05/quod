> Using Madrid_taxpayer_and_ascendants_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Coder) — W2-M-02 Mínimo del contribuyente y mínimo por ascendientes con las cuantías autonómicas (arts. 2 y 2 ter)

Los umbrales de este ticket son **edades** (65 y 75 años), no importes que se comparen: las cuantías
de los arts. 2 y 2 ter son sumandos fijos. Cada edad se prueba en los tres puntos enteros `u-1`, `u` y
`u+1` (ADR 003 §1.1, fila «mayor de N años»: el rango de enteros es cerrado), más el extremo inferior
`0` de la edad, y cada cuantía se afirma como el valor exacto que publica el BOE:

- 5.956,65 euros (art. 2 a), mínimo del contribuyente con carácter general);
- 1.234,26 euros (art. 2 b) aumento por más de 65 años y art. 2 ter a) por ascendiente);
- 1.502,58 euros (art. 2 b) aumento adicional por más de 75 años y art. 2 ter b) por ascendiente).

Las fechas de referencia son las del devengo del art. 61.3.ª LIRPF, con casos de fin de mes y de
29 de febrero para el cómputo de la edad (`boundary_dates`), el prorrateo del art. 61.1.ª —incluido
el valor fuera de contrato `taxpayers_sharing_minimum = 0`, que la protección
`Integer.max of 1, …` convierte en un divisor 1 (`zero_divisor`)—, la lista vacía de ascendientes y
la cuantía del art. 61.4.ª para el ascendiente fallecido (ADR 004 §4). La serie final contrasta el
redondeo único de ADR 003 §3.c.1 frente al redondeo por persona.

## Artículo 2. Mínimo del contribuyente (umbrales de edad 65 y 75)

```catala
#[test]
declaration scope Test_Art2_Age_0:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_0:
  # Extremo inferior de la edad: recién nacido el 1 de junio de 2026.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```
```catala
#[test]
declaration scope Test_Art2_Age_64:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_64:
  # u-1 del umbral 65: cumple 65 años el 1 de enero de 2027.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,956.65
```
```catala
#[test]
declaration scope Test_Art2_Age_65:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_65:
  # u del umbral 65: «edad superior a 65 años» son 65 cumplidos o más (ADR 002 y ADR 003 §1.3).
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Art2_Age_66:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_66:
  # u+1 del umbral 65: 5.956,65 + 1.234,26.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Art2_Age_74:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_74:
  # u-1 del umbral 75.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Art2_Age_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_75:
  # u del umbral 75: el aumento de la letra b) del art. 2 es adicional al de 65 años.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```
```catala
#[test]
declaration scope Test_Art2_Age_76:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Age_76:
  # u+1 del umbral 75: 5.956,65 + 1.234,26 + 1.502,58.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,693.49
```
```catala
#[test]
declaration scope Test_Art2_Birthday_On_Accrual_Date:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Birthday_On_Accrual_Date:
  # Fin de mes y aniversario el mismo día del devengo: cumple los 65 exactamente el 31 de
  # diciembre de 2026 y el aumento ya se aplica.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Art2_Accrual_Date_Mid_Year_Month_End:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Accrual_Date_Mid_Year_Month_End:
  # Devengo a 30 de junio (fin de mes de un período distinto del anual): aún no ha cumplido
  # los 75 años, que llegan el 1 de julio.
  definition result.taxpayer_birth_date equals |1951-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```
```catala
#[test]
declaration scope Test_Art2_Leap_Day_Birth:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridTaxpayerPersonalAllowance
scope Test_Art2_Leap_Day_Birth:
  # Nacido el 29 de febrero: el aniversario se recorta al último día de febrero
  # (ADR 003 §2.2) y a 31 de diciembre de 2026 tiene 66 años cumplidos.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $7,190.91
```

## Artículo 2 ter. Mínimo por ascendientes (umbral de edad 75)

```catala
#[test]
declaration scope Test_Art2ter_No_Ascendants:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_No_Ascendants:
  # Frontera inferior 0: sin ascendientes con derecho al mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2ter_Age_0:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Age_0:
  # Extremo inferior de la edad: un ascendiente de meses. La letra a) del art. 2 ter no exige
  # edad mínima; el derecho al mínimo lo depura `Minimo_personal`.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |2026-06-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Art2ter_Age_74:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Age_74:
  # u-1 del umbral 75: solo la cuantía de la letra a).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1952-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Art2ter_Age_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Age_75:
  # u del umbral 75: «mayor de 75 años» son 75 cumplidos o más (ADR 002 y ADR 003 §1.3);
  # 1.234,26 + 1.502,58.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1951-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_Art2ter_Age_76:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Age_76:
  # u+1 del umbral 75.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1950-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_Art2ter_Birthday_On_Accrual_Date:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Birthday_On_Accrual_Date:
  # Fin de mes y aniversario el mismo día: cumple los 75 el 31 de diciembre de 2026, así que
  # el aumento de la letra b) ya se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1951-12-31|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_Art2ter_Two_Ascendants_One_Over_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Two_Ascendants_One_Over_75:
  # Las dos cuantías son por ascendiente y se suman: 2.736,84 del mayor de 75 años más
  # 1.234,26 del otro.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1940-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1960-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $3,971.10
```
```catala
#[test]
declaration scope Test_Art2ter_Prorated_Between_Two_Taxpayers:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Prorated_Between_Two_Taxpayers:
  # Art. 61.1.ª LIRPF: el ascendiente mayor de 75 años se reparte entre dos contribuyentes con
  # derecho; 2.736,84 / 2 = 1.368,42.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1940-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_ascendants_allowance = $1,368.42
```
```catala
#[test]
declaration scope Test_Art2ter_Prorated_Between_Seven_Taxpayers:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Prorated_Between_Seven_Taxpayers:
  # Art. 61.1.ª: cuantía no divisible entre siete contribuyentes; 1.234,26 / 7 = 176,322857…,
  # que se redondea una sola vez al convertir la suma a `money` (ADR 003 §3.c.1).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1952-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 7
     }]
  assertion result.regional_ascendants_allowance = $176.32
```
```catala
#[test]
declaration scope Test_Art2ter_Single_Rounding_Of_The_Total:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Single_Rounding_Of_The_Total:
  # Dos ascendientes mayores de 75 años compartidos por siete contribuyentes. Con el redondeo
  # único de ADR 003 §3.c.1 la suma exacta es 2 × (2.736,84 / 7) = 781,954285…, que da 781,95;
  # redondear por persona daría 2 × 390,98 = 781,96. El céntimo distingue las dos cadenas.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1940-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 7
     };
     Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1938-03-15|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 7
     }]
  assertion result.regional_ascendants_allowance = $781.95
```
```catala
#[test]
declaration scope Test_Art2ter_Zero_Taxpayers_Sharing:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
  # `taxpayers_sharing_minimum` es un entero ≥ 1, precondición del `scope`; este cero es el
  # valor fuera de contrato que fija la clase de entrada `zero_divisor`.
  internal taxpayers_sharing_minimum_guard content integer
scope Test_Art2ter_Zero_Taxpayers_Sharing:
  definition taxpayers_sharing_minimum_guard equals 0
  # El prorrateo se protege con `Integer.max of 1, …`: un divisor 0 no divide por cero y la
  # cuantía del ascendiente queda íntegra.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1952-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: taxpayers_sharing_minimum_guard
     }]
  assertion result.regional_ascendants_allowance = $1,234.26
```
```catala
#[test]
declaration scope Test_Art2ter_Deceased_Over_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Deceased_Over_75:
  # Art. 61.4.ª LIRPF y ADR 004 §4: el ascendiente fallecido computa por 1.150 euros, sin el
  # aumento autonómico de 1.502,58, aunque tuviera más de 75 años al fallecer.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1940-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| }
       -- death_date: Present content |2026-06-30|
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $1,150.00
```
```catala
#[test]
declaration scope Test_Art2ter_Deceased_Under_75:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Deceased_Under_75:
  # Art. 61.4.ª: también sin la cuantía de la letra a) del art. 2 ter cuando el ascendiente
  # fallecido no había cumplido los 75 años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1960-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-01-31| }
       -- death_date: Present content |2026-01-31|
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $1,150.00
```
```catala
#[test]
declaration scope Test_Art2ter_Deceased_And_Living:
  output result scope Madrid_taxpayer_and_ascendants_minimum.MadridAscendantsAllowance
scope Test_Art2ter_Deceased_And_Living:
  # La cuantía del art. 61.4.ª es por persona: 1.150 del ascendiente fallecido más 1.234,26 del
  # que sigue vivo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1960-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-31| }
       -- death_date: Present content |2026-03-31|
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1952-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $2,384.26
```
