> Using BalearicIslands_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-IB-02 Incremento del 10 % del mínimo personal y familiar autonómico

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado
de la Comunitat Autònoma de les Illes Balears
(`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`, BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`) y de los arts. 57 a 61 LIRPF
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`), sin ejecutar el módulo. No se ha leído el
código del Coder ni sus tests.

## Texto fijado de la comunidad (copia literal, líneas 222–241)

```text
#### Sección 2.ª Mínimo personal y familiar

> <small>Se modifica por la disposición final 2.2 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

###### Artículo 2. Incremento del mínimo personal y familiar.

Se incrementan en un 10 % los importes correspondientes a los mínimos del contribuyente, por descendientes y por discapacidad, que forman parte del mínimo personal y familiar, siguientes:

a) El mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años.

b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes.

c) El mínimo por ascendientes.

d) El mínimo por discapacidad.

> <small>Se modifica por el art. 1 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

> <small>Se modifica por la disposición final 2.3 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>
```

## Cuentas de partida

La enumeración del art. 2 es **cerrada** («siguientes:»). El 10 % alcanza solo a las cuatro letras y,
dentro de ellas, solo a las cuantías que cada letra nombra. Las cuantías no nombradas se quedan en su
importe estatal.

Cuantías estatales (cita literal):

- Art. 57.1: «El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.»
- Art. 57.2: «Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en
  1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará **adicionalmente**
  en 1.400 euros anuales.»
- Art. 58.1: «2.400 euros anuales por el primero. / 2.700 euros anuales por el segundo. / 4.000 euros
  anuales por el tercero. / 4.500 euros anuales por el cuarto y siguientes.»
- Art. 58.2: «Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado 1
  anterior se aumentará en 2.800 euros anuales.»
- Art. 59.1: «El mínimo por ascendientes será de 1.150 euros anuales, por cada uno de ellos mayor de
  65 años o con discapacidad cualquiera que sea su edad …»; art. 59.2: «Cuando el ascendiente sea
  mayor de 75 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 1.400 euros
  anuales.»
- Art. 60.1: «… 3.000 euros anuales cuando sea una persona con discapacidad y 9.000 euros anuales
  cuando … acredite un grado de discapacidad igual o superior al 65 por ciento. Dicho mínimo se
  aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales cuando acredite necesitar
  ayuda de terceras personas o movilidad reducida, **o un grado de discapacidad igual o superior al
  65 por ciento**.»
- Art. 60.2: «… 3.000 euros anuales por cada uno de los descendientes o ascendientes … que sean
  personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.000 euros anuales, por
  cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento. Dicho
  mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales por cada
  ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida,
  **o un grado de discapacidad igual o superior al 65 por ciento**.»
- Art. 61.4.ª: «… en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al
  mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros
  anuales por ese descendiente o ascendiente, respectivamente.»

Aritmética a mano del incremento del 10 % sobre las letras del art. 2:

| Letra | Cuantía estatal | × 10 % | Importe autonómico |
| :--- | ---: | :--- | ---: |
| 2.a) incremento > 65 años | 1.150,00 | 1.150 × 1,1 | $1,265.00 |
| 2.a) incremento > 75 años | 1.400,00 | 1.400 × 1,1 | $1,540.00 |
| 2.b) segundo descendiente | 2.700,00 | 2.700 × 1,1 | $2,970.00 |
| 2.b) tercer descendiente | 4.000,00 | 4.000 × 1,1 | $4,400.00 |
| 2.b) cuarto y siguientes | 4.500,00 | 4.500 × 1,1 | $4,950.00 |
| 2.c) por ascendiente | 1.150,00 | 1.150 × 1,1 | $1,265.00 |
| 2.c) ascendiente > 75 años | 1.400,00 | 1.400 × 1,1 | $1,540.00 |
| 2.d) discapacidad 33 %–64 % | 3.000,00 | 3.000 × 1,1 | $3,300.00 |
| 2.d) discapacidad ≥ 65 % | 9.000,00 | 9.000 × 1,1 | $9,900.00 |
| 2.d) gastos de asistencia | 3.000,00 | 3.000 × 1,1 | $3,300.00 |

Cuantías que **no** se incrementan (letra no enumerada o supuesto no nombrado) y que por tanto
conservan su importe estatal:

| Concepto | Por qué no se incrementa | Importe |
| :--- | :--- | ---: |
| Mínimo general del contribuyente | No está en la enumeración cerrada del art. 2 (la letra a) nombra solo al mayor de 65 y de 75) | $5,550.00 |
| Primer descendiente | Art. 2.b) nombra «el segundo, el tercero y el cuarto y siguientes» | $2,400.00 |
| Aumento por descendiente menor de 3 años | Art. 2.b) no lo nombra (es del art. 58.2, no del 58.1) | $2,800.00 |
| Descendiente o ascendiente fallecido | La cuantía del art. 61.4.ª no es la del art. 58.1 ni la del 59.1–2 que la letra incrementa | $2,400.00 / $1,150.00 |

Totales que usan los escenarios:

| Supuesto | Cálculo | Importe |
| :--- | :--- | ---: |
| Contribuyente hasta 64 años | 5.550,00 | $5,550.00 |
| Contribuyente de 65 a 74 años | 5.550,00 + 1.265,00 | $6,815.00 |
| Contribuyente de 75 o más años | 5.550,00 + 1.265,00 + 1.540,00 | $8,355.00 |
| Un descendiente de 10 años | 2.400,00 | $2,400.00 |
| Un descendiente de 2 años | 2.400,00 + 2.800,00 | $5,200.00 |
| Dos descendientes (10 y 8 años) | 2.400,00 + 2.970,00 | $5,370.00 |
| Tres descendientes | 2.400,00 + 2.970,00 + 4.400,00 | $9,770.00 |
| Cuatro descendientes | 2.400,00 + 2.970,00 + 4.400,00 + 4.950,00 | $14,720.00 |
| Cinco descendientes | 14.720,00 + 4.950,00 | $19,670.00 |
| Segundo descendiente de 2 años | 2.400,00 + 2.970,00 + 2.800,00 | $8,170.00 |
| Ascendiente de 70 años | 1.265,00 | $1,265.00 |
| Ascendiente de 75 o más años | 1.265,00 + 1.540,00 | $2,805.00 |
| Discapacidad del contribuyente, 33 %–64 %, sin asistencia | 3.300,00 | $3,300.00 |
| Discapacidad del contribuyente, 33 %–64 %, con asistencia | 3.300,00 + 3.300,00 | $6,600.00 |
| Discapacidad del contribuyente, ≥ 65 % | 9.900,00 + 3.300,00 (art. 60.1, párrafo segundo) | $13,200.00 |
| Discapacidad por cada descendiente o ascendiente, ≥ 65 % | 9.900,00 + 3.300,00 (art. 60.2, párrafo segundo) | $13,200.00 |

## Fronteras, clases de entrada y ausencia de escala

Los **umbrales** del ticket son edades (65, 75 y 3 años), no importes: la ley no condiciona ningún
resultado a superar 5.550,00, 1.265,00, 1.540,00, 2.400,00, 2.970,00, 4.400,00, 4.950,00, 2.800,00,
3.300,00 ni 9.900,00 euros, así que esas cuantías no tienen `u-0.01`, `u` ni `u+0.01` que probar; su
prueba es que el importe esperado identifique sin ambigüedad qué cuantía se aplicó (5.550,00, 6.815,00
y 8.355,00 son tres resultados distintos, y el 10 % sobre el mínimo general daría 6.105,00, que no
aparece en ningún escenario). Cada umbral de edad se recorre en `u-1`, `u` y `u+1` años cumplidos y
además en el día exacto del aniversario, porque la edad se mide a la fecha de devengo (art. 61.3.ª
LIRPF; ADR 001 y ADR 002) y «mayor de 65», «mayor de 75» y «menor de tres» se modelan como
`completed_age >= 65`, `completed_age >= 75` y `completed_age < 3` (ADR 003 §1.3).

Clases de entrada del ticket: `empty_and_singleton_list` (listas vacías y de un solo elemento en los
tres scopes con listas) y `zero_divisor` (`taxpayers_sharing_minimum` a 0 y negativo, acotado con
`Integer.max of (n, 1)`). Se añade la evidencia de un importe negativo literal y de fechas de fin de
mes y 29 de febrero bisiesto.

Este módulo **no tiene escala autonómica**: es el mínimo personal y familiar del art. 56.3 LIRPF, no
el gravamen. No hay tramos que probar en sus límites ni columna «cuota íntegra» del BOE que
contrastar; la escala balear es otro ticket.

Las listas `allowance_generating_descendants` y `allowance_generating_ascendants` llegan ya
depuradas por `Minimo_personal` (arts. 58.1, 59.1, 61.1.ª párrafo segundo, 61.2.ª y 61.5.ª): este
módulo no vuelve a filtrar y ningún escenario de este fichero prueba ese filtrado. El prorrateo del
art. 61.1.ª se hace por persona (`taxpayers_sharing_minimum` de cada una), en `decimal` y con un
único redondeo final (ADR 003 §3.c.1 y §3.d).

