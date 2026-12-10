> Using Madrid_descendants_minimum
> Using Minimo_personal
> Using Fiscal_types

# Tests (Oracle) — W2-M-03 Mínimo por descendientes con las cuantías autonómicas (art. 2 bis)

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto
fijado de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, commit
`3541f55f01fc55603cde3709eb2757139a51af09`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests.

## Cuentas de partida

Texto del artículo (cita literal del art. 2 bis, párrafos 2.º a 6.º):

- a) «2.575,85 euros anuales por el primer descendiente que genere derecho a la aplicación del
  mínimo por descendientes.»
- b) «2.897,83 euros anuales por el segundo.»
- c) «4.400 euros anuales por el tercero.»
- d) «4.950 euros anuales por el cuarto y siguientes.»
- «Cuando el descendiente sea menor de tres años, la cuantía que corresponda al mínimo por
  descendientes, de las indicadas en este artículo, se aumentará en 3.005,16 euros anuales.»

El encabezado del artículo dice que estos importes se aplican «en sustitución de los establecidos
en el artículo 58» de la Ley 35/2006: la cuantía autonómica **sustituye**, no se suma a la estatal.
Por eso el primer descendiente son $2,575.85 y no $2,400 + $2,575.85, y el umbral del aumento no
son los 2.800 euros del art. 58.2 sino los 3.005,16 euros del art. 2 bis.

Aritmética a mano de la escalera por ordinal:

| Ordinal | Cálculo | Importe |
| :--- | :--- | ---: |
| 1.º | 2.575,85 | $2,575.85 |
| 2.º | 2.897,83 | $2,897.83 |
| 3.º | 4.400,00 | $4,400.00 |
| 4.º y siguientes | 4.950,00 cada uno | $4,950.00 |

| Escenario | Cálculo | Importe |
| :--- | :--- | ---: |
| Un adulto | 2.575,85 | $2,575.85 |
| Dos adultos | 2.575,85 + 2.897,83 | $5,473.68 |
| Tres adultos | 5.473,68 + 4.400,00 | $9,873.68 |
| Cuatro adultos | 9.873,68 + 4.950,00 | $14,823.68 |
| Cinco adultos | 14.823,68 + 4.950,00 | $19,773.68 |
| Seis adultos | 19.773,68 + 4.950,00 | $24,723.68 |
| 1.º menor de 3 años | 2.575,85 + 3.005,16 | $5,581.01 |
| 2.º menor de 3 años | 2.897,83 + 3.005,16 | $5,902.99 |
| 3.º menor de 3 años | 4.400,00 + 3.005,16 | $7,405.16 |
| 4.º menor de 3 años | 4.950,00 + 3.005,16 | $7,955.16 |

**Frontera del umbral de 3 años.** «Menor de tres años» es `completed_age < 3` a la fecha de
devengo (ADR 002 y ADR 003 §1.3): el día del tercer aniversario ya **no** cumple, y el día anterior
sí. Se prueban los cuatro puntos de `AGENTS.md` §3 para ese umbral: `0` años, `u-1` (2 años), `u`
(3 años) y `u+1` (4 años), más el par de fechas que cambia el importe (30-12 frente a 31-12 con el
mismo nacimiento) y un nacimiento en 29 de febrero, cuyo aniversario se recorta al último día de
febrero (ADR 003 §2.2).

**Los importes del ticket no son umbrales de entrada.** $2,575.85, $2,897.83, $4,400.00, $4,950.00
y $3,005.16 son cuantías legales: la ley no condiciona ningún resultado a superarlas, así que no
tienen frontera `u-0.01` / `u` / `u+0.01` que probar. Lo que se prueba es que cada cuantía
identifica sin ambigüedad su tramo: las sumas de la tabla de arriba son todas distintas y ninguna
combinación de sumas parciales reproduce otra. El único umbral de entrada del artículo es la edad
de 3 años.

**No hay escala ni columna «cuota íntegra» que contrastar.** El prompt del rol pide los tramos de
la escala autonómica en sus límites y la coherencia de la columna «cuota íntegra» del cuadro del
BOE; el art. 2 bis no contiene ninguna tabla de tarifa, sino una escalera por ordinal, y este
*scope* devuelve un importe de mínimo, no una cuota. La regla de `ADR 003 §1.2` sobre el límite
que pertenece al tramo inferior no tiene aquí límite continuo que decidir: los tramos son los
ordinales 1.º, 2.º, 3.º y 4.º y siguientes, no hay hueco entre ellos y el último no tiene techo
(«y siguientes»), que es el caso que fija el escenario de seis descendientes. La coherencia de la
columna «cuota íntegra» es materia de `W2-M-01` (`Madrid_regional_gross_tax`) y aquí no se inventa.

