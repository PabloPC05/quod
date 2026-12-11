> Using Asturias_taxpayer_and_ascendants_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Coder) — W2-AS-02 Mínimo del contribuyente y mínimo por ascendientes (arts. 2 bis y 2 quater)

Los umbrales de este ticket son **edades** (65 y 75 años), no importes que se comparen: las cuantías
de los arts. 2 bis y 2 quater son sumandos fijos. Como el rango de una edad es de números enteros y
cerrado por los dos extremos (ADR 003 §1.2, punto 4), cada umbral se prueba en `u-1`, `u` y `u+1`
enteros —ADR 003 §1.1, fila «mayor de N años»: `completed_age >= N`—, más el extremo inferior `0` de
la edad, y cada cuantía se afirma como el valor exacto que publica el BOE:

- 6.105,00 euros (art. 2 bis.1, mínimo del contribuyente con carácter general);
- 1.265,00 euros (art. 2 bis.2, aumento por más de 65 años, y art. 2 quater.1 por ascendiente);
- 1.540,00 euros (art. 2 bis.2, aumento adicional por más de 75 años, y art. 2 quater.2).

Las fechas de referencia son las del devengo del art. 61.3.ª LIRPF (`boundary_dates`): un aniversario
que cae el mismo día del devengo, otro que cae el día siguiente y un nacido el 29 de febrero, cuyo
aniversario se recorta al último día de febrero en los años no bisiestos (`Fiscal_types.CompletedAge`).
El prorrateo del art. 61.1.ª se prueba con un divisor que no divide exacto, con dos ascendientes
compartidos —donde el redondeo único final (ADR 003 §3.c.1) difiere del redondeo persona a persona— y
con el valor fuera de contrato `taxpayers_sharing_minimum = 0`, que la protección `Integer.max of (…, 1)`
convierte en divisor 1 (`zero_divisor`). Se cubren la lista vacía y la lista de un solo ascendiente
(`empty_and_singleton_list`) y la cuantía del art. 61.4.ª para el ascendiente fallecido (ADR 004 §4),
que sustituye a la del art. 2 quater y a su aumento.

## Artículo 2 bis. Mínimo del contribuyente (umbrales de edad 65 y 75)

```catala
#[test]
declaration scope Test_Art2bis_Age_0:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_0:
  # Extremo inferior de la edad: recién nacido el 1 de junio de 2026.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_Art2bis_Age_64:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_64:
  # u-1 del umbral 65: cumple 65 años el 1 de enero de 2027.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_Art2bis_Age_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_65:
  # u del umbral 65: «edad superior a 65 años» son 65 cumplidos o más (ADR 002 y ADR 003 §1.3);
  # 6.105,00 + 1.265,00.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_Art2bis_Age_66:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_66:
  # u+1 del umbral 65: sigue en la cuantía del aumento de 65 años.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_Art2bis_Age_74:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_74:
  # u-1 del umbral 75: cumple 75 años el 1 de enero de 2027.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_Art2bis_Age_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_75:
  # u del umbral 75: 6.105,00 + 1.265,00 + 1.540,00; el aumento es «adicional» al de 65 años.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $8,910.00
```
```catala
#[test]
declaration scope Test_Art2bis_Age_76:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Age_76:
  # u+1 del umbral 75.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $8,910.00
```
```catala
#[test]
declaration scope Test_Art2bis_Aniversario_El_Dia_Del_Devengo:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Aniversario_El_Dia_Del_Devengo:
  # boundary_dates: cumple 65 años exactamente el 31 de diciembre, día del devengo; la edad se
  # computa «en la fecha de devengo» (art. 61.3.ª LIRPF) e incluye el aniversario de ese día.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_Art2bis_Aniversario_El_Dia_Anterior:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Aniversario_El_Dia_Anterior:
  # boundary_dates: período impositivo inferior al año natural por fallecimiento (art. 13.2
  # LIRPF): el devengo es el 30 de diciembre y los 75 años se cumplen el 31, así que aún son 74.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_Art2bis_Nacido_29_Febrero:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Nacido_29_Febrero:
  # boundary_dates: nacido el 29 de febrero de 1960; en 2026 (no bisiesto) el aniversario se
  # recorta al 28 de febrero (`Fiscal_types.CompletedAge`) y ese día ya tiene 66 años.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_minimum = $7,370.00
```
```catala
#[test]
declaration scope Test_Art2bis_Devengo_Antes_Del_Aniversario_De_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Devengo_Antes_Del_Aniversario_De_65:
  # boundary_dates: devengo el 28 de febrero y 65 años el 1 de marzo; con 64 cumplidos no hay
  # aumento. Es el caso espejo del anterior, comprobado el día anterior al aniversario.
  definition result.taxpayer_birth_date equals |1961-03-01|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_minimum = $6,105.00
```
```catala
#[test]
declaration scope Test_Art2bis_Devengo_El_Dia_Del_Aniversario_De_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasTaxpayerMinimum
scope Test_Art2bis_Devengo_El_Dia_Del_Aniversario_De_65:
  # boundary_dates: mismo devengo, 28 de febrero, con el aniversario de 65 años ese mismo día.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_minimum = $7,370.00
```

## Artículo 2 quater. Mínimo por ascendientes (umbral 75 y listas)