## Artículo 2.a) y art. 57 — mínimo del contribuyente

```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_0:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_0:
  # Punto 0 de la escalera de edades: nacido el mismo día del devengo, 0 años.
  definition result.taxpayer_birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_64_General_Not_Incremented:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_64_General_Not_Incremented:
  # u-1 del umbral 65: 5.550,00 sin ningún aumento. Este caso discrimina la lectura
  # del art. 2: si el 10 % alcanzara al mínimo general, el importe sería 6.105,00.
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_65_Threshold:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_65_Threshold:
  # u del umbral 65: 5.550,00 + 1.265,00 = 6.815,00 (ADR 002: el año exacto cumple).
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_66:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_66:
  # u+1 del umbral 65: el aumento no cambia por encima del umbral.
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_74:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_74:
  # u-1 del umbral 75: sigue sin el aumento adicional de 1.540,00.
  definition result.taxpayer_birth_date equals |1952-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_75_Threshold:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_75_Threshold:
  # u del umbral 75: 5.550,00 + 1.265,00 + 1.540,00 = 8.355,00. El art. 57.2 dice
  # «adicionalmente» y el art. 2.a) incrementa los dos aumentos: se acumulan.
  definition result.taxpayer_birth_date equals |1951-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_76:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_76:
  # u+1 del umbral 75.
  definition result.taxpayer_birth_date equals |1950-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Age_100_Ceiling:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Age_100_Ceiling:
  # Techo de la escalera de edades: no hay un tercer aumento.
  definition result.taxpayer_birth_date equals |1926-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Day_Before_65:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Day_Before_65:
  # Nacido el 31-12-1961 y devengo el 30-12-2026: 64 cumplidos, sin aumento (art. 61.3.ª).
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_On_65th_Birthday:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_On_65th_Birthday:
  # El mismo contribuyente, devengado el 31-12-2026: cumple 65 y pasa a 6.815,00.
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Day_Before_75:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Day_Before_75:
  # Nacido el 31-12-1951 y devengo el 30-12-2026: 74 cumplidos, sin el aumento de 75.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-30|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_On_75th_Birthday:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_On_75th_Birthday:
  # El mismo contribuyente, devengado el 31-12-2026: cumple 75 y pasa a 8.355,00.
  definition result.taxpayer_birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $8,355.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Month_End_Day_Before_65:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Month_End_Day_Before_65:
  # Nacido el 28-02-1961 (fin de mes) y devengo el 27-02-2026: 64 cumplidos.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $5,550.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Month_End_On_65th_Birthday:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Month_End_On_65th_Birthday:
  # Devengo el 28-02-2026: cumple 65 y aplica el aumento.
  definition result.taxpayer_birth_date equals |1961-02-28|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_29_February_Day_Before:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_29_February_Day_Before:
  # Nacido el 29-02-1960 (año bisiesto). En 2026, no bisiesto, el aniversario se recorta al
  # 28-02 (ADR 003 §2.2): el 27-02-2026 todavía tiene 65 cumplidos, no 66.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-27|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_29_February_On_Anniversary:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_29_February_On_Anniversary:
  # El 28-02-2026 cumple 66: el año se cumple el último día de febrero, no el 01-03.
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_29_February_Age_74:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_29_February_Age_74:
  # Nacido el 29-02-1952: en 2026 tiene 74 cumplidos (recorte al 28-02), no 75.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2026-02-28|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2a_Adr007_Control_Case:
  output result scope BalearicIslands_minimum.BalearicIslandsTaxpayerAllowance
scope Test_Oracle_IB_W2IB02_Art2a_Adr007_Control_Case:
  # Caso de control numérico de ADR 007 §4: nacido el 15-03-1960, devengo 31-12-2026,
  # 66 años cumplidos, sin descendientes, ascendientes ni discapacidad. 5.550,00 +
  # 1.265,00 = 6.815,00. La lectura que incrementara el mínimo general daría 7.370,00.
  definition result.taxpayer_birth_date equals |1960-03-15|
  definition result.accrual_date equals |2026-12-31|
  assertion result.regional_taxpayer_personal_allowance = $6,815.00
```

## Artículo 2.b) y art. 58 — mínimo por descendientes

