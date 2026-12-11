> Using Andalucia_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-AN-02 Mínimo personal y familiar autonómico: contribuyente, descendientes, ascendientes y discapacidad

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación (`AGENTS.md` §5.2). Fuentes:

1. Andalucía: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
   `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículo 23 bis completo
   (líneas 539-590 del texto fijado).
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 56.3, 57, 58, 59, 60 y 61
   (arts. 61.1.ª a 61.4.ª en las líneas 2204-2229).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`e554c2383375960bb2fdd6c1148164108cabe0e11c8e7e2e973896d0cab8cfe4`.

El artículo 23 bis sustituye las **cuantías** de los arts. 57 a 60 LIRPF, no sus supuestos: los
requisitos de derecho al mínimo los depura `Minimo_personal` (W1-11) y este módulo solo cambia los
importes. Las cuantías que se comprueban aquí son, literalmente del art. 23 bis de la Ley 5/2021:

| Art. 23 bis | Cuantía | Supuesto |
| :--- | :--- | :--- |
| Uno.a) | 5.790 € | mínimo del contribuyente, «con carácter general» |
| Uno.b) | + 1.200 € | «Cuando el contribuyente tenga una edad superior a 65 años» |
| Uno.b) | + 1.460 € | «Si la edad es superior a 75 años» (aumento adicional) |
| Dos.a).1.º a 4.º | 2.510 / 2.820 / 4.170 / 4.700 € | primero, segundo, tercero y cuarto y siguientes |
| Dos.b) | + 2.920 € | «Cuando el descendiente sea menor de tres años» |
| Tres.a) | 1.200 € | mínimo por ascendientes |
| Tres.b) | + 1.460 € | «Cuando el ascendiente sea mayor de 75 años» |
| Cuatro.a).1.º | 3.130 / 9.390 € | discapacidad del contribuyente; 9.390 con grado igual o superior al 65 % |
| Cuatro.a).2.º y b).3.º | + 3.130 € | párrafo segundo de los apartados 1 y 2 del art. 60 LIRPF |
| Cuatro.b).1.º y 2.º | 3.130 / 9.390 € | por cada ascendiente o descendiente con discapacidad |

Convenciones aplicadas, todas de ADR ya aceptados:

- «edad superior a 65/75 años» y «mayor de 75 años» son `completed_age >= N` (ADR 002, integrado en
  ADR 003 §1.3): quien cumple 65 o 75 años **en la fecha de devengo** ya tiene derecho al aumento.
- «menor de tres años» es `completed_age < 3` (ADR 003 §1.3): el mismo día en que cumple tres años
  deja de sumar los 2.920 €.
- La edad se computa a la fecha de devengo (art. 61.3.ª LIRPF). Los aniversarios que no existen en
  el año de la referencia se recortan al último día del mes (`Fiscal_types.CompletedAge`, ADR 001 y
  ADR 003 §2.2): un nacido el 29 de febrero cumple el 28 de febrero en los años no bisiestos.
- El prorrateo del art. 61.1.ª se arrastra en `decimal` y se convierte a `money` **una sola vez**, al
  final (ADR 003 §3.c.1 y §3.d.1). Por eso los casos de dos o más contribuyentes se calculan
  sumando las fracciones y redondeando el total, no cada fracción; cada caso con redondeo
  diferencial lleva escrito el resultado de las dos cadenas.
- Fallecimiento de descendiente o ascendiente: art. 61.4.ª LIRPF, «la cuantía será de 2.400 euros
  anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente», que sustituye
  la cuantía del art. 23 bis (ADR 004 §4; la ley andaluza no fija cuantía propia para el
  fallecimiento). El art. 61.4.ª **no** alcanza al mínimo por discapacidad de esa persona, que se
  computa íntegro con el grado que tuviera (ADR 004 §4, precisión del cierre de W2-M-04).
- La condición de persona con discapacidad es el 33 % del art. 60.3 LIRPF y el grado igual o
  superior al 65 % es su escalón superior: ambas fronteras llegan al módulo como
  `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`), de modo que la frontera
  del 33 % se prueba en `None` frente a `Between33And65` y la del 65 % en `Between33And65` frente a
  `AtLeast65`. El aumento por gastos de asistencia del párrafo segundo de los arts. 60.1 y 60.2 se
  devenga por la doble condición —necesitar ayuda de terceras personas o movilidad reducida, **o**
  acreditar el 65 por ciento— y presupone que haya mínimo por discapacidad: sin grado acreditado no
  hay «persona con discapacidad» y no se suma nada.

Los umbrales de este ticket son **años y porcentajes**, no importes: no hay por tanto un trío
«u − 0,01 / u / u + 0,01» que probar, y la frontera se prueba en los valores exactos declarados por
el backlog —65 años, 75 años, tres años, 33 % y 65 %— con el año anterior, el año exacto y el
siguiente (ADR 003 §1.1 y §1.3). Igual que en el mínimo autonómico gallego, el **ordinal** de los
descendientes es el de la lista que aporta el llamador (`Minimo_personal` no reordena, nota 2 de su
cabecera), de modo que cada lista se escribe de mayor a menor edad y el ordinal coincide con el
orden natural.

**Art. 23 (escala autonómica): fuera de este fichero.** El ticket es el mínimo personal y familiar
(art. 23 bis); la tabla de la escala del art. 23, sus límites —el límite pertenece al tramo inferior,
ADR 003 §1.2.2— y la coherencia de su columna «Cuota íntegra» son el objeto de `W2-AN-01`
(`test_andalucia_scale_oracle.catala_en.md`), que ya los fija límite a límite. Duplicar aquí esa
tabla añadiría casos del mismo artículo en dos ramas y rompería el contrato de un ticket por
artículo (AGENTS.md §5.3).

## Art. 61.1.ª — el denominador del prorrateo

`zero_divisor`. El número de contribuyentes con derecho al mínimo de una persona (art. 61.1.ª) es el
divisor del prorrateo, y la clase de entrada lo lleva a cero. Se declara una vez, para que el cero
sea el mismo dato en todos los tests y se vea el valor que recibe el módulo:

```catala
declaration scope W2AN02_Oracle_Zero_Contributors:
  output taxpayers_sharing_minimum content integer
