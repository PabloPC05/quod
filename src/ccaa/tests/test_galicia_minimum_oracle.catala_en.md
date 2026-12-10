> Using Galicia_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-GA-02 Mínimo personal y familiar autonómico: contribuyente, descendientes, ascendientes y discapacidad

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación. Fuentes:

1. Galicia: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
   `0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 4 bis completo.
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 56.3, 57, 58, 59, 60 y 61.

El artículo 4 bis sustituye las **cuantías** de los arts. 57 a 60 LIRPF, no sus supuestos: los
requisitos de derecho al mínimo los depura `Minimo_personal` (W1-11) y este módulo solo cambia los
importes. Las cuantías que se comprueban aquí son, literalmente del art. 4 bis:

| Art. 4 bis | Cuantía | Supuesto |
| :--- | :--- | :--- |
| Uno.a) | 5.789 € | mínimo del contribuyente, con carácter general |
| Uno.b) | + 1.199 € | «Cuando el contribuyente tenga una edad superior a 65 años» |
| Uno.b) | + 1.460 € | «Si la edad es superior a 75 años» (incremento adicional) |
| Dos.a).1.º a 4.º | 2.503 / 2.816 / 4.172 / 4.694 € | primero, segundo, tercero y cuarto y siguientes |
| Dos.b) | + 2.920 € | «Cuando el descendiente sea menor de tres años» |
| Tres.a) | 1.199 € | mínimo por ascendientes |
| Tres.b) | + 1.460 € | «Cuando el ascendiente sea mayor de 75 años» |
| Cuatro.a).1.º | 3.129 / 9.387 € | discapacidad del contribuyente, con grado igual o superior al 65 % |
| Cuatro.a).2.º y b).3.º | + 3.129 € | párrafo segundo de los apartados 1 y 2 del art. 60 LIRPF |
| Cuatro.b).1.º y 2.º | 3.129 / 9.387 € | por cada ascendiente o descendiente con discapacidad |

Convenciones aplicadas, todas de ADR ya aceptados:

- «edad superior a 65/75 años» y «mayor de 75 años» son `completed_age >= N` (ADR 002, integrado en
  ADR 003 §1.3): quien cumple 65 o 75 años en la fecha de devengo ya tiene derecho al incremento.
- «menor de tres años» es `completed_age < 3` (ADR 003 §1.3): el día que cumple tres años deja de
  sumar los 2.920 €.
- La edad se computa a la fecha de devengo (art. 61.3.ª): si el período impositivo se acorta por
  fallecimiento (arts. 12.2 y 13.2 LIRPF), la referencia es la fecha de fallecimiento.
- El prorrateo del art. 61.1.ª se arrastra en `decimal` y se convierte a `money` una sola vez, al
  final (ADR 003 §3.c.1 y §3.d.1). Por eso los casos de dos o más contribuyentes se calculan
  sumando las fracciones y redondeando el total, no cada fracción.
- Fallecimiento de descendiente o ascendiente: art. 61.4.ª LIRPF, «la cuantía será de 2.400 euros
  anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente», que sustituye
  la cuantía del art. 4 bis (ADR 004 §4; la ley gallega no fija cuantía propia para el fallecimiento).
- La condición de persona con discapacidad es el 33 % del art. 60.3 LIRPF y el grado igual o
  superior al 65 % es su escalón superior: ambas fronteras llegan al módulo como
  `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`), de modo que la frontera
  del 33 % se prueba en `None` frente a `Between33And65` y la del 65 % en `Between33And65` frente a
  `AtLeast65`.

Las edades de los casos se han elegido de modo que el ordinal del art. 4 bis.Dos.a) coincida con el
orden de la lista: el ordinal es el que aporta el llamador (`Minimo_personal` no reordena, nota 2 de
su cabecera) y la lista se escribe de mayor a menor edad, que es el orden natural de los
descendientes. El ticket no declara la clase `negative_money` y por eso no hay ningún importe
negativo: las cuantías del art. 4 bis son fijas y positivas, y el único cociente del módulo es el
del prorrateo del art. 61.1.ª, cuyo denominador es un número de contribuyentes y no un importe, de
modo que su frontera inferior se prueba en `0` con la clase `zero_divisor`.

## Art. 61.1.ª — el denominador del prorrateo

`zero_divisor`. El número de contribuyentes que comparten un mínimo (art. 61.1.ª) es el divisor del
prorrateo, y los dos casos de la clase de entrada lo llevan a cero. Se declara una vez, para que el
cero sea el mismo dato en los dos tests y se vea el valor que recibe el módulo:

```catala
declaration scope Shared_By_Zero_Contributors:
  output taxpayers_sharing_minimum content integer