El orden de la lista es el del art. 58.1 y lo fija el llamador (`Minimo_personal`, nota 2): el primer
elemento es «el primero», el segundo «el segundo», y a partir del cuarto todos llevan 4.950,00.

```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_No_Descendants:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_No_Descendants:
  # Frontera inferior y empty_and_singleton_list por la lista vacía: $0,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Single_First_Descendant:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Single_First_Descendant:
  # empty_and_singleton_list por la lista de un elemento: primer descendiente de 10 años,
  # 2.400,00 sin incremento (el art. 2.b) no nombra al primero).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Under_Three_Age_0:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Under_Three_Age_0:
  # Nacido el mismo día del devengo: 0 años, «menor de tres». 2.400,00 + 2.800,00 del
  # art. 58.2, que el art. 2.b) no incrementa: 5.200,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2026-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art58_2_Under_Three_Age_2:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art58_2_Under_Three_Age_2:
  # u-1 del umbral de 3 años: 2 años cumplidos, sigue siendo «menor de tres».
  # 2.400,00 + 2.800,00 = 5.200,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art58_2_Under_Three_Age_3:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art58_2_Under_Three_Age_3:
  # u del umbral de 3 años: 3 cumplidos, ya no es «menor de tres» (ADR 003 §1.3: el año
  # exacto queda fuera). Sin el aumento de 2.800,00: 2.400,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art58_2_Under_Three_Age_4:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art58_2_Under_Three_Age_4:
  # u+1 del umbral de 3 años: 4 cumplidos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art58_2_Day_Before_Third_Birthday:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art58_2_Day_Before_Third_Birthday:
  # Nacido el 31-12-2023 y devengo el 30-12-2026: 2 años, con el aumento. 5.200,00.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art58_2_On_Third_Birthday:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art58_2_On_Third_Birthday:
  # El mismo descendiente, devengado el 31-12-2026: cumple 3 y pierde el aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art58_2_29_February_Under_Three:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art58_2_29_February_Under_Three:
  # Nacido el 29-02-2024 y devengo el 28-02-2026 (aniversario recortado al 28-02,
  # ADR 003 §2.2): 2 años, «menor de tres». 2.400,00 + 2.800,00 = 5.200,00.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Two_Descendants:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Two_Descendants:
  # Primero 2.400,00 (sin incremento) + segundo 2.970,00 (2.700 × 1,1) = 5.370,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,370.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Three_Descendants:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Three_Descendants:
  # 2.400,00 + 2.970,00 + 4.400,00 (4.000 × 1,1) = 9.770,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,770.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Four_Descendants:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Four_Descendants:
  # 2.400,00 + 2.970,00 + 4.400,00 + 4.950,00 (4.500 × 1,1) = 14.720,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,720.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Five_Descendants_Fourth_And_Following:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Five_Descendants_Fourth_And_Following:
  # «el cuarto y siguientes»: 14.720,00 + 4.950,00 = 19.670,00. El quinto no cambia de
  # cuantía respecto del cuarto. Nace el 1 de junio de 2023 para que a la fecha de devengo tenga
  # más de tres años y no entre el aumento de 2.800 euros del art. 58.2 LIRPF, que no es lo que
  # discrimina este caso (corrección del Integrador: con 2025 el quinto era menor de tres años).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2020-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2022-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2023-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $19,670.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Second_Under_Three:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Second_Under_Three:
  # El aumento del art. 58.2 se suma a la cuantía del tramo que corresponda: primer
  # descendiente 2.400,00 + segundo (2.970,00 + 2.800,00) = 8.170,00. El 2.800,00 no se
  # incrementa (3.080,00 sería el 10 %), pero sí se conserva.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $8,170.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Second_By_Two:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Second_By_Two:
  # Art. 61.1.ª por persona: el segundo descendiente se reparte entre dos contribuyentes.
  # 2.400,00 + 2.970,00 / 2 = 2.400,00 + 1.485,00 = 3.885,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $3,885.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_First_Under_Three_By_Two:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_First_Under_Three_By_Two:
  # El art. 61.1.ª divide el mínimo de esa persona, que incluye el aumento del art. 58.2:
  # (2.400,00 + 2.800,00) / 2 = 2.600,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $2,600.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Seven_Single_Rounding:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Seven_Single_Rounding:
  # 2.400,00 / 7 = 342,857142… y 2.970,00 / 7 = 424,285714… La suma en `decimal` es
  # 767,142857… y se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d): $767.14.
  # Redondear cada parte antes de sumar daría 342,86 + 424,29 = 767,15.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_allowance = $767.14
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Zero_Clamped_To_One:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Zero_Clamped_To_One:
  # zero_divisor: un 0 está fuera de la precondición (entero >= 1) y se acota con
  # `Integer.max of (n, 1)`: no hay división por cero y el descendiente computa íntegro.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Negative_Clamped_To_One:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
  internal sharing_divisor content integer
scope Test_Oracle_IB_W2IB02_Art61_1_Sharing_Negative_Clamped_To_One:
  # Un divisor negativo tampoco está en el contrato: se acota a 1 y no invierte el signo
  # del importe. 2.400,00, no -2.400,00 ni -800,00.
  definition sharing_divisor equals -3
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Second_Descendant:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Second_Descendant:
  # Cadena de excepciones: el art. 61.4.ª sustituye «la cuantía» del mínimo de esa
  # persona por 2.400,00 euros, y ese importe no es ninguno de los que el art. 2.b)
  # incrementa. Primer descendiente vivo 2.400,00 + segundo fallecido 2.400,00 = 4.800,00
  # (no 5.370,00 con 2.970,00, ni 2.640,00 con el 10 % sobre el 61.4.ª).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $4,800.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Under_Three:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Under_Three:
  # El art. 61.4.ª prevalece también sobre el aumento del art. 58.2: el descendiente
  # fallecido con 2 años da 2.400,00, no 5.200,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-31| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2b_Negative_Income_Literal:
  output result scope BalearicIslands_minimum.BalearicIslandsDescendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2b_Negative_Income_Literal:
  # Importe negativo literal en los datos de rentas del descendiente. Este scope no
  # filtra (la depuración es de Minimo_personal), así que la cuantía no cambia: 2.400,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```

