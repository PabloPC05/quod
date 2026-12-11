> Using Canarias_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-CA-02 Mínimo personal y familiar autonómico: contribuyente, descendientes, ascendientes y discapacidad

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación (`AGENTS.md` §5.2). Fuentes:

1. Canarias: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
   `7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo 18 quater completo (líneas 831-877 del
   texto fijado): apartados Uno a Cuatro.
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, artículos 56.3, 57 (líneas 2116-2131) y
   61 (normas 1.ª a 5.ª, líneas 2204-2229).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`350d53deca3df833843a44def78ed97678f8391a51a25aba6216057280e858e1`.

El artículo 18 quater sustituye las **cuantías** de los arts. 57 a 60 LIRPF, no sus supuestos: los
requisitos de derecho al mínimo los depura `Minimo_personal` (W1-11) y este módulo solo cambia los
importes. Las cuantías que se comprueban aquí son, literalmente, las del art. 18 quater:

| Art. 18 quater | Cuantía | Supuesto |
| :--- | :--- | :--- |
| Uno.a) | 5.606 € | mínimo del contribuyente, «con carácter general» |
| Uno.b) | + 1.162 € | «Cuando el contribuyente tenga una edad superior a 65 años» |
| Uno.b) | + 1.414 € | «Si la edad es superior a 75 años» (aumento **adicional**) |
| Dos.a) a d) | 2.424 / 2.727 / 4.040 / 4.545 € | primero, segundo, tercero y «cuarto y siguientes» |
| Dos, párrafo último | + 2.828 € | «Cuando el descendiente sea menor de 3 años» |
| Tres.a) | 1.162 € | mínimo por ascendientes, por cada uno |
| Tres.b) | + 1.414 € | «Cuando el ascendiente sea mayor de 75 años» |
| Cuatro.a) | 3.030 / 9.090 € | discapacidad del contribuyente ≥ 33 % / ≥ 65 % |
| Cuatro.b) | + 3.030 € | gastos de asistencia del contribuyente |
| Cuatro.c) | 3.030 / 9.090 € | por cada descendiente o ascendiente con discapacidad |
| Cuatro.d) | + 3.030 € | gastos de asistencia de cada descendiente o ascendiente |

Convenciones aplicadas, todas de ADR aceptados:

- «edad superior a 65/75 años» y «mayor de 75 años» son `completed_age >= N` (ADR 002, integrado en
  ADR 003 §1.3): quien cumple 65 o 75 años **en la fecha de devengo** ya tiene derecho al aumento.
- «menor de 3 años» es `completed_age < 3` (ADR 003 §1.3): el mismo día en que cumple tres años deja
  de sumar los 2.828 €.
- La edad se computa a la fecha de devengo (art. 61.3.ª LIRPF). Un aniversario que no existe en el
  año de referencia se recorta al último día del mes (`Fiscal_types.CompletedAge`, ADR 001 y ADR 003
  §2.2): quien nació el 29 de febrero cumple el 28 de febrero en los años no bisiestos.
- El prorrateo del art. 61.1.ª se arrastra en `decimal` y se convierte a `money` **una sola vez**, al
  final (ADR 003 §3.c.1 y §3.d.1). Por eso los casos con dos o más contribuyentes se calculan
  sumando las fracciones exactas y redondeando el total, no cada fracción; cada caso con redondeo
  diferencial lleva escritas las dos cadenas.
- Fallecimiento de descendiente o ascendiente: art. 61.4.ª LIRPF, «la cuantía será de 2.400 euros
  anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente», que
  **sustituye** la cuantía del art. 18 quater (ADR 004 §4; la ley canaria no fija cuantía propia para
  el fallecimiento) y alcanza también al aumento por menor de tres años y al de mayor de 75 años. El
  art. 61.4.ª **no** alcanza al mínimo por discapacidad de esa persona, que se computa íntegro con el
  grado que tuviera (ADR 004 §4).
- La condición de persona con discapacidad es el 33 % del art. 60.3 LIRPF y el grado igual o superior
  al 65 % es su escalón superior: ambas fronteras llegan al módulo como
  `Fiscal_types.DisabilityLevel` (`None` / `Between33And65` / `AtLeast65`), de modo que la frontera
  del 33 % se prueba en `None` frente a `Between33And65` y la del 65 % en `Between33And65` frente a
  `AtLeast65`. El aumento por gastos de asistencia de los apartados b) y d) se devenga por la doble
  condición —ayuda de terceras personas o movilidad reducida, **o** grado igual o superior al 65 por
  ciento— y presupone que haya mínimo por discapacidad: sin grado acreditado no hay «persona con
  discapacidad» y no se suma nada.
- El ordinal del art. 18 quater.Dos.a) a d) es el de la lista que aporta el llamador
  (`Minimo_personal` no reordena, nota 2 de su cabecera): cada lista se escribe de mayor a menor edad,
  de modo que el ordinal coincide con el orden natural de los descendientes.
- Aumento por menor de tres años en adopción o acogimiento: el art. 58.2, párrafo segundo, LIRPF
  extiende el aumento del menor de tres años a la ventana de adopción o acogimiento «con
  independencia de la edad del menor»; el art. 18 quater.Dos sustituye la cuantía (2.828), no el
  supuesto (ADR 004 §5).

Los umbrales de este ticket son **años y porcentajes**, no importes: no hay un trío «u − 0,01 / u /
u + 0,01» que probar, y la frontera se prueba en los valores exactos declarados por el backlog —65
años, 75 años, tres años, 33 % y 65 %— con el año anterior, el año exacto y el siguiente (ADR 003
§1.1 y §1.3). Los porcentajes del 33 % y del 65 % no son comparaciones del módulo sino el
`DisabilityLevel` que entrega el llamador, así que su frontera se prueba en el escalón del enum.

El ticket no declara la clase `negative_money` y por eso no hay ningún importe negativo: las cuantías
del art. 18 quater son fijas y positivas, y el único cociente del módulo es el del prorrateo del art.
61.1.ª, cuyo denominador es un número de contribuyentes y no un importe, de modo que su frontera
inferior se prueba en `0` con la clase `zero_divisor`.

**La escala autonómica queda fuera de este fichero.** El ticket es el mínimo personal y familiar
(art. 18 quater); la tabla de la escala, sus límites —el límite pertenece al tramo inferior, ADR 003
§1.2— y la coherencia de su columna «cuota íntegra» son el objeto de `W2-CA-01`
(`test_canarias_scale_oracle.catala_en.md`). Duplicar aquí esa tabla rompería el contrato de un ticket
por artículo (AGENTS.md §5.3).

## Art. 61.1.ª — el denominador del prorrateo

`zero_divisor`. El número de contribuyentes con derecho al mínimo de una persona (art. 61.1.ª) es el
divisor del prorrateo. Se declara una vez, para que el cero sea el mismo dato en todos los tests y se
vea el valor que recibe el módulo:

```catala
declaration scope W2CA02_Oracle_Zero_Contributors:
  output taxpayers_sharing_minimum content integer