**Orden de los descendientes.** Ni el art. 58.1 LIRPF ni el art. 2 bis fijan el criterio del
ordinal: el orden es el de la lista que aporta el llamador y las cuantías se asignan en ese orden
(`Minimo_personal`, nota 2 de su cabecera, y nota 2 del ticket). Por eso cada escenario de este
fichero construye la lista en el orden en que quiere leer los tramos.

**Aumento por descendiente, no por declaración.** El art. 2 bis dice «cuando el descendiente sea
menor de tres años, la cuantía que corresponda … se aumentará»: el aumento se aplica a la cuantía
individual de cada menor de tres años, sea cual sea su tramo. Los escenarios con dos, tres, cuatro
y cinco menores de tres años fijan que se suma una vez por persona y que también alcanza al tramo
«cuarto y siguientes».

**Descendiente fallecido (art. 61.4.ª LIRPF, ADR 004 §4).** El art. 61.4.ª fija «la cuantía» del
mínimo de esa persona en 2.400 euros anuales para el descendiente, y Madrid no establece una
cuantía propia de fallecimiento. Esa cuantía **sustituye** a la del art. 2 bis y también al aumento
por menor de tres años (ADR 004 §4 y nota 4 de `Minimo_personal`), de modo que un descendiente
fallecido computa siempre por $2,400. El fallecido **ocupa su ordinal**: la lista de descendientes
con derecho no se renumera, igual que en `Minimo_personal.DescendantsAllowance`, cuyo primer hueco
vale $2,400 cuando el primer descendiente ha fallecido.

**Prorrateo del art. 61.1.ª.** La lista llega ya depurada por
`Minimo_personal.AllowanceGeneratingDescendants` (arts. 58.1 y 61.2.ª); este fichero no prueba ese
filtrado, solo las cuantías autonómicas, el prorrateo y el art. 61.4.ª. El número de contribuyentes
con derecho se lee de cada persona (`taxpayers_sharing_minimum`, nota 3 de `Minimo_personal`), la
división se hace en `decimal` y la suma se convierte a `money` **una sola vez** (ADR 003 §3.c.1 y
§3.d.1, y el comentario de `Minimo_personal.DescendantsAllowance`: «1.150 / 3 + 1.150 / 3 =
766,666… y no los 766,66 de redondear cada parte por separado»). La propia `catala-metadata`
congelada del ticket lo dice: `amount_per_descendant` es `list of decimal` y la única conversión a
`money` es la salida. El escenario con dos descendientes compartidos por siete contribuyentes
discrimina las dos lecturas: suma en `decimal` y un redondeo final dan $781.95, mientras que
redondear cada parte por separado daría $781.96.

## Artículo 2 bis a) a d) — la escalera por ordinal

```catala
#[test]
declaration scope Test_Oracle_Madrid_Empty_List:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Empty_List:
  # Frontera inferior: lista vacía, ningún descendiente con derecho. El art. 2 bis solo
  # fija cuantías por descendiente, así que sin descendientes no hay mínimo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Single_Descendant_Age_10:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Single_Descendant_Age_10:
  # Lista de un solo elemento, 10 años: primer descendiente, 2.575,85 sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Two_Descendants:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Two_Descendants:
  # 2.575,85 (1.º) + 2.897,83 (2.º) = 5.473,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,473.68
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Three_Descendants:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Three_Descendants:
  # 5.473,68 + 4.400,00 (3.º) = 9.873,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,873.68
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Four_Descendants:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Four_Descendants:
  # 9.873,68 + 4.950,00 (4.º) = 14.823,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,823.68
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Five_Descendants:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Five_Descendants:
  # El 5.º y siguientes valen lo mismo que el 4.º: 14.823,68 + 4.950,00 = 19.773,68.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2008-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $19,773.68
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Six_Descendants_No_Ceiling:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Six_Descendants_No_Ceiling:
  # «Cuarto y siguientes» no tiene techo: 19.773,68 + 4.950,00 = 24.723,68. Es la misma
  # lectura que ADR 003 §1.2 punto 2 hace del último tramo de una escala, que se cierra con
  # «En adelante».
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2006-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2008-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $24,723.68
```

## El umbral de 3 años — `0`, `u-1`, `u` y `u+1`

