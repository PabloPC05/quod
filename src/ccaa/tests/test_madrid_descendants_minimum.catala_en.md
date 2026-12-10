> Using Madrid_descendants_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Coder) — W2-M-03 Mínimo por descendientes con las cuantías autonómicas (art. 2 bis)

Los umbrales de este ticket son cuatro **cuantías de escala** —2.575,85, 2.897,83, 4.400 y 4.950
euros— más el aumento de 3.005,16 euros, que son sumandos fijos que el módulo publica, y una **edad**,
los tres años del último párrafo del art. 2 bis. Cada cuantía se afirma como el valor exacto que
publica el BOE y la edad se prueba en los tres puntos enteros `2`, `3` y `4` (ADR 003 §1.1: el rango de
enteros de «menor de N años» es abierto por arriba, así que el punto que cambia de lado es `N`) más el
extremo inferior `0` (recién nacido a la fecha de devengo).

El ordinal del art. 2 bis no tiene criterio legal de ordenamiento: es el de la lista que aporta el
llamador (decisión 2 del módulo), así que la escala se fija con listas de uno, dos, tres, cuatro y
cinco descendientes, que son los cinco tramos del artículo. Las fechas de referencia son las del
devengo del art. 61.3.ª LIRPF, con casos de fin de mes y de 29 de febrero para el cómputo de la edad
(`boundary_dates`), el prorrateo del art. 61.1.ª —incluido el valor fuera de contrato
`taxpayers_sharing_minimum = 0`, que la protección `Integer.max of 1, …` convierte en un divisor 1
(`zero_divisor`)— y la lista vacía frente a la de un solo descendiente (`empty_and_singleton_list`).
La cuantía del art. 61.4.ª LIRPF para el descendiente fallecido (ADR 004 §4) se prueba por persona y
prorrateada, y la serie final contrasta el redondeo único de ADR 003 §3.c.1 frente al redondeo por
persona.

## Artículo 2 bis. Escala de las letras a) a d)

```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_No_Descendants:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_No_Descendants:
  # Frontera inferior 0: sin descendientes con derecho al mínimo no hay importe que sustituir.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0.00
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_First_Descendant_Singleton:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_First_Descendant_Singleton:
  # Lista de un solo descendiente: letra a) del art. 2 bis, 2.575,85 euros anuales. El
  # descendiente tiene seis años, así que no hay aumento del último párrafo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Second_Descendant:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Second_Descendant:
  # Letra b): 2.897,83 euros por el segundo. La suma de la letra a) y de la b) es 5.473,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $5,473.68
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Third_Descendant:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Third_Descendant:
  # Letra c): 4.400 euros por el tercero. 2.575,85 + 2.897,83 + 4.400 = 9.873,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2016-02-15|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $9,873.68
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Fourth_Descendant:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Fourth_Descendant:
  # Letra d): 4.950 euros por el cuarto, que es el primer tramo de «cuarto y siguientes».
  # 9.873,68 + 4.950 = 14.823,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2014-01-20|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2016-02-15|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $14,823.68
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Fifth_Descendant_Fourth_And_Following:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Fifth_Descendant_Fourth_And_Following:
  # El quinto y siguientes repiten los 4.950 euros de la letra d): 14.823,68 + 4.950 = 19.773,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2012-07-11|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2014-01-20|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2016-02-15|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $19,773.68
```

## Artículo 2 bis, último párrafo. «menor de tres años» (umbral de edad 3)

```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Age_0:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Age_0:
  # Extremo inferior de la edad: recién nacido el mismo día del devengo. El aumento del
  # último párrafo es de 3.005,16 euros: 2.575,85 + 3.005,16 = 5.581,01.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2026-12-31|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Age_2_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Age_2_Under_Three:
  # u-1 del umbral 3: cumple los tres años el 1 de enero de 2027, así que a la fecha de
  # devengo tiene dos y el aumento se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2024-01-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Age_3_Exactly_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Age_3_Exactly_Three:
  # u del umbral 3: los cumple el mismo día del devengo. «menor de tres años» exige que no
  # los haya cumplido (ADR 003 §1.3), así que el aumento ya no se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2023-12-31|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Age_4_Over_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Age_4_Over_Three:
  # u+1 del umbral 3: cuatro años cumplidos a la fecha de devengo, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2022-12-31|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Leap_Day_Birth:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Leap_Day_Birth:
  # Nacido el 29 de febrero: el aniversario se recorta al último día de febrero (ADR 003
  # §2.2) y a 31 de diciembre de 2026 tiene dos años cumplidos, así que el aumento se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2024-02-29|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Month_End_Birth_Three_Years:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Month_End_Birth_Three_Years:
  # Nacido el último día de febrero de 2023: cumple los tres años el 28 de febrero de 2026,
  # antes del devengo, y el aumento no procede.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2023-02-28|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art2bis_Increase_In_Fourth_Slot:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art2bis_Increase_In_Fourth_Slot:
  # El aumento es de la cuantía del ordinal que corresponda: en el tramo «cuarto y
  # siguientes» la cuantía es 4.950 + 3.005,16 = 7.955,16, y el total de los cuatro
  # descendientes 2.575,85 + 2.897,83 + 4.400 + 7.955,16 = 17.828,84.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2014-01-20|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2016-02-15|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2024-06-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $17,828.84
```