```
```catala
scope W2CA02_Oracle_Zero_Contributors:
  # Art. 61.1.ª: «Cuando dos o más contribuyentes tengan derecho a la aplicación del
  # mínimo por descendientes, ascendientes o discapacidad … su importe se prorrateará
  # entre ellos por partes iguales». Con cero contribuyentes no hay reparto que hacer y
  # el importe legal no se reduce (Minimo_personal, nota 3: la división se protege con
  # Integer.max para que un valor fuera de contrato no divida por cero).
  definition taxpayers_sharing_minimum equals 0
```

## Art. 18 quater.Uno — mínimo del contribuyente (umbrales de 65 y 75 años)

«a) El mínimo del contribuyente será, con carácter general, de 5.606 euros anuales. b) Cuando el
contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.162 euros anuales. Si la
edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.414 euros anuales.»

```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_0:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_0:
  # Frontera inferior: edad 0. Mínimo general del art. 18 quater.Uno.a): 5.606.
  definition result.taxpayer_birth_date equals |2026-06-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,606
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_64:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_64:
  # u-1 del umbral de 65 años: nacido el 1 de enero de 1962, cumple 64 el 1 de enero
  # de 2026. Sin aumento: 5.606.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,606
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_65:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_65:
  # u del umbral de 65 años: con 65 cumplidos ya se tiene «edad superior a 65 años»
  # (ADR 002). 5.606 + 1.162 = 6.768.
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_66:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_66:
  # u+1 del umbral de 65 años: sigue en el primer aumento. 5.606 + 1.162 = 6.768
  # (aún no toca el de 75).
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_74:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_74:
  # u-1 del umbral de 75 años: se mantiene 5.606 + 1.162 = 6.768.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_75:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_75:
  # u del umbral de 75 años: el segundo aumento es «adicional», no sustitutivo.
  # 5.606 + 1.162 + 1.414 = 8.182.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,182
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Age_76:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Age_76:
  # u+1 del umbral de 75 años: 5.606 + 1.162 + 1.414 = 8.182.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,182
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Birthday_On_Accrual:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Birthday_On_Accrual:
  # boundary_dates: el 65.º aniversario cae en el mismo día del devengo, que es fin de
  # mes. La edad es 65, no 64: 5.606 + 1.162 = 6.768.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Birthday_Day_Before:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Birthday_Day_Before:
  # boundary_dates: el devengo es el día anterior al 65.º aniversario; el
  # contribuyente tiene 64 años ese día. Sin aumento: 5.606.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $5,606
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Leap_Age_74:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Leap_Age_74:
  # boundary_dates: nacido el 29 de febrero de 1952; en 2026 el aniversario se recorta
  # al 28 de febrero y ya ha cumplido 74 años (ADR 001). 5.606 + 1.162 = 6.768.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Leap_Day_Before_Age_73:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Leap_Day_Before_Age_73:
  # boundary_dates: el día anterior al aniversario recortado al 28 de febrero: tiene
  # 73 años, más de 65, así que lleva el aumento del art. 18 quater.Uno.b) pero no el
  # de los 75. 5.606 + 1.162 = 6.768.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $6,768