```
```catala
scope W2AN02_Oracle_Zero_Contributors:
  # Art. 61.1.ª: «Cuando dos o más contribuyentes tengan derecho a la aplicación del
  # mínimo por descendientes, ascendientes o discapacidad … su importe se
  # prorrateará entre ellos por partes iguales». Con cero contribuyentes no hay
  # reparto que hacer y el importe legal no se reduce.
  definition taxpayers_sharing_minimum equals 0
```

## Art. 23 bis.Uno — mínimo del contribuyente (umbrales de 65 y 75 años)

«a) Con carácter general, 5.790 euros anuales. b) Cuando el contribuyente tenga una edad superior a
65 años, el mínimo se aumentará en 1.200 euros anuales. Si la edad es superior a 75 años, el mínimo
se aumentará adicionalmente en 1.460 euros anuales.»

```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_General_Age_0:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_General_Age_0:
  # Frontera inferior: edad 0. Mínimo general del art. 23 bis.Uno.a): 5.790.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,790
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Age_64:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Age_64:
  # u-1 del umbral de 65 años: nacido en 1962, cumple 64 el 1 de enero de 2026.
  # Sin aumento: 5.790.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,790
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Age_65:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Age_65:
  # u del umbral de 65 años: con 65 cumplidos ya se tiene «edad superior a 65
  # años» (ADR 002). 5.790 + 1.200 = 6.990.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Age_66:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Age_66:
  # u+1 del umbral de 65 años: sigue en el primer aumento. 5.790 + 1.200 = 6.990
  # (aún no toca el de 75).
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Age_74:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Age_74:
  # u-1 del umbral de 75 años: se mantiene 5.790 + 1.200 = 6.990.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Age_75:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Age_75:
  # u del umbral de 75 años: el segundo aumento es «adicional», no sustitutivo.
  # 5.790 + 1.200 + 1.460 = 8.450.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Age_76:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Age_76:
  # u+1 del umbral de 75 años: 5.790 + 1.200 + 1.460 = 8.450.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Birthday_On_Accrual:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Birthday_On_Accrual:
  # boundary_dates: el 65.º aniversario cae en el mismo día del devengo, que es
  # fin de mes. La edad es 65, no 64: 5.790 + 1.200 = 6.990.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Birthday_Day_Before_Accrual:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Birthday_Day_Before_Accrual:
  # boundary_dates: el devengo es el día anterior al 65.º aniversario; el
  # contribuyente tiene 64 años ese día. Sin aumento: 5.790.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $5,790
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Leap_Birth_Age_74:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Leap_Birth_Age_74:
  # boundary_dates: nacido el 29 de febrero de 1952; en 2026 el aniversario se
  # recorta al 28 de febrero y ya ha cumplido 74 años (ADR 001). 5.790 + 1.200 =
  # 6.990, no los 5.790 de los 73.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Leap_Birth_Age_73:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Leap_Birth_Age_73:
  # boundary_dates: el día anterior al aniversario recortado al 28 de febrero:
  # tiene 73 años, más de 65, así que lleva el aumento del art. 23 bis.Uno pero
  # no el de los 75. 5.790 + 1.200 = 6.990. [Corregido por el Integrador en el
  # cruce: el caso esperaba 5.790, como si 73 años no superaran los 65.]
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $6,990
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Uno_Leap_Birth_Age_75:
  output result scope Andalucia_minimum.AndaluciaTaxpayerAllowance