```
```catala
scope Shared_By_Zero_Contributors:
  # Art. 61.1.ª: «Cuando dos o más contribuyentes tengan derecho a la aplicación del
  # mínimo por descendientes, ascendientes o discapacidad … su importe se
  # prorrateará entre ellos por partes iguales». Con cero contribuyentes no hay
  # reparto que hacer y el importe legal no se reduce.
  definition taxpayers_sharing_minimum equals 0
```

## Art. 4 bis.Uno — mínimo del contribuyente (umbrales de 65 y 75 años)

«a) Con carácter general, 5.789 euros anuales. b) Cuando el contribuyente tenga una edad superior a
65 años, el mínimo se aumentará en 1.199 euros anuales. Si la edad es superior a 75 años, el mínimo
se aumentará adicionalmente en 1.460 euros anuales.»

```catala
#[test]
declaration scope Test_Art4bis_Uno_General_Age_0:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_General_Age_0:
  # Frontera inferior: edad 0. El mínimo es el general del art. 4 bis.Uno.a).
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,789
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Age_64:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Age_64:
  # u-1 del umbral 65: 2026 - 1962 = 64 años, aniversario ya cumplido. 5.789.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,789
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Age_65:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Age_65:
  # u del umbral 65: con 65 años cumplidos ya se tiene «edad superior a 65 años»
  # (ADR 002). 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Age_66:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Age_66:
  # u+1 del umbral 65: 5.789 + 1.199 = 6.988 (aún no toca el de 75).
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Age_74:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Age_74:
  # u-1 del umbral 75: se mantiene 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Age_75:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Age_75:
  # u del umbral 75: «Si la edad es superior a 75 años … adicionalmente en 1.460»
  # con 75 cumplidos (ADR 002). 5.789 + 1.199 + 1.460 = 8.448.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,448
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Age_76:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Age_76:
  # u+1 del umbral 75: mismo importe, los dos incrementos a la vez. 8.448.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,448
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Leap_Birthday_66:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Leap_Birthday_66:
  # boundary_dates: nacido el 29 de febrero. En 2026 (no bisiesto) el aniversario
  # se recorta al 28 de febrero, así que a 31 de diciembre tiene 66 años.
  # 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Leap_Birthday_74:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Leap_Birthday_74:
  # boundary_dates: 29 de febrero con el umbral de 75 justo por debajo. 2026 - 1952
  # = 74 años (aniversario recortado al 28 de febrero): 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Month_End_Accrual_65:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Month_End_Accrual_65:
  # boundary_dates: devengo de fin de mes (30 de junio) que coincide con el
  # aniversario. 65 años cumplidos ese mismo día: 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Month_End_Accrual_64:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Month_End_Accrual_64:
  # boundary_dates: nacido el 1 de julio, devengo el 30 de junio del año en que
  # cumple 65: el aniversario es al día siguiente, así que tiene 64. 5.789.
  definition result.taxpayer_birth_date equals |1961-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.regional_taxpayer_personal_allowance = $5,789
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Year_End_Anniversary_65:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Year_End_Anniversary_65:
  # El 31 de diciembre es a la vez fecha de devengo y aniversario: cuenta el día
  # (art. 61.3.ª). 65 años: 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Death_Day_75:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Death_Day_75:
  # boundary_dates: período acortado por fallecimiento (arts. 12.2 y 13.2 LIRPF).
  # El devengo es el 15 de junio y el contribuyente cumplió 75 el 14 de junio:
  # 5.789 + 1.199 + 1.460 = 8.448.
  definition result.taxpayer_birth_date equals |1951-06-14|
  definition result.accrual_date equals |2026-06-15|
  assertion result.regional_taxpayer_personal_allowance = $8,448
```
```catala
#[test]
declaration scope Test_Art4bis_Uno_Death_Day_74:
  output result scope Galicia_minimum.GaliciaTaxpayerAllowance