```
```catala
#[test]
declaration scope Test_W2CA02_Taxpayer_Leap_Age_75_Next_Year:
  output result scope Canarias_minimum.CanariasTaxpayerAllowance
scope Test_W2CA02_Taxpayer_Leap_Age_75_Next_Year:
  # boundary_dates: el mismo nacido el 29 de febrero, con el devengo en el aniversario
  # recortado de 2027: 75 años, los dos aumentos. 5.606 + 1.162 + 1.414 = 8.182.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2027-02-28|
  assertion result.regional_taxpayer_personal_allowance = $8,182
```

## Art. 18 quater.Dos — mínimo por descendientes (umbral de tres años)

«a) 2.424 euros anuales por el primer descendiente … b) 2.727 euros anuales por el segundo. c) 4.040
euros anuales por el tercero. d) 4.545 euros anuales por el cuarto y siguientes. Cuando el
descendiente sea menor de 3 años, la cuantía que corresponda al mínimo por descendientes, de las
indicadas en este artículo, se aumentará en 2.828 euros anuales.»

```catala
#[test]
declaration scope Test_W2CA02_Descendants_Empty_List:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Empty_List:
  # empty_and_singleton_list (extremo vacío): sin descendientes no hay mínimo que
  # sustituir. $0, no el importe del primer tramo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Singleton_Over_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Singleton_Over_Three:
  # empty_and_singleton_list (extremo de un elemento) y frontera superior del umbral
  # de tres años: un descendiente de 10 años. Primer tramo: 2.424.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Singleton_Under_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Singleton_Under_Three:
  # Frontera inferior del umbral de tres años: dos años cumplidos. 2.424 + 2.828 =
  # 5.252.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Exactly_Three_Years:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Exactly_Three_Years:
  # u del umbral de tres años: cumple tres el mismo día del devengo, que es fin de
  # mes. «menor de 3 años» es completed_age < 3 (ADR 003 §1.3): no hay aumento. 2.424.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Day_Before_Three_Years:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Day_Before_Three_Years:
  # u-1 del umbral de tres años: el devengo es el día anterior al tercer aniversario;
  # tiene dos años. 2.424 + 2.828 = 5.252.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Leap_Turns_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Leap_Turns_Three:
  # boundary_dates: nacido el 29 de febrero de 2024 con el devengo en el aniversario
  # recortado al 28 de febrero de 2027: tres años, sin aumento. 2.424.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,424
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Leap_Two_Years:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Leap_Two_Years:
  # boundary_dates: el día anterior al aniversario recortado: dos años, con aumento.
  # 2.424 + 2.828 = 5.252.
  definition result.accrual_date equals |2027-02-27|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Two:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Two:
  # Dos descendientes, ambos de más de tres años: 2.424 + 2.727 = 5.151.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,151
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Three:
  # Tres: 2.424 + 2.727 + 4.040 = 9.191.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,191
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Four:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Four:
  # Cuatro: 2.424 + 2.727 + 4.040 + 4.545 = 13.736. El cuarto entra por la letra d).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2013-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $13,736
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Five:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Five:
  # El quinto también entra por «cuarto y siguientes», con la misma cuantía que el
  # cuarto y sin aumento (ya tiene tres años): 13.736 + 4.545 = 18.281.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2013-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2023-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,281
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Fourth_With_Under_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Fourth_With_Under_Three:
  # El aumento del menor de tres años se suma al tramo que corresponda por ordinal,
  # también al «cuarto y siguientes»: 2.424 + 2.727 + 4.040 + (4.545 + 2.828) =
  # 16.564.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $16,564
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Adoption_Window_Over_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Adoption_Window_Over_Three:
  # Art. 58.2, párrafo segundo, LIRPF y ADR 004 §5: en adopción o acogimiento el
  # aumento se practica «con independencia de la edad del menor»; el art. 18
  # quater.Dos sustituye la cuantía (2.828), no el supuesto. 10 años: 2.424 + 2.828 =
  # 5.252.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Adoption_Window_No_Double_Increase:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Adoption_Window_No_Double_Increase:
  # Menor de tres años Y en la ventana de adopción: el aumento es uno solo, el del
  # art. 18 quater.Dos, párrafo último. 2.424 + 2.828 = 5.252, no 8.080.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,252
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Deceased:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Deceased:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el descendiente fallecido «la cuantía será de
  # 2.400 euros anuales», que sustituye el ordinal del art. 18 quater.Dos. Muere el 15
  # de marzo con 10 años: 2.400, no 2.424.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Deceased_Under_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Deceased_Under_Three:
  # El art. 61.4.ª sustituye «la cuantía» del mínimo por descendientes, de modo que
  # también desplaza el aumento por menor de tres años (Minimo_personal, nota 4). Dos
  # años a la fecha de fallecimiento (15 de marzo de 2026): 2.400, no 2.424 + 2.828.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Shared_By_Two:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Shared_By_Two:
  # Art. 61.1.ª: un descendiente con derecho en dos contribuyentes. 2.424 / 2 =
  # 1.212,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,212
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Three_Shared_By_Three:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Three_Shared_By_Three:
  # Art. 61.1.ª: los tres descendientes se comparten entre tres contribuyentes.
  # (2.424 + 2.727 + 4.040) / 3 = 9.191 / 3 = 3.063,666… -> 3.063,67, con un solo
  # redondeo final.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2019-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2021-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $3,063.67
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Single_Final_Rounding:
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Single_Final_Rounding:
  # Un solo redondeo al final (ADR 003 §3.c.1 y §3.d.1): 2.424 / 7 = 346,2857… y
  # (2.727 + 2.828) / 3 = 5.555 / 3 = 1.851,6667…; la suma exacta es 2.197,952381… ->
  # 2.197,95. Redondear cada fracción daría 346,29 + 1.851,67 = 2.197,96.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $2,197.95