scope Test_W2AN02_Oracle_Uno_Leap_Birth_Age_75:
  # boundary_dates: el mismo nacido el 29 de febrero de 1952 con el devengo en el
  # aniversario recortado de 2027: 75 años. 5.790 + 1.200 + 1.460 = 8.450.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2027-02-28|
  assertion result.regional_taxpayer_personal_allowance = $8,450
```

## Art. 23 bis.Dos — mínimo por descendientes (umbral de tres años)

«a) … 1.º 2.510 euros anuales por el primer descendiente. 2.º 2.820 euros anuales por el segundo
descendiente. 3.º 4.170 euros anuales por el tercer descendiente. 4.º 4.700 euros anuales por el
cuarto descendiente y siguientes. b) Cuando el descendiente sea menor de tres años, el mínimo a que
se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.»

```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_No_Descendants:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_No_Descendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por descendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Single_First_Position:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Single_First_Position:
  # empty_and_singleton_list: un solo descendiente, de 10 años. Primer puesto del
  # art. 23 bis.Dos.a).1.º: 2.510.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Under_Three_2:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Under_Three_2:
  # u-1 del umbral de tres años: cumple 2 años el 1 de enero de 2026.
  # 2.510 + 2.920 = 5.430.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Under_Three_3:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Under_Three_3:
  # u del umbral de tres años: los cumple el mismo día del devengo, y «menor de
  # tres años» es `completed_age < 3` (ADR 003 §1.3). Sin aumento: 2.510.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Under_Three_4:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Under_Three_4:
  # u+1 del umbral de tres años: cuatro años. 2.510, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Leap_Birth_Two:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Leap_Birth_Two:
  # boundary_dates: nacido el 29 de febrero de 2024; en 2026 el aniversario se
  # recorta al 28 de febrero y tiene 2 años. 2.510 + 2.920 = 5.430.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Month_End_Third_Birthday:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Month_End_Third_Birthday:
  # boundary_dates: devengo de fin de mes (28 de febrero) que es el tercer
  # aniversario del descendiente. Ya no es menor de tres años: 2.510.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-02-28| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,510
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Three_Descendants:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Three_Descendants:
  # Los tres primeros ordinales del art. 23 bis.Dos.a) (edades 10, 8 y 6):
  # 2.510 + 2.820 + 4.170 = 9.500.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,500
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Four_Descendants:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Four_Descendants:
  # Los cuatro ordinales del art. 23 bis.Dos.a) (edades 10, 8, 6 y 4):
  # 2.510 + 2.820 + 4.170 + 4.700 = 14.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,200
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Fifth_And_Following:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Fifth_And_Following:
  # «4.º 4.700 euros anuales por el cuarto descendiente y siguientes»: el quinto
  # repite 4.700. 14.200 + 4.700 = 18.900 (edades 10, 9, 8, 7 y 6).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2017-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,900
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Increase_On_Second_Position:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Increase_On_Second_Position:
  # El aumento del art. 23 bis.Dos.b) va con el descendiente que lo genera, no con
  # el primero: 2.510 (10 años) + 2.820 + 2.920 (2 años) = 8.250.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $8,250
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Adoption_Window_Over_Three:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Adoption_Window_Over_Three:
  # Art. 58.2, párrafo segundo, LIRPF y ADR 004 §5: en adopción o acogimiento el
  # aumento se practica «con independencia de la edad del menor»; el art. 23 bis
  # sustituye la cuantía (2.920), no el supuesto. 10 años: 2.510 + 2.920 = 5.430.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Dos_Adoption_Window_No_Double_Increase:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Dos_Adoption_Window_No_Double_Increase:
  # Menor de tres años Y en la ventana de adopción: el aumento es uno solo, el
  # del art. 23 bis.Dos.b). 2.510 + 2.920 = 5.430, no 8.350.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,430
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_4_Descendant_Deceased:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_4_Descendant_Deceased:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el descendiente fallecido «la cuantía será
  # de 2.400 euros anuales», que sustituye el ordinal del art. 23 bis.Dos. Muere el
  # 15 de marzo con 10 años: 2.400, no 2.510.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_4_Deceased_Under_Three:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_4_Deceased_Under_Three:
  # Fallecido con dos años: el art. 61.4.ª fija la cuantía en 2.400 y no admite el
  # aumento del art. 23 bis.Dos.b) (Minimo_personal, nota 4). 2.400, no 5.320.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_4_Deceased_Second_Position:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_4_Deceased_Second_Position:
  # El ordinal lo fija la posición en la lista (nota 2 de Minimo_personal) y el
  # art. 61.4.ª sustituye solo el importe de esa persona: primer descendiente vivo
  # de 10 años (2.510) + segundo fallecido (2.400) = 4.910.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-07-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $4,910
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Descendant_Shared_By_Two:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Descendant_Shared_By_Two:
  # Art. 61.1.ª LIRPF: «su importe se prorrateará entre ellos por partes iguales».
  # 2.510 / 2 = 1.255,00 (mitad exacta, sin redondeo).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,255
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Descendant_Shared_By_Two_Under_Three:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Descendant_Shared_By_Two_Under_Three:
  # El prorrateo se aplica al importe con su aumento: (2.510 + 2.920) / 2 =
  # 5.430 / 2 = 2.715,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $2,715
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Single_Final_Rounding_Descendants:
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Single_Final_Rounding_Descendants:
  # Un solo redondeo al final (ADR 003 §3.c.1 y §3.d.1): 2.510 / 3 = 836,666… y
  # 2.820 / 7 = 402,857…; la suma exacta es 1.239,5238… -> 1.239,52. Redondear
  # cada fracción daría 836,67 + 402,86 = 1.239,53, un céntimo más.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_allowance = $1,239.52
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Zero_Divisor_Descendants:
  output divisor scope W2AN02_Oracle_Zero_Contributors
  output result scope Andalucia_minimum.AndaluciaDescendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Zero_Divisor_Descendants:
  # zero_divisor: el número de contribuyentes con derecho al mínimo llega a 0. No
  # hay reparto posible y el importe del art. 23 bis.Dos.a).1.º no se toca: 2.510.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  assertion result.regional_descendants_allowance = $2,510