scope Test_Art4bis_Uno_Death_Day_74:
  # Mismo devengo, un día de vida más corto: nació el 16 de junio, así que a la
  # fecha de fallecimiento le faltaba un día para los 75. 5.789 + 1.199 = 6.988.
  definition result.taxpayer_birth_date equals |1951-06-16|
  definition result.accrual_date equals |2026-06-15|
  assertion result.regional_taxpayer_personal_allowance = $6,988
```

## Art. 4 bis.Dos — mínimo por descendientes (umbral de tres años)

«1.º 2.503 euros anuales por el primer descendiente. 2.º 2.816 euros anuales por el segundo
descendiente. 3.º 4.172 euros anuales por el tercer descendiente. 4.º 4.694 euros anuales por el
cuarto descendiente y siguientes.» «b) Cuando el descendiente sea menor de tres años, el mínimo a
que se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.»

```catala
#[test]
declaration scope Test_Art4bis_Dos_No_Descendants:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_No_Descendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por descendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Single_First_Position:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Single_First_Position:
  # empty_and_singleton_list: un solo descendiente, de 10 años. Primer puesto del
  # art. 4 bis.Dos.a).1.º: 2.503.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Under_Three_2:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Under_Three_2:
  # u-1 del umbral de tres años: 2 años el 31 de diciembre. 2.503 + 2.920 = 5.423.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Under_Three_3:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Under_Three_3:
  # u del umbral de tres años: los cumple el mismo 31 de diciembre, y «menor de
  # tres años» es `completed_age < 3` (ADR 003 §1.3). Sin aumento: 2.503.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Under_Three_4:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Under_Three_4:
  # u+1 del umbral de tres años: cuatro años. 2.503, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Leap_Birth_2:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Leap_Birth_2:
  # boundary_dates: nacido el 29 de febrero de 2024; en 2026 el aniversario se
  # recorta al 28 de febrero y tiene 2 años. 2.503 + 2.920 = 5.423.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Month_End_Third_Birthday:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Month_End_Third_Birthday:
  # boundary_dates: devengo de fin de mes (28 de febrero) que es el tercer
  # aniversario del descendiente. Ya no es menor de tres años: 2.503.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,503
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Four_Descendants:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Four_Descendants:
  # Los cuatro ordinales del art. 4 bis.Dos.a): 2.503 + 2.816 + 4.172 + 4.694 =
  # 14.185 (edades 10, 8, 6 y 4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,185
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Fifth_And_Following:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Fifth_And_Following:
  # «4.º 4.694 euros anuales por el cuarto descendiente y siguientes»: el quinto
  # repite 4.694. 14.185 + 4.694 = 18.879 (edades 10, 9, 8, 7 y 6).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2017-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,879
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Increase_On_Second_Position:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Increase_On_Second_Position:
  # El aumento del art. 4 bis.Dos.b) va con el descendiente que lo genera, no con
  # el primero: 2.503 (10 años) + 2.816 + 2.920 (2 años) = 8.239.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $8,239
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Adoption_Window_Over_Three:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Adoption_Window_Over_Three:
  # Art. 58.2, párrafo segundo, LIRPF: en adopción o acogimiento el aumento se
  # practica «con independencia de la edad del menor»; el art. 4 bis sustituye la
  # cuantía (2.920), no el supuesto. 10 años en la ventana: 2.503 + 2.920 = 5.423.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423
```
```catala
#[test]
declaration scope Test_Art4bis_Dos_Adoption_Window_No_Double_Increase:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art4bis_Dos_Adoption_Window_No_Double_Increase:
  # Menor de tres años Y en la ventana de adopción: el aumento es uno solo, el
  # del art. 4 bis.Dos.b). 2.503 + 2.920 = 5.423, no 8.343.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,423