```
```catala
#[test]
declaration scope Test_W2CA02_Descendants_Zero_Divisor:
  output divisor scope W2CA02_Oracle_Zero_Contributors
  output result scope Canarias_minimum.CanariasDescendantsAllowance
scope Test_W2CA02_Descendants_Zero_Divisor:
  # zero_divisor: 0 contribuyentes con derecho al mínimo del descendiente. El importe
  # del art. 18 quater.Dos.a) no se toca: 2.424.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  assertion result.regional_descendants_allowance = $2,424
```

## Art. 18 quater.Tres — mínimo por ascendientes (umbral de 75 años)

«a) 1.162 euros anuales por cada ascendiente que genere derecho a la aplicación del mínimo por
ascendientes. b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra
anterior se aumentará en 1.414 euros anuales.»

```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Empty_List:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Empty_List:
  # empty_and_singleton_list (extremo vacío): sin ascendientes, $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Age_70:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Age_70:
  # empty_and_singleton_list (extremo de un elemento): un ascendiente de 70 años.
  # 1.162.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,162
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Age_74:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Age_74:
  # u-1 del umbral de 75 años: 74 años, sin aumento. 1.162.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,162
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Age_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Age_75:
  # u del umbral de 75 años: «mayor de 75 años» es completed_age >= 75 (ADR 002).
  # 1.162 + 1.414 = 2.576.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Age_76:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Age_76:
  # u+1 del umbral de 75 años: 1.162 + 1.414 = 2.576, sin segundo escalón.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Birthday_On_Accrual:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Birthday_On_Accrual:
  # boundary_dates: el 75.º aniversario cae en el devengo, que es fin de mes.
  # 1.162 + 1.414 = 2.576.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Birthday_Day_Before:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Birthday_Day_Before:
  # boundary_dates: el devengo es el día anterior al 75.º aniversario; tiene 74 años.
  # Sin aumento: 1.162.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-30| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,162
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Leap_Age_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Leap_Age_75:
  # boundary_dates: nacido el 29 de febrero de 1952 con el devengo en el aniversario
  # recortado de 2027: 75 años. 1.162 + 1.414 = 2.576.
  definition result.accrual_date equals |2027-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2027-01-01| -- end: |2027-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,576
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Two:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Two:
  # Dos ascendientes sin llegar a 75: 1.162 + 1.162 = 2.324.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1958-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,324
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Two_One_Over_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Two_One_Over_75:
  # Uno de 70 (1.162) y otro de 78 (1.162 + 1.414 = 2.576): 3.738.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,738
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Deceased:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Deceased:
  # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido «la cuantía será de
  # 1.150 euros anuales», que sustituye la del art. 18 quater.Tres. Muere el 10 de mayo
  # con 80 años: 1.150, no 2.576.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-05-10| } -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Deceased_Over_75:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Deceased_Over_75:
  # El art. 61.4.ª sustituye la cuantía completa, de modo que también desplaza el
  # aumento del art. 18 quater.Tres.b). 78 años a la fecha de fallecimiento: 1.150.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-05-10| } -- death_date: Present content |2026-05-10| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Shared_By_Two:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Shared_By_Two:
  # Art. 61.1.ª: 1.162 / 2 = 581,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $581
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Shared_By_Three:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Shared_By_Three:
  # 2.576 / 3 = 858,666… -> 858,67, con un solo redondeo final.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $858.67
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Single_Final_Rounding:
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Single_Final_Rounding:
  # Un solo redondeo al final (ADR 003 §3.c.1): dos ascendientes de 75 años, cada uno
  # compartido entre tres. 2.576 / 3 = 858,666… (dos veces); la suma exacta es
  # 1.717,333… -> 1.717,33. Redondear cada fracción daría 858,67 + 858,67 = 1.717,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_ascendants_allowance = $1,717.33