## Artículo 2.c) y art. 59 — mínimo por ascendientes

```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2c_No_Ascendants:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2c_No_Ascendants:
  # Lista vacía: $0,00 (empty_and_singleton_list, extremo vacío).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_ascendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2c_Single_Under_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2c_Single_Under_75:
  # Lista de un elemento, ascendiente de 70 años: 1.265,00 (1.150 × 1,1), sin el
  # aumento del art. 59.2.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art59_2_Age_74:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art59_2_Age_74:
  # u-1 del umbral 75 del art. 59.2: 1.265,00 sin el aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art59_2_Age_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art59_2_Age_75:
  # u del umbral 75: 1.265,00 + 1.540,00 = 2.805,00 (ADR 002: el año exacto cumple).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art59_2_Age_76:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art59_2_Age_76:
  # u+1 del umbral 75.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art59_2_Day_Before_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art59_2_Day_Before_75:
  # Nacido el 31-12-1951 y devengo el 30-12-2026: 74 cumplidos, sin aumento.
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art59_2_On_75th_Birthday:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art59_2_On_75th_Birthday:
  # Devengo el 31-12-2026: cumple 75 y pasa a 2.805,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $2,805.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art59_2_29_February_Age_74:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art59_2_29_February_Age_74:
  # Nacido el 29-02-1952: en 2026 el aniversario se recorta al 28-02 y cumple 74, no 75.
  definition result.accrual_date equals |2026-02-28|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1952-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2c_Two_Ascendants_Mixed:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2c_Two_Ascendants_Mixed:
  # 1.265,00 (70 años) + 2.805,00 (76 años) = 4.070,00: el aumento es por cada ascendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $4,070.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2c_Three_Ascendants_All_Over_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2c_Three_Ascendants_All_Over_75:
  # 2.805,00 × 3 = 8.415,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1949-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1948-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $8,415.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Ascendant_Sharing_Two_Over_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Ascendant_Sharing_Two_Over_75:
  # (1.265,00 + 1.540,00) / 2 = 2.805,00 / 2 = 1.402,50: el aumento también se prorratea.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $1,402.50
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Ascendant_Sharing_Per_Person:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Ascendant_Sharing_Per_Person:
  # Prorrateo por persona: 1.265,00 / 2 = 632,50 y 2.805,00 / 4 = 701,25. Total 1.333,75.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 4 }]
  assertion result.regional_ascendants_allowance = $1,333.75
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Ascendants_Single_Rounding:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Ascendants_Single_Rounding:
  # Dos ascendientes de 70 años, cada uno compartido por siete contribuyentes:
  # 1.265,00 / 7 = 180,714285… cada uno; la suma en `decimal` es 361,428571… y se
  # convierte una sola vez: $361.43 (redondear cada parte daría 180,71 + 180,71 = 361,42).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 7 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1955-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_ascendants_allowance = $361.43
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Ascendant_Sharing_Zero_Clamped:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Ascendant_Sharing_Zero_Clamped:
  # zero_divisor: 0 se acota a 1 con `Integer.max of (n, 1)`; el ascendiente computa íntegro.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Ascendant_Over_75:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Ascendant_Over_75:
  # Cadena de excepciones: fallecido el 15-03-2026 con 75 años. El art. 61.4.ª sustituye
  # «la cuantía» por 1.150,00 euros, que no es la del art. 59.1–2 que el art. 2.c)
  # incrementa: $1,150.00, no 2.805,00 ni 1.265,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1951-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-03-15| } -- death_date: Present content |2026-03-15| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,150
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Ascendant_Sharing_Two:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_Ascendant_Sharing_Two:
  # El prorrateo del art. 61.1.ª se aplica sobre la cuantía del art. 61.4.ª:
  # 1.150,00 / 2 = 575,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_ascendants_allowance = $575
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_And_Living:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art61_4_Deceased_And_Living:
  # 1.150,00 (fallecido) + 2.805,00 (vivo de 76 años) = 3.955,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-06-30| } -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Ascendant { -- ascendant_birth_date: |1950-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $3,955.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2c_Negative_Income_Literal:
  output result scope BalearicIslands_minimum.BalearicIslandsAscendantsAllowance
scope Test_Oracle_IB_W2IB02_Art2c_Negative_Income_Literal:
  # Importe negativo literal en las rentas del ascendiente: no altera la cuantía (el
  # filtro del art. 59.1 es de Minimo_personal). 1.265,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_allowance = $1,265.00
```