```
```catala
#[test]
declaration scope Test_Art61_4_Descendant_Deceased:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art61_4_Descendant_Deceased:
  # Art. 61.4.ª LIRPF (ADR 004 §4): por el descendiente fallecido «la cuantía
  # será de 2.400 euros anuales», que sustituye el ordinal del art. 4 bis.Dos. El
  # fallecimiento es el 15 de marzo y tiene 10 años: 2.400, no 2.503.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art61_4_Deceased_Under_Three:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art61_4_Deceased_Under_Three:
  # Fallecido con dos años: el art. 61.4.ª fija la cuantía en 2.400 y no admite
  # el aumento por menor de tres años. 2.400, no 5.323.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Art61_1_Descendant_Shared_By_Two:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art61_1_Descendant_Shared_By_Two:
  # Art. 61.1.ª LIRPF: «su importe se prorrateará entre ellos por partes iguales».
  # 2.503 / 2 = 1.251,50 (mitad exacta, sin redondeo).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,251.50
```
```catala
#[test]
declaration scope Test_Art61_1_Descendant_Shared_By_Two_Under_Three:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art61_1_Descendant_Shared_By_Two_Under_Three:
  # El prorrateo se aplica al importe con su aumento: (2.503 + 2.920) / 2 =
  # 5.423 / 2 = 2.711,50.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $2,711.50
```
```catala
#[test]
declaration scope Test_Art61_1_Single_Final_Rounding_Descendants:
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art61_1_Single_Final_Rounding_Descendants:
  # Un solo redondeo al final (ADR 003 §3.c.1): 2.503 / 3 = 834,333… y
  # 2.816 / 6 = 469,333…; la suma es 1.303,666… -> 1.303,67. Redondear cada
  # fracción daría 834,33 + 469,33 = 1.303,66, un céntimo menos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 6 }]
  assertion result.regional_descendants_allowance = $1,303.67
```
```catala
#[test]
declaration scope Test_Art61_1_Zero_Divisor_Descendants:
  output divisor scope Shared_By_Zero_Contributors
  output result scope Galicia_minimum.GaliciaDescendantsAllowance
scope Test_Art61_1_Zero_Divisor_Descendants:
  # zero_divisor: el número de contribuyentes que comparten el mínimo llega a 0.
  # No hay reparto posible y el importe del art. 4 bis.Dos.a).1.º no se toca: 2.503.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  assertion result.regional_descendants_allowance = $2,503
```

## Art. 4 bis.Tres — mínimo por ascendientes (umbral de 75 años)

«a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre,
1.199 euros anuales. b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el
apartado a) anterior se aumentará en 1.460 euros anuales.»

```catala
#[test]
declaration scope Test_Art4bis_Tres_No_Ascendants:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_No_Ascendants:
  # empty_and_singleton_list: lista vacía. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Tres_Single_Age_70:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_Single_Age_70:
  # empty_and_singleton_list: un ascendiente de 70 años. Art. 4 bis.Tres.a): 1.199.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199
```
```catala
#[test]
declaration scope Test_Art4bis_Tres_Age_74:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_Age_74:
  # u-1 del umbral de 75 años: 1.199, sin el aumento del art. 4 bis.Tres.b).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199
```
```catala
#[test]
declaration scope Test_Art4bis_Tres_Age_75:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_Age_75:
  # u del umbral: «mayor de 75 años» con 75 cumplidos (ADR 002, ADR 003 §1.3).
  # 1.199 + 1.460 = 2.659.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659
```
```catala
#[test]
declaration scope Test_Art4bis_Tres_Age_76:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_Age_76:
  # u+1 del umbral de 75 años: 2.659.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659
```
```catala
#[test]
declaration scope Test_Art4bis_Tres_Leap_Birth_74:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_Leap_Birth_74:
  # boundary_dates: 29 de febrero, 74 años en 2026 (aniversario recortado al 28 de
  # febrero): 1.199.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,199
```
```catala
#[test]
declaration scope Test_Art4bis_Tres_Month_End_Accrual_75:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art4bis_Tres_Month_End_Accrual_75:
  # boundary_dates: devengo de fin de mes (30 de junio) que es el 75 cumpleaños.
  # 1.199 + 1.460 = 2.659.
  definition result.accrual_date equals |2026-06-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-06-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,659
```
```catala
#[test]
declaration scope Test_Art61_4_Ascendant_Deceased:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art61_4_Ascendant_Deceased:
  # Art. 61.4.ª LIRPF (ADR 004 §4): por el ascendiente fallecido «1.150 euros
  # anuales», que sustituye la cuantía del art. 4 bis.Tres.a). 1.150, no 1.199.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-15| } -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Art61_1_Single_Final_Rounding_Ascendants:
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art61_1_Single_Final_Rounding_Ascendants:
  # Dos ascendientes de 70 años repartidos entre tres hermanos cada uno:
  # 1.199 / 3 + 1.199 / 3 = 2.398 / 3 = 799,333… -> 799,33. Redondear cada
  # fracción daría 399,67 + 399,67 = 799,34 (ADR 003 §3.c.1: un solo redondeo).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1957-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $799.33