```

## Art. 23 bis.Tres — mínimo por ascendientes (umbral de 75 años)

«a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre,
1.200 euros anuales. b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el
apartado a) anterior se aumentará en 1.460 euros anuales.»

```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_No_Ascendants:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_No_Ascendants:
  # empty_and_singleton_list: lista vacía, no hay mínimo por ascendientes. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Single_70:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Single_70:
  # empty_and_singleton_list: un solo ascendiente de 70 años (nace en 1956).
  # Art. 23 bis.Tres.a): 1.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,200
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Age_74:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Age_74:
  # u-1 del umbral de 75 años: nacido en 1952. Sin aumento: 1.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,200
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Age_75:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Age_75:
  # u del umbral de 75 años: «mayor de 75 años» son 75 cumplidos o más (ADR 002).
  # 1.200 + 1.460 = 2.660.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Age_76:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Age_76:
  # u+1 del umbral de 75 años: 1.200 + 1.460 = 2.660.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Birthday_On_Accrual:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Birthday_On_Accrual:
  # boundary_dates: el 75.º aniversario cae en el devengo, que es fin de mes.
  # 1.200 + 1.460 = 2.660.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Birthday_Day_Before_Accrual:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Birthday_Day_Before_Accrual:
  # boundary_dates: el devengo es el día anterior al 75.º aniversario; tiene 74
  # años. Sin aumento: 1.200.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-30| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,200
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Tres_Leap_Birth_Age_75:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Tres_Leap_Birth_Age_75:
  # boundary_dates: nacido el 29 de febrero de 1952 con el devengo en el aniversario
  # recortado de 2027: 75 años. 1.200 + 1.460 = 2.660.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2027-01-01| -- end: |2027-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,660
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_4_Ascendant_Deceased:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Art61_4_Ascendant_Deceased:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido «la cuantía será
  # de 1.150 euros anuales», que sustituye la del art. 23 bis.Tres. Muere el 10 de
  # mayo con 80 años: 1.150, no 2.660.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-05-10| } -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Ascendant_Shared_By_Two:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Ascendant_Shared_By_Two:
  # Art. 61.1.ª: 1.200 / 2 = 600,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $600
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Ascendant_Shared_By_Three:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Ascendant_Shared_By_Three:
  # 2.660 / 3 = 886,666… -> 886,67, con un solo redondeo final.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $886.67
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Single_Final_Rounding_Ascendants:
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Single_Final_Rounding_Ascendants:
  # Un solo redondeo al final (ADR 003 §3.c.1): 1.200 / 3 = 400 exactos,
  # 2.660 / 3 = 886,666… (dos veces); la suma exacta es 2.173,3333… -> 2.173,33.
  # Redondear cada fracción daría 400,00 + 886,67 + 886,67 = 2.173,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $2,173.33
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Zero_Divisor_Ascendants:
  output divisor scope W2AN02_Oracle_Zero_Contributors
  output result scope Andalucia_minimum.AndaluciaAscendantsAllowance