## Artículo 2.d) y art. 60 — mínimo por discapacidad

El scope no recibe `accrual_date`: el art. 60 fija las cuantías «cualquiera que sea su edad», sin
umbral de edad que computar. Los tipos del 33 % y del 65 % no son porcentajes de entrada sino el
constructor del enumerado `Fiscal_types.DisabilityLevel`: la frontera del 33 % se prueba en `None`
frente a `Between33And65` (art. 60.3 LIRPF: «igual o superior al 33 por ciento») y la del 65 % en
`Between33And65` frente a `AtLeast65`.

```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_No_Disability:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_No_Disability:
  # Frontera inferior: sin discapacidad del contribuyente y las dos listas vacías ($0,00
  # en los cuatro outputs; además empty_and_singleton_list por la lista vacía).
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
declaration scope Test_Oracle_IB_W2IB02_Art2d_Contributor_33:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Contributor_33:
  # u del umbral del 33 %: grado igual o superior al 33 % e inferior al 65 %, sin
  # asistencia. 3.000 × 1,1 = 3.300,00.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $3,300.00
  assertion result.regional_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Contributor_33_Assistance:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Contributor_33_Assistance:
  # Art. 60.1, párrafo segundo, incrementado: 3.300,00 + 3.300,00 = 6.600,00.
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $6,600.00
  assertion result.regional_disability_allowance = $6,600.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Contributor_65:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Contributor_65:
  # u del umbral del 65 %: 9.000 × 1,1 = 9.900,00 más el aumento por gastos de
  # asistencia, que el art. 60.1 devenga por el propio grado («o un grado de
  # discapacidad igual o superior al 65 por ciento»), incrementado: 3.300,00.
  # 9.900,00 + 3.300,00 = 13.200,00.
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200.00
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Contributor_65_No_Double_Increase:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Contributor_65_No_Double_Increase:
  # Concurren las dos ramas del párrafo segundo del art. 60.1 (grado del 65 % y ayuda de
  # terceras personas): el aumento es uno solo, porque la condición es disyuntiva y es la
  # misma definición. 9.900,00 + 3.300,00 = 13.200,00, no 16.500,00 (ADR 003 §4.3).
  definition result.contributor_disability_level equals AtLeast65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $13,200.00
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Assistance_Without_Disability:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Assistance_Without_Disability:
  # Frontera baja del booleano de asistencia: sin grado acreditado no hay «persona con
  # discapacidad» (art. 60.3) ni mínimo que aumentar. $0,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_contributor_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Descendant_33_Singleton:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Descendant_33_Singleton:
  # Lista de un elemento (empty_and_singleton_list) con un descendiente con discapacidad
  # del 33 % al 64 % y sin ayuda: 3.300,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300.00
  assertion result.regional_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Descendant_33_Assistance:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Descendant_33_Assistance:
  # 3.300,00 + 3.300,00 = 6.600,00 (art. 60.2, párrafo segundo, incrementado).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $6,600.00
  assertion result.regional_disability_allowance = $6,600.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Descendant_65:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Descendant_65:
  # Descendiente con grado igual o superior al 65 %: 9.900,00 + 3.300,00 = 13.200,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $13,200.00
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Descendant_Without_Disability_Excluded:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Descendant_Without_Disability_Excluded:
  # El art. 60.2 exige «personas con discapacidad»: un descendiente sin grado no aporta
  # mínimo por discapacidad aunque acredite ayuda de terceras personas. $0,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $0
  assertion result.regional_disability_allowance = $0
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Descendant_Any_Age:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Descendant_Any_Age:
  # «cualquiera que sea su edad»: un bebé de meses con grado del 33 % genera 3.300,00 y
  # no hay umbral de edad que lo excluya (el scope no recibe fecha de devengo).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2026-11-30| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Ascendant_65_Singleton:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Ascendant_65_Singleton:
  # Un ascendiente con grado igual o superior al 65 %: 9.900,00 + 3.300,00 = 13.200,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $13,200.00
  assertion result.regional_disability_allowance = $13,200.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Ascendant_33_Assistance:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Ascendant_33_Assistance:
  # Ascendiente del 33 % al 64 % con ayuda de terceras personas: 6.600,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals []
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_ascendants_disability_allowance = $6,600.00
  assertion result.regional_disability_allowance = $6,600.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Two_Descendants_Mixed:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Two_Descendants_Mixed:
  # 3.300,00 (33 %) + 13.200,00 (65 %) = 16.500,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $16,500.00
  assertion result.regional_disability_allowance = $16,500.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Three_Components_Sum:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Three_Components_Sum:
  # Contribuyente 33 % con asistencia 6.600,00 + un descendiente del 33 % 3.300,00 + un
  # ascendiente del 65 % 13.200,00 = 23.100,00. El mínimo del contribuyente no se
  # prorratea (art. 61.1.ª: solo «respecto de los mismos ascendientes o descendientes»).
  definition result.contributor_disability_level equals Between33And65
  definition result.contributor_requires_assistance_or_reduced_mobility equals true
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals
      [Minimo_personal.Ascendant { -- ascendant_birth_date: |1956-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- cohabitation_period: Period { -- begin: |2026-01-01| -- end: |2026-12-31| } -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_contributor_disability_allowance = $6,600.00
  assertion result.regional_descendants_disability_allowance = $3,300.00
  assertion result.regional_ascendants_disability_allowance = $13,200.00
  assertion result.regional_disability_allowance = $23,100.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Disability_Sharing_Three:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Disability_Sharing_Three:
  # 13.200,00 / 3 = 4.400,00 exacto.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $4,400.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Disability_Single_Rounding:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Disability_Single_Rounding:
  # Dos descendientes del 65 %, cada uno compartido por siete contribuyentes:
  # 13.200,00 / 7 = 1.885,714285… cada uno; la suma en `decimal` es 3.771,428571… y se
  # convierte una sola vez: $3,771.43 (redondear cada parte daría 1.885,71 × 2 = 3.771,42).
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-06-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,771.43
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Deceased_Descendant_Keeps_Disability:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Deceased_Descendant_Keeps_Disability:
  # El art. 61.4.ª sustituye «la cuantía del mínimo por descendientes o ascendientes»
  # (arts. 58 y 59), no la del art. 60, que no depende de la edad ni del fallecimiento
  # («cualquiera que sea su edad»): 3.300,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art2d_Negative_Income_Literal:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art2d_Negative_Income_Literal:
  # Importe negativo literal en las rentas de un descendiente con discapacidad: no altera
  # la cuantía (el filtro es de Minimo_personal). 3.300,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art61_1_Disability_Sharing_Zero_Clamped:
  output result scope BalearicIslands_minimum.BalearicIslandsDisabilityAllowance
scope Test_Oracle_IB_W2IB02_Art61_1_Disability_Sharing_Zero_Clamped:
  # zero_divisor en el mínimo por discapacidad por persona: 0 se acota a 1; el
  # descendiente computa su cuantía íntegra, 3.300,00.
  definition result.contributor_disability_level equals None
  definition result.contributor_requires_assistance_or_reduced_mobility equals false
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-06-01| -- disability_level: Between33And65 -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 0 }]
  definition result.allowance_generating_ascendants equals []
  assertion result.regional_descendants_disability_allowance = $3,300.00
```