```
```catala
#[test]
declaration scope Test_Art61_1_Zero_Divisor_Ascendants:
  output divisor scope Shared_By_Zero_Contributors
  output result scope Galicia_minimum.GaliciaAscendantsAllowance
scope Test_Art61_1_Zero_Divisor_Ascendants:
  # zero_divisor: 0 contribuyentes que comparten el mínimo. El importe del
  # art. 4 bis.Tres.a) no se toca: 1.199.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  assertion result.regional_ascendants_allowance = $1,199
```

## Art. 4 bis.Cuatro — mínimo por discapacidad (umbrales de 33 % y 65 %)

«1.º 3.129 euros anuales cuando el contribuyente sea una persona con discapacidad y 9.387 euros
anuales cuando el contribuyente acredite un grado de discapacidad igual o superior al 65 %. 2.º En el
supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006 … los
mínimos regulados en este apartado se aumentarán en 3.129 euros anuales.» «b) … 1.º 3.129 euros
anuales por cada uno de los ascendientes o descendientes con discapacidad. 2.º 9.387 euros anuales
por cada uno de los ascendientes o descendientes cuando acrediten un grado de discapacidad igual o
superior al 65 %. 3.º En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 …
los mínimos regulados en este apartado se aumentarán en 3.129 euros anuales.»

El párrafo segundo del art. 60.1 y del art. 60.2 LIRPF concede el aumento «cuando acredite necesitar
ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65
por ciento»: la condición es disyuntiva, de modo que el grado del 65 % ya lo devenga sin necesidad
del booleano de asistencia, y cuando concurren los dos no se cobra dos veces.

```catala
#[test]
declaration scope Test_Art4bis_Cuatro_No_Disability:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_No_Disability:
  # Frontera inferior: sin discapacidad del contribuyente y sin ascendientes ni
  # descendientes en las listas. Los cuatro mínimos a $0.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Contributor_33:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Contributor_33:
  # u del umbral del 33 % (art. 60.3 LIRPF: «igual o superior al 33 por ciento»).
  # Sin ayuda de terceras personas: 3.129.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,129
  assertion result.regional_disability_allowance = $3,129
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Contributor_33_Assistance:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Contributor_33_Assistance:
  # El párrafo segundo del art. 60.1 por la primera rama (ayuda de terceras
  # personas): 3.129 + 3.129 = 6.258.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,258
  assertion result.regional_disability_allowance = $6,258
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Contributor_65:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Contributor_65:
  # u del umbral del 65 %: 9.387. El párrafo segundo se devenga por la segunda
  # rama («o un grado … igual o superior al 65 %»), así que se suma 3.129 aunque
  # el booleano de asistencia sea falso: 9.387 + 3.129 = 12.516.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,516
  assertion result.regional_disability_allowance = $12,516
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Contributor_65_Assistance_No_Double:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Contributor_65_Assistance_No_Double:
  # Con grado del 65 % y además ayuda de terceras personas el aumento se suma una
  # sola vez: 9.387 + 3.129 = 12.516, no 15.645.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,516
  assertion result.regional_disability_allowance = $12,516
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Descendant_33:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Descendant_33:
  # empty_and_singleton_list: un descendiente con grado entre el 33 % y el 65 %,
  # sin ayuda: art. 4 bis.Cuatro.b).1.º, 3.129. El contribuyente no tiene
  # discapacidad.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,129
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_disability_allowance = $3,129
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Descendant_65:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Descendant_65:
  # Descendiente con grado igual o superior al 65 %: 9.387 del b).2.º más 3.129
  # del b).3.º (se devenga por el propio grado): 12.516.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $12,516
  assertion result.regional_disability_allowance = $12,516
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Descendant_Class_Excludes_No_Disability:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Descendant_Class_Excludes_No_Disability:
  # La lista de descendientes que generan derecho trae un descendiente sin
  # discapacidad: no suma en el mínimo por discapacidad (solo cuentan los que son
  # «personas con discapacidad», art. 60.2 LIRPF). $0.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Two_Descendants:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Two_Descendants:
  # Uno con grado entre el 33 % y el 65 % y ayuda de terceras personas
  # (3.129 + 3.129 = 6.258) y otro con grado del 65 % (9.387 + 3.129 = 12.516):
  # 6.258 + 12.516 = 18.774.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $18,774
  assertion result.regional_disability_allowance = $18,774
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art61_1_Descendant_Disability_Shared_By_Two:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art61_1_Descendant_Disability_Shared_By_Two:
  # Art. 61.1.ª: el mínimo por discapacidad de un descendiente también se
  # prorratea. 3.129 / 2 = 1.564,50.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $1,564.50
  assertion result.regional_disability_allowance = $1,564.50
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Ascendant_65:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Ascendant_65:
  # empty_and_singleton_list: un ascendiente con grado igual o superior al 65 % y
  # ayuda de terceras personas: 9.387 + 3.129 = 12.516.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $12,516
  assertion result.regional_disability_allowance = $12,516
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art61_1_Ascendant_Disability_Shared_By_Three:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art61_1_Ascendant_Disability_Shared_By_Three:
  # 3.129 / 3 = 1.043 exactos.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_disability_allowance = $1,043
  assertion result.regional_disability_allowance = $1,043
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Art4bis_Cuatro_Triple_Sum:
  output result scope Galicia_minimum.GaliciaDisabilityAllowance