```
```catala
#[test]
declaration scope Test_W2CA02_Ascendants_Zero_Divisor:
  output divisor scope W2CA02_Oracle_Zero_Contributors
  output result scope Canarias_minimum.CanariasAscendantsAllowance
scope Test_W2CA02_Ascendants_Zero_Divisor:
  # zero_divisor: 0 contribuyentes con derecho al mínimo del ascendiente. El importe
  # del art. 18 quater.Tres.a) no se toca: 1.162.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  assertion result.regional_ascendants_allowance = $1,162
```

## Art. 18 quater.Cuatro — mínimo por discapacidad (umbrales de 33 % y 65 %)

«a) El mínimo por discapacidad del contribuyente será de 3.030 euros anuales cuando sea una persona
que acredite un grado de discapacidad igual o superior al 33 % y 9.090 euros anuales cuando sea una
persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %. b) Dicho mínimo
se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales cuando acredite necesitar
ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.
c) El mínimo por discapacidad de ascendientes o descendientes será de 3.030 euros anuales por cada
uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo al que se
refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con
discapacidad, cualquiera que sea su edad. El mínimo será de 9.090 euros anuales, por cada uno de
ellos que acrediten un grado de discapacidad igual o superior al 65 %. d) Dicho mínimo se aumentará, en concepto de gastos de
asistencia, en 3.030 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda
de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.»

El aumento de los apartados b) y d) concede lo mismo por las dos ramas —«necesitar ayuda de terceras
personas o movilidad reducida, **o** un grado de discapacidad igual o superior al 65 %»—, de modo que
el grado del 65 % ya lo devenga sin el booleano de asistencia y, cuando concurren las dos, no se suma
dos veces. Los tres sumandos del scope son `internal`, así que cada caso aísla un sumando y los casos
combinados comprueban la suma.

```catala
#[test]
declaration scope Test_W2CA02_Disability_No_Disability_Empty_Lists:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_No_Disability_Empty_Lists:
  # Frontera inferior de todos los umbrales: sin grado y con las dos listas vacías
  # (empty_and_singleton_list). $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_No_Grade_With_Assistance:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_No_Grade_With_Assistance:
  # Sin grado acreditado no hay «persona con discapacidad» y el aumento del apartado
  # b) presupone el mínimo del apartado a): $0, no 3.030. Frontera inferior del 33 %
  # por el lado de la asistencia.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Taxpayer_33:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Taxpayer_33:
  # u del umbral del 33 % (art. 60.3 LIRPF: «igual o superior al 33 por ciento»), sin
  # ayuda de terceras personas: 3.030 del art. 18 quater.Cuatro.a).
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Taxpayer_33_Assistance:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Taxpayer_33_Assistance:
  # El apartado b) por su primera rama (ayuda de terceras personas o movilidad
  # reducida): 3.030 + 3.030 = 6.060.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $6,060
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Taxpayer_65:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Taxpayer_65:
  # u del umbral del 65 %: 9.090. El apartado b) se devenga por su segunda rama («o un
  # grado de discapacidad igual o superior al 65 %»), así que se suma 3.030 aunque el
  # booleano de asistencia sea falso: 9.090 + 3.030 = 12.120.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Taxpayer_65_Assistance_No_Double:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Taxpayer_65_Assistance_No_Double:
  # Con grado del 65 % y además ayuda de terceras personas el aumento se suma una sola
  # vez: 9.090 + 3.030 = 12.120, no 15.150.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Descendant_33:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Descendant_33:
  # empty_and_singleton_list: un descendiente con grado entre el 33 % y el 65 %, sin
  # ayuda. Art. 18 quater.Cuatro.c), primer inciso: 3.030. El contribuyente no tiene
  # discapacidad.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Descendant_65:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Descendant_65:
  # Descendiente con grado igual o superior al 65 %: 9.090 del segundo inciso del
  # apartado c) más 3.030 del d) (se devenga por el propio grado): 12.120.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $12,120
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Descendant_33_Assistance:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Descendant_33_Assistance:
  # Grado entre el 33 % y el 65 % con ayuda de terceras personas: 3.030 + 3.030 =
  # 6.060.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $6,060
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Two_Descendants:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Two_Descendants:
  # Uno con grado entre el 33 % y el 65 % y ayuda (3.030 + 3.030 = 6.060) y otro con
  # grado del 65 % (9.090 + 3.030 = 12.120): 6.060 + 12.120 = 18.180.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $18,180
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Descendant_No_Grade_With_Assistance:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Descendant_No_Grade_With_Assistance:
  # La lista que genera derecho trae un descendiente sin grado: no suma en el mínimo
  # por discapacidad (solo cuentan «los … que sean personas con discapacidad», art.
  # 60.2 LIRPF y art. 18 quater.Cuatro.c), aunque el booleano de asistencia esté a
  # cierto: no hay mínimo que aumentar. $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Ascendant_65:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Ascendant_65:
  # empty_and_singleton_list: un ascendiente con grado igual o superior al 65 % y
  # ayuda de terceras personas: 9.090 + 3.030 = 12.120.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $12,120
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Two_Ascendants:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Two_Ascendants:
  # Dos ascendientes con grado entre el 33 % y el 65 % y sin ayuda: 3.030 + 3.030 =
  # 6.060.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-02-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $6,060
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Triple_Sum:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Triple_Sum:
  # Los tres mínimos del art. 60 LIRPF a la vez (el art. 18 quater los suma): 6.060 del
  # contribuyente (3.030 + 3.030) + 18.180 de los descendientes (6.060 + 12.120) +
  # 12.120 del ascendiente = 36.360.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1946-02-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_disability_allowance = $36,360
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Descendant_Shared_By_Two:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Descendant_Shared_By_Two:
  # Art. 61.1.ª: el mínimo por discapacidad de un descendiente también se prorratea.
  # 3.030 / 2 = 1.515,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $1,515
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Descendant_Shared_By_Three:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Descendant_Shared_By_Three:
  # 3.030 / 3 = 1.010,00 exactos.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $1,010
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Single_Final_Rounding:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Single_Final_Rounding:
  # Un solo redondeo al final (ADR 003 §3.c.1): 3.030 / 9 = 336,666… y 12.120 / 9 =
  # 1.346,666…; la suma exacta es 1.683,333… -> 1.683,33. Redondear cada fracción
  # daría 336,67 + 1.346,67 = 1.683,34.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 9 };
       Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 9 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $1,683.33
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Deceased_Descendant_Keeps_Disability:
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Deceased_Descendant_Keeps_Disability:
  # ADR 004 §4: el art. 61.4.ª sustituye la cuantía del mínimo por descendientes, no la
  # del mínimo por discapacidad de esa persona, que se computa íntegro con el grado que
  # tuviera: 3.030, no 2.400 ni $0.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```