## Artículo 56.3 — suma del mínimo personal y familiar autonómico

```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art56_3_All_Zero:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_Oracle_IB_W2IB02_Art56_3_All_Zero:
  # Frontera inferior de la suma: cuatro componentes a $0,00 dan $0,00.
  definition result.regional_taxpayer_personal_allowance equals $0
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art56_3_Smallest_Positive:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_Oracle_IB_W2IB02_Art56_3_Smallest_Positive:
  # $0,01 es el menor importe positivo: la suma lo conserva sin truncar.
  definition result.regional_taxpayer_personal_allowance equals $0.01
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art56_3_Adr007_Control_Case:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_Oracle_IB_W2IB02_Art56_3_Adr007_Control_Case:
  # Caso de control de ADR 007 §4 por la cadena completa: contribuyente de 66 años sin
  # descendientes, ascendientes ni discapacidad. 6.815,00 + 0 + 0 + 0 = 6.815,00, que es
  # el mínimo personal y familiar autonómico y, frente al estatal de 5.550,00 + 1.150,00,
  # deja el ajuste del art. 56.3 en 115,00 euros (cierre W2-IB-15).
  definition result.regional_taxpayer_personal_allowance equals $6,815.00
  definition result.regional_descendants_allowance equals $0
  definition result.regional_ascendants_allowance equals $0
  definition result.regional_disability_allowance equals $0
  assertion result.regional_personal_and_family_allowance = $6,815.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art56_3_Realistic_Household:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_Oracle_IB_W2IB02_Art56_3_Realistic_Household:
  # Contribuyente de 66 años 6.815,00 + dos descendientes 5.370,00 + un ascendiente de
  # 76 años 2.805,00 + discapacidad del contribuyente del 33 % con asistencia 6.600,00
  # = 21.590,00.
  definition result.regional_taxpayer_personal_allowance equals $6,815.00
  definition result.regional_descendants_allowance equals $5,370.00
  definition result.regional_ascendants_allowance equals $2,805.00
  definition result.regional_disability_allowance equals $6,600.00
  assertion result.regional_personal_and_family_allowance = $21,590.00
```
```catala
#[test]
declaration scope Test_Oracle_IB_W2IB02_Art56_3_Maximum_Household:
  output result scope BalearicIslands_minimum.BalearicIslandsPersonalAndFamilyAllowance
scope Test_Oracle_IB_W2IB02_Art56_3_Maximum_Household:
  # Contribuyente de 75 años 8.355,00 + cuatro descendientes 14.720,00 + dos
  # ascendientes (70 y 76 años) 4.070,00 + discapacidad del 65 % 13.200,00 = 40.345,00.
  definition result.regional_taxpayer_personal_allowance equals $8,355.00
  definition result.regional_descendants_allowance equals $14,720.00
  definition result.regional_ascendants_allowance equals $4,070.00
  definition result.regional_disability_allowance equals $13,200.00
  assertion result.regional_personal_and_family_allowance = $40,345.00
```