```catala
#[test]
declaration scope Test_Oracle_Madrid_Age_0:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Age_0:
  # Punto 0 del umbral de edad: nacido el mismo día del devengo, 0 años cumplidos, menor de
  # tres: 2.575,85 + 3.005,16 = 5.581,01.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2026-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Age_2:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Age_2:
  # u-1 del umbral 3: 2 años cumplidos, el aumento se aplica.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Age_3:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Age_3:
  # u del umbral 3: 3 años cumplidos, «menor de tres años» es completed_age < 3 y el año exacto
  # ya no cumple: 2.575,85, sin el aumento de 3.005,16.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Age_4:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Age_4:
  # u+1 del umbral 3: el importe no vuelve a cambiar por encima del umbral.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Day_Before_Third_Birthday:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Day_Before_Third_Birthday:
  # Mismo nacimiento (31-12-2023) con el devengo el 30-12-2026: 2 años, el aumento se aplica.
  # El día del aniversario es el que decide, no el año (art. 61.3.ª y ADR 002).
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_On_Third_Birthday:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_On_Third_Birthday:
  # El mismo descendiente, devengado el 31-12-2026: cumple 3 años y pierde el aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_29_February_Age_2:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_29_February_Age_2:
  # Nacido el 29-02-2024: en 2026 el 29 de febrero no existe y el aniversario se recorta al
  # 28-02 (ADR 003 §2.2 y Fiscal_types.CompletedAge). Tiene 2 años: 5.581,01.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_29_February_Age_6:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_29_February_Age_6:
  # Nacido el 29-02-2020, 6 años: el aniversario recortado no reabre el aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2020-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
```

## El aumento se aplica por descendiente y también al tramo «cuarto y siguientes»

```catala
#[test]
declaration scope Test_Oracle_Madrid_First_And_Second_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_First_And_Second_Under_Three:
  # Dos menores de tres: (2.575,85 + 3.005,16) + (2.897,83 + 3.005,16) = 5.581,01 + 5.902,99
  # = 11.484,00. El aumento se suma una vez por descendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $11,484.00
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Third_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Third_Under_Three:
  # 2.575,85 + 2.897,83 + (4.400,00 + 3.005,16) = 5.473,68 + 7.405,16 = 12.878,84.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $12,878.84
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Fourth_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Fourth_Under_Three:
  # 9.873,68 + (4.950,00 + 3.005,16) = 9.873,68 + 7.955,16 = 17.828,84. El aumento del art.
  # 2 bis alcanza también al tramo «cuarto y siguientes».
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $17,828.84
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Five_All_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Five_All_Under_Three:
  # Los cinco menores de tres: 5.581,01 + 5.902,99 + 7.405,16 + 7.955,16 + 7.955,16
  # = 34.799,48. Fija el aumento del tramo «cuarto y siguientes» las dos veces que aparece.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-04-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2024-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $34,799.48
```

## Artículo 61.4.ª — descendiente fallecido (ADR 004 §4): 2.400 euros

```catala
#[test]
declaration scope Test_Oracle_Madrid_Deceased_Sole:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Deceased_Sole:
  # Fallecido el 30-06-2026 con 24 años: el art. 61.4.ª sustituye la cuantía del art. 2 bis por
  # 2.400 euros y Madrid no fija cuantía propia de fallecimiento (ADR 004 §4).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Deceased_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Deceased_Under_Three:
  # Menor de tres años fallecido el 01-03-2026: 2.400 euros, no 2.575,85 + 3.005,16, porque el
  # art. 61.4.ª fija «la cuantía» de esa persona y sustituye también el aumento del art. 2 bis
  # (ADR 004 §4 y nota 4 de Minimo_personal).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Deceased_Second_Rung_Kept:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Deceased_Second_Rung_Kept:
  # El fallecido ocupa su ordinal y no renumera la lista: 2.575,85 (1.º vivo) + 2.400,00 (2.º
  # fallecido) = 4.975,85.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $4,975.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Deceased_First_Third_Rung_Kept:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Deceased_First_Third_Rung_Kept:
  # 2.400,00 + 2.400,00 + 4.400,00 = 9.200,00: los dos fallecidos consumen el 1.º y el 2.º
  # ordinal, y el superviviente sigue siendo el tercero.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2003-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-04-01| -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $9,200
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Deceased_Fourth_Rung:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Deceased_Fourth_Rung:
  # 9.873,68 (tres vivos) + 2.400,00 (4.º fallecido) = 12.273,68: el art. 61.4.ª también
  # sustituye la cuantía del tramo «cuarto y siguientes».
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $12,273.68
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Deceased_Sharing_Two:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Deceased_Sharing_Two:
  # 2.400,00 / 2 = 1.200,00: el prorrateo del art. 61.1.ª se aplica sobre la cuantía del art.
  # 61.4.ª, igual que en el mínimo por ascendientes.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,200
```