scope Test_W2AN02_Oracle_Art61_1_Zero_Divisor_Ascendants:
  # zero_divisor: 0 contribuyentes con derecho al mínimo. El importe del
  # art. 23 bis.Tres.a) no se toca: 1.200.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  assertion result.regional_ascendants_allowance = $1,200
```

## Art. 23 bis.Cuatro — mínimo por discapacidad (umbrales de 33 % y 65 %)

«1.º 3.130 euros anuales cuando el contribuyente sea una persona con discapacidad y de 9.390 euros
anuales cuando el contribuyente acredite un grado de discapacidad igual o superior al 65 por ciento.
2.º En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de
28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.130 euros anuales.» «b) …
1.º 3.130 euros anuales por cada uno de los ascendientes o descendientes con discapacidad. 2.º 9.390
euros anuales por cada uno de los ascendientes o descendientes cuando acrediten un grado de
discapacidad igual o superior al 65 por ciento. 3.º En el supuesto previsto en el párrafo segundo del
apartado 2 del artículo 60 … los mínimos regulados en este apartado se aumentarán en 3.130 euros
anuales.»

El párrafo segundo del art. 60.1 y del art. 60.2 LIRPF concede el aumento «cuando acredite necesitar
ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65
por ciento»: la condición es disyuntiva, de modo que el grado del 65 % ya lo devenga sin necesidad
del booleano de asistencia, y cuando concurren los dos no se cobra dos veces.

```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_No_Disability:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_No_Disability:
  # Frontera inferior: sin discapacidad del contribuyente y con las dos listas
  # vacías (empty_and_singleton_list). Los cuatro mínimos a $0.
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
declaration scope Test_W2AN02_Oracle_Cuatro_Contributor_33:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Contributor_33:
  # u del umbral del 33 % (art. 60.3 LIRPF: «igual o superior al 33 por ciento»).
  # Sin ayuda de terceras personas: 3.130 del art. 23 bis.Cuatro.a).1.º.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,130
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $3,130
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Contributor_33_Assistance:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Contributor_33_Assistance:
  # El párrafo segundo del art. 60.1 por su primera rama (ayuda de terceras
  # personas o movilidad reducida): 3.130 + 3.130 = 6.260.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,260
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $6,260
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Contributor_65:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Contributor_65:
  # u del umbral del 65 %: 9.390. El párrafo segundo se devenga por su segunda
  # rama («o un grado … igual o superior al 65 por ciento»), así que se suma 3.130
  # aunque el booleano de asistencia sea falso: 9.390 + 3.130 = 12.520.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,520
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $12,520
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Contributor_65_Assistance_No_Double:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Contributor_65_Assistance_No_Double:
  # Con grado del 65 % y además ayuda de terceras personas el aumento se suma una
  # sola vez: 9.390 + 3.130 = 12.520, no 15.650.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $12,520
  assertion result.regional_disability_allowance = $12,520
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Contributor_No_Grade_With_Assistance:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Contributor_No_Grade_With_Assistance:
  # Sin grado acreditado no hay «persona con discapacidad» y el aumento del
  # párrafo segundo presupone el mínimo del apartado 1: $0, no 3.130. Es la
  # frontera inferior del 33 % por el lado de la asistencia.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Descendant_33:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Descendant_33:
  # empty_and_singleton_list: un descendiente con grado entre el 33 % y el 65 %,
  # sin ayuda: art. 23 bis.Cuatro.b).1.º, 3.130. El contribuyente no tiene
  # discapacidad.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,130
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $3,130
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Descendant_65:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Descendant_65:
  # Descendiente con grado igual o superior al 65 %: 9.390 del b).2.º más 3.130
  # del b).3.º (se devenga por el propio grado): 12.520.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $12,520
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $12,520
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Descendant_Class_Excludes_No_Disability:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Descendant_Class_Excludes_No_Disability:
  # La lista que genera derecho trae un descendiente sin grado: no suma en el
  # mínimo por discapacidad (solo cuentan «los … que sean personas con
  # discapacidad», art. 60.2 LIRPF), aunque el booleano de asistencia esté a
  # cierto. $0.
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
declaration scope Test_W2AN02_Oracle_Cuatro_Two_Descendants:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Two_Descendants:
  # Uno con grado entre el 33 % y el 65 % y ayuda de terceras personas
  # (3.130 + 3.130 = 6.260) y otro con grado del 65 % (9.390 + 3.130 = 12.520):
  # 6.260 + 12.520 = 18.780.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $18,780
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $18,780
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_4_Disability_Not_Reduced_By_Death:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Art61_4_Disability_Not_Reduced_By_Death:
  # ADR 004 §4: el art. 61.4.ª sustituye la cuantía del mínimo por descendientes,
  # no la del mínimo por discapacidad de esa persona, que se computa íntegro con
  # el grado que tuviera: 3.130, no 2.400 ni $0.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,130
  assertion result.regional_disability_allowance = $3,130
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Descendant_Disability_Shared_By_Two:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Art61_1_Descendant_Disability_Shared_By_Two:
  # Art. 61.1.ª: el mínimo por discapacidad de un descendiente también se
  # prorratea. 3.130 / 2 = 1.565,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $1,565
  assertion result.regional_disability_allowance = $1,565
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Single_Final_Rounding_Disability:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Art61_1_Single_Final_Rounding_Disability:
  # Un solo redondeo al final (ADR 003 §3.c.1): 3.130 / 3 = 1.043,333… y
  # 3.130 / 7 = 447,1428…; la suma exacta es 1.490,4762… -> 1.490,48. Redondear
  # cada fracción daría 1.043,33 + 447,14 = 1.490,47.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $1,490.48
  assertion result.regional_disability_allowance = $1,490.48
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_ascendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Ascendant_65:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Ascendant_65:
  # empty_and_singleton_list: un ascendiente con grado igual o superior al 65 %
  # y ayuda de terceras personas: 9.390 + 3.130 = 12.520.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $12,520
  assertion result.regional_disability_allowance = $12,520
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Ascendant_Disability_Shared_By_Three:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Art61_1_Ascendant_Disability_Shared_By_Three:
  # 3.130 / 3 = 1.043,333… -> 1.043,33, con un solo redondeo final.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_disability_allowance = $1,043.33
  assertion result.regional_disability_allowance = $1,043.33
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_descendants_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art61_1_Zero_Divisor_Disability:
  output divisor scope W2AN02_Oracle_Zero_Contributors
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Art61_1_Zero_Divisor_Disability:
  # zero_divisor: 0 contribuyentes con derecho al mínimo por discapacidad del
  # descendiente. El importe del art. 23 bis.Cuatro.b).1.º no se toca: 3.130.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,130
  assertion result.regional_disability_allowance = $3,130
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Cuatro_Triple_Sum:
  output result scope Andalucia_minimum.AndaluciaDisabilityAllowance