```catala
#[test]
declaration scope Test_W2CA02_Disability_Zero_Divisor:
  output divisor scope W2CA02_Oracle_Zero_Contributors
  output result scope Canarias_minimum.CanariasDisabilityAllowance
scope Test_W2CA02_Disability_Zero_Divisor:
  # zero_divisor: 0 contribuyentes con derecho al mínimo por discapacidad del
  # descendiente. El importe del art. 18 quater.Cuatro.c) no se toca: 3.030.
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: divisor.taxpayers_sharing_minimum }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_disability_allowance = $3,030
```

## Art. 56.3 LIRPF — suma del mínimo personal y familiar autonómico

«El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos
por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta
Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que …
hayan sido aprobados por la Comunidad Autónoma.»

```catala
#[test]
declaration scope Test_W2CA02_PersonalAndFamily_Zero:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_PersonalAndFamily_Zero:
  # Frontera inferior: los cuatro mínimos a 0. La suma no inventa un importe: $0.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
```catala
#[test]
declaration scope Test_W2CA02_PersonalAndFamily_One_Cent:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_PersonalAndFamily_One_Cent:
  # Un céntimo en el contribuyente y cero en el resto: 0,01 + 0 + 0 + 0 = 0,01. La
  # suma de cuatro importes en `money` es exacta y no redondea.
  definition result.regional_taxpayer_personal_allowance equals $0.01
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0.01
```
```catala
#[test]
declaration scope Test_W2CA02_PersonalAndFamily_General:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_PersonalAndFamily_General:
  # Contribuyente de 75 años (8.182), un descendiente de dos años (5.252), un
  # ascendiente de 70 años (1.162) y una discapacidad del 33 % sin asistencia (3.030):
  # 8.182 + 5.252 + 1.162 + 3.030 = 17.626.
  definition result.regional_taxpayer_personal_allowance equals $8,182
  definition result.regional_descendants_allowance equals $5,252
  definition result.regional_ascendants_allowance equals $1,162
  definition result.regional_disability_allowance equals $3,030
  assertion result.regional_personal_and_family_allowance = $17,626