## Artículo 61.1.ª LIRPF. Prorrateo y redondeo único

```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_1_Single_Descendant_Shared_By_Two:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art61_1_Single_Descendant_Shared_By_Two:
  # Un descendiente compartido por dos contribuyentes: 2.575,85 / 2 = 1.287,925, que se
  # redondea al céntimo más próximo y no al inferior.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_descendants_allowance = $1,287.93
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_1_Single_Rounding_Of_The_Total:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art61_1_Single_Rounding_Of_The_Total:
  # Dos descendientes compartidos por dos contribuyentes cada uno. Con el redondeo único de
  # ADR 003 §3.c.1 la suma exacta es 1.287,925 + 1.448,915 = 2.736,84; redondear por persona
  # daría 1.287,93 + 1.448,92 = 2.736,85. El céntimo distingue las dos cadenas.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 2
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_descendants_allowance = $2,736.84
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_1_Zero_Taxpayers_Sharing:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
  # `taxpayers_sharing_minimum` es un entero ≥ 1, precondición del `scope`; este cero es el
  # valor fuera de contrato que fija la clase de entrada `zero_divisor`.
  internal taxpayers_sharing_minimum_guard content integer
scope Test_W2M03_Coder_Art61_1_Zero_Taxpayers_Sharing:
  definition taxpayers_sharing_minimum_guard equals 0
  # El prorrateo se protege con `Integer.max of 1, …`: un divisor 0 no divide por cero y la
  # cuantía del descendiente queda íntegra.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: taxpayers_sharing_minimum_guard
     }]
  assertion result.regional_descendants_allowance = $2,575.85
```

## Artículo 61.4.ª LIRPF. Descendiente fallecido (ADR 004 §4)

```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_4_Deceased_Descendant:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art61_4_Deceased_Descendant:
  # El descendiente fallecido computa por 2.400 euros anuales, no por los 2.575,85 de la
  # letra a) del art. 2 bis, porque Madrid no fija cuantía propia para ese supuesto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Present content |2026-03-31|
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_4_Deceased_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art61_4_Deceased_Under_Three:
  # El art. 61.4.ª sustituye la cuantía completa: el descendiente fallecido con dos años
  # computa por 2.400 euros, sin el aumento de 3.005,16 del último párrafo del art. 2 bis.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2024-06-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Present content |2026-03-31|
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_4_Deceased_And_Living:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art61_4_Deceased_And_Living:
  # La cuantía del art. 61.4.ª es por persona y no cambia el ordinal de los demás: 2.400 del
  # descendiente fallecido en el primer puesto más 2.897,83 del segundo, que sigue vivo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Present content |2026-03-31|
       -- taxpayers_sharing_minimum: 1
     };
     Minimo_personal.Descendant {
       -- descendant_birth_date: |2018-03-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Absent
       -- taxpayers_sharing_minimum: 1
     }]
  assertion result.regional_descendants_allowance = $5,297.83
```
```catala
#[test]
declaration scope Test_W2M03_Coder_Art61_4_Deceased_Shared_By_Two:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_W2M03_Coder_Art61_4_Deceased_Shared_By_Two:
  # La cuantía del art. 61.4.ª también se prorratea por el art. 61.1.ª: 2.400 / 2 = 1.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
       -- descendant_birth_date: |2020-05-01|
       -- disability_level: None
       -- requires_assistance_or_reduced_mobility: false
       -- lives_with_taxpayer: true
       -- non_exempt_annual_income: $0
       -- files_declaration: false
       -- declaration_income: $0
       -- adoption_or_foster_care_increase_period: false
       -- death_date: Present content |2026-03-31|
       -- taxpayers_sharing_minimum: 2
     }]
  assertion result.regional_descendants_allowance = $1,200.00
```

## Adopción con más de tres años (art. 58.2 LIRPF, ADR 004 §5)

```catala
#[test]
declaration scope Test_W2M03_Coder_Adopcion_Cinco_Anos:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance

scope Test_W2M03_Coder_Adopcion_Cinco_Anos:
  # Descendiente de 5 años adoptado en el ejercicio: 2.575,85 + 3.005,16 = 5.581,01.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
    [Minimo_personal.Descendant {
      -- descendant_birth_date: |2021-06-01|
      -- disability_level: None
      -- requires_assistance_or_reduced_mobility: false
      -- lives_with_taxpayer: true
      -- non_exempt_annual_income: $0
      -- files_declaration: false
      -- declaration_income: $0
      -- adoption_or_foster_care_increase_period: true
      -- death_date: Absent
      -- taxpayers_sharing_minimum: 1
    }]
  assertion result.regional_descendants_allowance = $5,581.01
```