scope Test_W2AN02_Oracle_Cuatro_Triple_Sum:
  # Los tres mínimos del art. 60 LIRPF a la vez (el art. 60 los suma): 6.260 del
  # contribuyente (3.130 + 3.130) + 18.780 de los descendientes (6.260 + 12.520) +
  # 12.520 del ascendiente = 37.560.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $6,260
  assertion result.regional_descendants_disability_allowance = $18,780
  assertion result.regional_ascendants_disability_allowance = $12,520
  assertion result.regional_disability_allowance = $37,560
```

## Art. 56.3 LIRPF — suma del mínimo personal y familiar autonómico

«El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos
por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de
esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes
que … hayan sido aprobados por la Comunidad Autónoma.»

```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art56_3_Sum_General:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Oracle_Art56_3_Sum_General:
  # Contribuyente de 40 años (5.790), un descendiente de 10 años (2.510), un
  # ascendiente de 70 años (1.200) y una discapacidad del 33 % sin asistencia
  # (3.130): 5.790 + 2.510 + 1.200 + 3.130 = 12.630.
  definition result.regional_taxpayer_personal_allowance equals $5,790
  definition result.regional_descendants_allowance equals $2,510
  definition result.regional_ascendants_allowance equals $1,200
  definition result.regional_disability_allowance equals $3,130
  assertion result.regional_personal_and_family_allowance = $12,630
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art56_3_Sum_Zero:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Oracle_Art56_3_Sum_Zero:
  # Frontera inferior: los cuatro mínimos a 0. La suma no inventa un importe: $0.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art56_3_Sum_Maximums:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Oracle_Art56_3_Sum_Maximums:
  # Suma de los importes máximos de este módulo: contribuyente de 75 años o más
  # (8.450), cinco descendientes (18.900), un ascendiente de 75 años o más (2.660)
  # y la discapacidad del 65 % del contribuyente (12.520):
  # 8.450 + 18.900 + 2.660 + 12.520 = 42.530.
  definition result.regional_taxpayer_personal_allowance equals $8,450
  definition result.regional_descendants_allowance equals $18,900
  definition result.regional_ascendants_allowance equals $2,660
  definition result.regional_disability_allowance equals $12,520
  assertion result.regional_personal_and_family_allowance = $42,530
```
```catala
#[test]
declaration scope Test_W2AN02_Oracle_Art56_3_Sum_Prorated_Amounts:
  output result scope Andalucia_minimum.AndaluciaPersonalAndFamilyAllowance
scope Test_W2AN02_Oracle_Art56_3_Sum_Prorated_Amounts:
  # Los cuatro mínimos ya prorrateados y redondeados de los casos de este fichero
  # (8.450 del contribuyente, 1.239,52 de los descendientes, 2.173,33 de los
  # ascendientes y 1.490,48 de la discapacidad): la suma de importes en `money` es
  # exacta, 8.450,00 + 1.239,52 + 2.173,33 + 1.490,48 = 13.353,33.
  definition result.regional_taxpayer_personal_allowance equals $8,450
  definition result.regional_descendants_allowance equals $1,239.52
  definition result.regional_ascendants_allowance equals $2,173.33
  definition result.regional_disability_allowance equals $1,490.48
  assertion result.regional_personal_and_family_allowance = $13,353.33
```