```catala
#[test]
declaration scope Test_Art2quater_Lista_Vacia:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Lista_Vacia:
  # empty_and_singleton_list: sin ascendientes con derecho no hay mínimo que sumar.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Art2quater_Un_Ascendiente_65:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Un_Ascendiente_65:
  # empty_and_singleton_list: lista de un solo ascendiente; «mayor de 65 años» son 65 cumplidos
  # (ADR 002), la edad mínima con derecho al mínimo del art. 2 quater.1.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1961-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Art2quater_Un_Ascendiente_74:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Un_Ascendiente_74:
  # u-1 del umbral 75: cumple 75 años el 1 de enero de 2027.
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
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Art2quater_Un_Ascendiente_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Un_Ascendiente_75:
  # u del umbral 75: 1.265,00 + 1.540,00 (art. 2 quater.1 y 2).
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
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_Art2quater_Un_Ascendiente_76:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Un_Ascendiente_76:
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
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_Art2quater_Aniversario_El_Dia_Del_Devengo:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Aniversario_El_Dia_Del_Devengo:
  # boundary_dates: el ascendiente cumple 75 años el mismo día del devengo (art. 61.3.ª LIRPF).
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
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_Art2quater_Aniversario_Despues_Del_Devengo:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Aniversario_Despues_Del_Devengo:
  # boundary_dates: devengo el 30 de diciembre y 75 años el 31; aún son 74.
  definition result.accrual_date equals |2026-12-30|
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
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Art2quater_Dos_Ascendientes:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Dos_Ascendientes:
  # Dos ascendientes, uno por debajo del umbral y otro por encima: 1.265,00 + 2.805,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1958-01-01|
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
  assertion result.regional_ascendants_allowance = $4,070.00
```
```catala
#[test]
declaration scope Test_Art2quater_Prorrateo_Tres_Contribuyentes:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Prorrateo_Tres_Contribuyentes:
  # Art. 61.1.ª LIRPF: un ascendiente de 70 años compartido por tres contribuyentes.
  # 1.265,00 / 3 = 421,6666… y un solo redondeo final: $421.67.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1956-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 3
     }]
  assertion result.regional_ascendants_allowance = $421.67
```
```catala
#[test]
declaration scope Test_Art2quater_Prorrateo_Redondeo_Unico:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Prorrateo_Redondeo_Unico:
  # Dos ascendientes de 70 años, cada uno compartido por tres contribuyentes: la suma se lleva
  # en `decimal` y se redondea una vez (2.530,00 / 3 = 843,3333…), no persona a persona, que
  # daría 421,67 + 421,67 = 843,34 (ADR 003 §3.c.1 y §3.d.1).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1956-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 3
     };
     Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1956-06-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 3
     }]
  assertion result.regional_ascendants_allowance = $843.33
```
```catala
#[test]
declaration scope Test_Art2quater_Divisor_Fuera_De_Contrato:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Divisor_Fuera_De_Contrato:
  # zero_divisor: `taxpayers_sharing_minimum` es un entero ≥ 1 por contrato; un 0 está fuera de
  # dominio y `Integer.max of (…, 1)` evita la división por cero sin cambiar el importe.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1956-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 0
     }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Art2quater_Fallecido_Mayor_De_75:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Fallecido_Mayor_De_75:
  # Art. 61.4.ª LIRPF y ADR 004 §4: el ascendiente fallecido computa por 1.150 euros anuales, no
  # por los 1.265 del art. 2 quater ni por su aumento de 75 años (aquí tendría 77).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1949-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-01| }
       -- death_date: Present content |2026-03-01|
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_ascendants_allowance = $1,150.00
```
```catala
#[test]
declaration scope Test_Art2quater_Fallecido_Prorrateado:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Fallecido_Prorrateado:
  # Art. 61.4.ª y art. 61.1.ª: la cuantía de 1.150 euros también se prorratea por persona.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1949-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-01| }
       -- death_date: Present content |2026-03-01|
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_ascendants_allowance = $575.00
```
```catala
#[test]
declaration scope Test_Art2quater_Fallecido_Y_Vivo:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Fallecido_Y_Vivo:
  # La sustitución del art. 61.4.ª es por persona: el fallecido computa 1.150,00 y el vivo de 76
  # años 2.805,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1949-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-01| }
       -- death_date: Present content |2026-03-01|
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Ascendant {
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
  assertion result.regional_ascendants_allowance = $3,955.00
```
```catala
#[test]
declaration scope Test_Art2quater_Suma_De_Cuantias_Frontera:
  output result scope Asturias_taxpayer_and_ascendants_minimum.AsturiasAscendantsMinimum
scope Test_Art2quater_Suma_De_Cuantias_Frontera:
  # Las dos cuantías del artículo en el mismo caso: uno de 65 años (u del umbral, 1.265,00) y uno
  # de 75 (u del umbral, 2.805,00), cada uno con contribuyentes distintos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
    [Minimo_personal.Ascendant {
       -- ascendant_birth_date: |1961-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- non_exempt_annual_income: $8,000.00
       -- files_declaration: false
       -- declaration_income: $0
       -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| }
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 2
     };
     Minimo_personal.Ascendant {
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
  assertion result.regional_ascendants_allowance = $3,437.50
```