```
```catala
#[test]
declaration scope Test_W2CA02_PersonalAndFamily_Prorated:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_PersonalAndFamily_Prorated:
  # Los mínimos ya prorrateados y redondeados de los casos de este fichero (8.182 del
  # contribuyente, 2.197,95 de los descendientes, 1.717,33 de los ascendientes y
  # 1.683,33 de la discapacidad): 8.182,00 + 2.197,95 + 1.717,33 + 1.683,33 =
  # 13.780,61. La suma es exacta en `money`: cada mínimo ya lleva su único redondeo.
  definition result.regional_taxpayer_personal_allowance equals $8,182
  definition result.regional_descendants_allowance equals $2,197.95
  definition result.regional_ascendants_allowance equals $1,717.33
  definition result.regional_disability_allowance equals $1,683.33
  assertion result.regional_personal_and_family_allowance = $13,780.61
```
```catala
#[test]
declaration scope Test_W2CA02_PersonalAndFamily_Maximums:
  output result scope Canarias_minimum.CanariasPersonalAndFamilyAllowance
scope Test_W2CA02_PersonalAndFamily_Maximums:
  # Suma de los importes máximos de este módulo: contribuyente de 75 años o más
  # (8.182), cinco descendientes (18.281), dos ascendientes de 75 años o más (5.152) y
  # la discapacidad del triple sumando (36.360): 8.182 + 18.281 + 5.152 + 36.360 =
  # 67.975.
  definition result.regional_taxpayer_personal_allowance equals $8,182
  definition result.regional_descendants_allowance equals $18,281
  definition result.regional_ascendants_allowance equals $5,152
  definition result.regional_disability_allowance equals $36,360
  assertion result.regional_personal_and_family_allowance = $67,975
```