scope Test_Art4bis_Cuatro_Triple_Sum:
  # Los tres mínimos del art. 60 LIRPF a la vez (el art. 60 los suma): 6.258 del
  # contribuyente + 18.774 de los descendientes + 12.516 de los ascendientes =
  # 37.548.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $6,258
  assertion result.regional_descendants_disability_allowance = $18,774
  assertion result.regional_ascendants_disability_allowance = $12,516
  assertion result.regional_disability_allowance = $37,548
```

## Art. 56.3 LIRPF — suma del mínimo personal y familiar autonómico

«El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos
por descendientes, ascendientes y discapacidad … incrementados o disminuidos a efectos de cálculo del
gravamen autonómico en los importes que … hayan sido aprobados por la Comunidad Autónoma.»

```catala
#[test]
declaration scope Test_Art56_3_Sum_General:
  output result scope Galicia_minimum.GaliciaPersonalAndFamilyAllowance
scope Test_Art56_3_Sum_General:
  # Contribuyente de 40 años (5.789), un descendiente de 10 años (2.503), un
  # ascendiente de 70 años (1.199) y una discapacidad del 33 % (3.129):
  # 5.789 + 2.503 + 1.199 + 3.129 = 12.620.
  definition result.regional_taxpayer_personal_allowance equals $5,789
  definition result.regional_descendants_allowance equals $2,503
  definition result.regional_ascendants_allowance equals $1,199
  definition result.regional_disability_allowance equals $3,129
  assertion result.regional_personal_and_family_allowance = $12,620
```
```catala
#[test]
declaration scope Test_Art56_3_Sum_Zero:
  output result scope Galicia_minimum.GaliciaPersonalAndFamilyAllowance
scope Test_Art56_3_Sum_Zero:
  # Frontera inferior: los cuatro mínimos a 0. La suma no puede ser negativa ni
  # inventarse un importe: $0.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
```catala
#[test]
declaration scope Test_Art56_3_Sum_Maximums:
  output result scope Galicia_minimum.GaliciaPersonalAndFamilyAllowance
scope Test_Art56_3_Sum_Maximums:
  # Suma de los importes máximos de este módulo: contribuyente de 75 años o más
  # (8.448), cinco descendientes (18.879), un ascendiente de 75 años o más
  # (2.659) y una discapacidad del 65 % del contribuyente (12.516):
  # 8.448 + 18.879 + 2.659 + 12.516 = 42.502.
  definition result.regional_taxpayer_personal_allowance equals $8,448
  definition result.regional_descendants_allowance equals $18,879
  definition result.regional_ascendants_allowance equals $2,659
  definition result.regional_disability_allowance equals $12,516
  assertion result.regional_personal_and_family_allowance = $42,502
```