## Artículo 61.1.ª — prorrateo por persona, con un solo redondeo

```catala
#[test]
declaration scope Test_Oracle_Madrid_Sharing_Two_Half_Cent:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Sharing_Two_Half_Cent:
  # 2.575,85 / 2 = 1.287,925 exacto: la conversión a `money` redondea el medio céntimo alejándose
  # de cero ($0,05 / 2 = $0,03, Fiscal_types §4) → 1.287,93.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,287.93
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Sharing_Three_Exact:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Sharing_Three_Exact:
  # (2.575,85 + 2.897,83) / 3 = 5.473,68 / 3 = 1.824,56 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $1,824.56
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Sharing_Seven_Single_Rounding:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Sharing_Seven_Single_Rounding:
  # 2.575,85 / 7 = 367,978571… y 2.897,83 / 7 = 413,975714…; la suma en `decimal` vale
  # 781,954285… y se convierte a `money` una sola vez: 781,95. Redondear cada parte por
  # separado daría 367,98 + 413,98 = 781,96 (ADR 003 §3.c.1 y §3.d.1).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_allowance = $781.95
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Sharing_Per_Person:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Sharing_Per_Person:
  # El prorrateo es por persona y no por declaración: 2.575,85 / 2 = 1.287,925 y
  # 2.897,83 / 3 = 965,9433…; la suma 2.253,8683… → 2.253,87.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $2,253.87
```

## Clases de entrada — divisor a cero y a negativo

```catala
#[test]
declaration scope Test_Oracle_Madrid_Sharing_Zero_Clamped_To_One:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
  internal sharing_divisor content integer

scope Test_Oracle_Madrid_Sharing_Zero_Clamped_To_One:
  # Un 0 está fuera de la precondición del campo (entero ≥ 1, nota 3 de Minimo_personal) y se
  # acota a 1 con Integer.max: no hay división por cero y el descendiente computa por su cuantía
  # íntegra, 2.575,85.
  definition sharing_divisor equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_descendants_allowance = $2,575.85
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Sharing_Negative_Clamped_To_One:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
  internal sharing_divisor content integer

scope Test_Oracle_Madrid_Sharing_Negative_Clamped_To_One:
  # Un divisor negativo tampoco está en el contrato: se acota a 1 y no invierte el signo del
  # importe, que sigue siendo 2.575,85.
  definition sharing_divisor equals -3
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_descendants_allowance = $2,575.85
```

## Clases de entrada — importe negativo literal

```catala
#[test]
declaration scope Test_Oracle_Madrid_Negative_Income_Literal:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Negative_Income_Literal:
  # Importes negativos literales en las rentas del descendiente. La lista llega ya depurada
  # (arts. 58.1 y 61.2.ª son de Minimo_personal) y este scope no vuelve a filtrar, así que la
  # cuantía no cambia: 2.575,85.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,575.85
```

## Adopción o acogimiento — el art. 2 bis no lo menciona

```catala
#[test]
declaration scope Test_Oracle_Madrid_Adopted_Over_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Adopted_Over_Three:
  # El art. 2 bis solo aumenta «cuando el descendiente sea menor de tres años» y no reproduce el
  # párrafo del art. 58.2 que extiende el aumento a la adopción o acogimiento con independencia
  # de la edad. Lectura literal de Madrid: 5 años adoptado → 2.575,85. Si se entendiera que la
  # extensión del art. 58.2 sobrevive a la sustitución, el importe sería 5.581,01 (duda abierta
  # del cierre de este ticket, pendiente de contraste con Renta WEB).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2021-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  # Auditoría (ADR 004 §5): el aumento del art. 58.2 LIRPF alcanza la ventana de adopción también en el mínimo autonómico; el Oracle había dejado esta alternativa como duda (5.581,01).
  assertion result.regional_descendants_allowance = $5,581.01
```
```catala
#[test]
declaration scope Test_Oracle_Madrid_Adopted_Under_Three:
  output result scope Madrid_descendants_minimum.MadridDescendantsAllowance
scope Test_Oracle_Madrid_Adopted_Under_Three:
  # Adoptado de un año: el aumento del art. 2 bis ya se aplica por edad y el dato de adopción no
  # lo duplica: 2.575,85 + 3.005,16 = 5.581,01, no 8.586,17.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2025-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,581.01
```