## Cadena de excepciones del texto

Las reglas del art. 2 no crean excepciones hermanas: el art. 57.2 dice «adicionalmente», de modo que
el aumento de 75 años **acumula** sobre el de 65 (los escenarios `Art2a_Age_75_Threshold` y
`Art2a_Age_76` esperan 8.355,00 y no 5.550,00 + 1.540,00 = 7.090,00 ni 5.550,00 + 1.265,00 =
6.815,00), y el art. 59.2 repite la estructura para el ascendiente. Las dos excepciones que el texto
hace prevalecer sobre otra cuantía son las del art. 61.4.ª, y se prueban en su scope por el importe
del output:

1. Descendiente fallecido: 2.400,00 euros prevalecen sobre la cuantía del tramo (2.970,00 / 4.400,00
   / 4.950,00) y sobre el aumento del art. 58.2 (2.800,00). Escenarios
   `Art61_4_Deceased_Second_Descendant` y `Art61_4_Deceased_Under_Three`.
2. Ascendiente fallecido: 1.150,00 euros prevalecen sobre 1.265,00 y sobre el aumento de 1.540,00.
   Escenarios `Art61_4_Deceased_Ascendant_Over_75`, `Art61_4_Deceased_Ascendant_Sharing_Two` y
   `Art61_4_Deceased_And_Living`.

Ninguna de las dos cuantías del art. 61.4.ª está en la enumeración del art. 2 (que nombra las
cuantías del art. 57.2, del art. 58.1 por tramos, del art. 59.1–2 y del art. 60), así que no se
incrementan: 2.400,00 y 1.150,00, no 2.640,00 ni 1.265,00.
