> Using Asturias_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# Tests (Oracle) — W2-AS-03 Mínimo por descendientes y aumento por menor de tres años (art. 2 ter)

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado
del Principado de Asturias (`sources/ccaa/2026/asturias/BOE-A-2015-945.md`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la spec están mal.

## Texto fijado y contrato

Artículo 2 ter, apartado 1 (párrafos literales de `:205`, `:207`, `:209`, `:211` y `:213`):

    1\. El mínimo por descendientes será, por cada uno de ellos menor de 25 años o con discapacidad
    cualquiera que sea su edad, siempre que conviva con el contribuyente y no tenga rentas anuales,
    excluidas las exentas, superiores a 8.000 euros, de:
    
    2.640 euros anuales por el primero.
    
    2.970 euros anuales por el segundo.
    
    4.400 euros anuales por el tercero.
    
    4.950 euros anuales por el cuarto y siguientes.

Artículo 2 ter, apartado 2 (párrafos literales de `:215` y `:217`):

    2\. Cuando el descendiente sea menor de 3 años, el mínimo a que se refiere el apartado 1 anterior
    se aumentará en 3.080 euros anuales.
    
    En los supuestos de adopción o acogimiento, tanto preadoptivo como permanente, dicho aumento se
    producirá, con independencia de la edad del menor, en el período impositivo en que se inscriba en
    el Registro Civil y en los dos siguientes. Cuando la inscripción no sea necesaria, el aumento se
    podrá practicar en el período impositivo en que se produzca la resolución judicial o
    administrativa correspondiente y en los dos siguientes.

Normas comunes del art. 61 LIRPF, que el ticket fija como texto aplicable
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2220` y `:2222`):

    1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes,
    ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se
    prorrateará entre ellos por partes iguales.
    
    …
    
    4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente
    o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de
    2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

**Contrato del `scope` (spec congelada).** `accrual_date` y `allowance_generating_descendants` son
las dos entradas; la lista llega **ya filtrada** por el art. 2 ter.1 (menor de 25 años o
discapacidad, convivencia y rentas no superiores a 8.000 euros), que es precondición del llamador.
El `scope` solo sustituye cuantías: no vuelve a filtrar, no decide quién tiene derecho y no elige
el ordinal por otro criterio que el orden de la lista.

## Cuentas de partida

Aritmética a mano de la escalera por ordinal del art. 2 ter.1:

| Ordinal | Importe del BOE | Acumulado |
| :--- | ---: | ---: |
| 1.º | 2.640,00 | $2,640.00 |
| 2.º | 2.970,00 | $5,610.00 |
| 3.º | 4.400,00 | $10,010.00 |
| 4.º | 4.950,00 | $14,960.00 |
| 5.º («y siguientes») | 4.950,00 | $19,910.00 |
| 6.º («y siguientes») | 4.950,00 | $24,860.00 |

Aritmética a mano del aumento del art. 2 ter.2 (3.080,00 euros por cada descendiente menor de
tres años), sumado **una vez por descendiente** a la cuantía de su ordinal:

| Ordinal con aumento | Cálculo | Importe |
| :--- | :--- | ---: |
| 1.º menor de 3 | 2.640,00 + 3.080,00 | $5,720.00 |
| 2.º menor de 3 | 2.970,00 + 3.080,00 | $6,050.00 |
| 3.º menor de 3 | 4.400,00 + 3.080,00 | $7,480.00 |
| 4.º menor de 3 | 4.950,00 + 3.080,00 | $8,030.00 |

| Escenario | Cálculo a mano | Importe |
| :--- | :--- | ---: |
| 1.º y 2.º menores de 3 | 5.720,00 + 6.050,00 | $11,770.00 |
| 1.º, 2.º y 3.º (solo el 3.º menor de 3) | 2.640,00 + 2.970,00 + 7.480,00 | $13,090.00 |
| 1.º a 3.º adultos y 4.º menor de 3 | 2.640,00 + 2.970,00 + 4.400,00 + 8.030,00 | $18,040.00 |
| Cinco, todos menores de 3 | 5.720,00 + 6.050,00 + 7.480,00 + 8.030,00 + 8.030,00 | $35,310.00 |

**Frontera del umbral de 3 años.** «Menor de 3 años» es `completed_age < 3` a la fecha de devengo
(art. 61.3.ª y ADR 003 §2.3): el día del tercer aniversario ya **no** cumple y el día anterior sí.
Se prueba el umbral en `0` años, `u-1` (2), `u` (3) y `u+1` (4), el par de fechas que cambia el
importe (30-12 frente a 31-12 del mismo nacimiento), dos fronteras de fin de mes (30-06) y el
29 de febrero de un año bisiesto, cuyo aniversario se recorta al 28 de febrero en los años no
bisiestos (ADR 003 §2.2 y `Fiscal_types.CompletedAge`).

**Los importes del ticket no son umbrales de entrada.** $2,640.00, $2,970.00, $4,400.00, $4,950.00
y $3,080.00 son cuantías legales: la ley no condiciona ningún resultado a superarlas, así que no
tienen frontera `u-0.01` / `u` / `u+0.01` que probar. Los dos umbrales de renta que el artículo
menciona (8.000 euros de rentas anuales del descendiente en el art. 2 ter.1 y 1.800 euros de rentas
de la declaración en el art. 61.2.ª) son **precondiciones del llamador** que la lista ya trae
filtradas: no son entradas de este `scope` y aquí solo se prueba que el `scope` no las reabre
(escenario del descendiente de 30 años con discapacidad y escenario de rentas negativas).

**No hay escala autonómica ni columna «cuota íntegra» que contrastar aquí.** El prompt del rol pide
los tramos de la escala en sus límites y la coherencia de la columna «cuota íntegra» del cuadro del
BOE; el art. 2 ter no contiene ninguna tabla de tarifa, sino una escalera de importes por ordinal,
y este `scope` devuelve un mínimo, no una cuota. La regla de ADR 003 §1.2 sobre el límite que
pertenece al tramo inferior no tiene aquí límite continuo que decidir: los tramos son los ordinales
1.º, 2.º, 3.º y «4.º y siguientes», no hay hueco entre ellos y la frontera que el artículo sí tiene
—los 3 años— se prueba en el apartado siguiente. La escala del art. 2, sus límites y la divergencia
de un céntimo frente a la cuota acumulada publicada son del ticket `W2-AS-01` y están fijadas en
ADR 007 §5 (base de 70.000,00 → 11.377,61 y no 11.377,62; base de 53.407,20 → 7.810,16, que sí
coincide): no se duplican en este fichero.

**Cadena de excepciones del texto, y qué prevalece.** El art. 2 ter encadena dos reglas y el
art. 61 añade dos más, en este orden:

1. Art. 2 ter.1: cuantía por ordinal (2.640 / 2.970 / 4.400 / 4.950).
2. Art. 2 ter.2, párrafo primero: el mínimo de ese descendiente «se aumentará en 3.080 euros» si es
   menor de 3 años → prevalece sobre la cuantía del ordinal, sumándose a ella.
3. Art. 2 ter.2, párrafo segundo: el mismo aumento, «con independencia de la edad del menor», en el
   período de la inscripción o resolución y en los dos siguientes → prevalece sobre la condición de
   edad, pero **no** duplica el aumento de un menor de 3 años.
4. Art. 61.4.ª: si el descendiente ha fallecido, «la cuantía será de 2.400 euros anuales» →
   **sustituye** la cuantía del ordinal y también el aumento del apartado 2, porque el precepto fija
   «la cuantía» de esa persona (ADR 004 §4 y nota 4 de `Minimo_personal`; Asturias no fija cuantía
   propia de fallecimiento).
5. Art. 61.1.ª: el importe que resulte se prorratea por partes iguales entre los contribuyentes con
   derecho al mínimo de ese descendiente (`taxpayers_sharing_minimum`), y se hace **después** de las
   cuatro reglas anteriores, sobre el importe ya formado.

## La escalera por ordinal — lista vacía y lista de un solo elemento

```catala
#[test]
declaration scope Test_Oracle_Asturias_Empty_List:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Empty_List:
  # Frontera inferior de la lista: sin descendientes con derecho no hay mínimo. El art. 2 ter.1
  # fija las cuantías «por cada uno de ellos», así que la suma sobre la lista vacía es 0,00 y
  # nunca un importe negativo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals []
  assertion result.regional_descendants_allowance = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Single_Descendant_Age_10:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Single_Descendant_Age_10:
  # Lista de un solo elemento: es el «primero» del art. 2 ter.1, 2.640,00 euros, sin aumento.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Two_Descendants:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Two_Descendants:
  # 2.640,00 (1.º) + 2.970,00 (2.º) = 5.610,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,610.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Three_Descendants:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Three_Descendants:
  # 5.610,00 + 4.400,00 (3.º) = 10.010,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $10,010.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Four_Descendants:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Four_Descendants:
  # 10.010,00 + 4.950,00 (4.º) = 14.960,00. Es la frontera alta de los ordinales con cuantía
  # propia: a partir de aquí todos valen lo mismo.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $14,960.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Five_Descendants:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Five_Descendants:
  # El 5.º entra en «cuarto y siguientes» y vale 4.950,00: 14.960,00 + 4.950,00 = 19.910,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2008-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $19,910.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Six_Descendants_No_Ceiling:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Six_Descendants_No_Ceiling:
  # «Cuarto y siguientes» no tiene techo: 19.910,00 + 4.950,00 = 24.860,00. Es la misma lectura
  # que ADR 003 §1.2 hace del último tramo de una escala, que se cierra con «En adelante».
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2006-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2008-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $24,860.00
```

## El umbral de 3 años — `0`, `u-1`, `u` y `u+1`

```catala
#[test]
declaration scope Test_Oracle_Asturias_Age_0:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Age_0:
  # Punto 0 del umbral de edad: nacido el mismo día del devengo, 0 años cumplidos, «menor de 3
  # años»: 2.640,00 + 3.080,00 = 5.720,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2026-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Age_2:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Age_2:
  # u-1 del umbral 3: 2 años cumplidos (nacido el 01-01-2024, devengo el 31-12-2026), el aumento
  # se aplica: 5.720,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Age_3:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Age_3:
  # u del umbral 3: nacido el 31-12-2023 y devengado el 31-12-2026, cumple 3 años ese mismo día.
  # «menor de 3 años» exige completed_age < 3, así que el año exacto ya no cumple: 2.640,00 sin
  # el aumento de 3.080,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Age_4:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Age_4:
  # u+1 del umbral 3: 4 años, el importe no vuelve a cambiar por encima del umbral (2.640,00).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2022-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Day_Before_Third_Birthday:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Day_Before_Third_Birthday:
  # El mismo nacimiento (31-12-2023) con el devengo el 30-12-2026: le falta un día para los 3
  # años, así que tiene 2 y el aumento se aplica: 5.720,00. Decide el día del aniversario, no el
  # año (art. 61.3.ª y ADR 002).
  definition result.accrual_date equals |2026-12-30|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_On_Third_Birthday:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_On_Third_Birthday:
  # El mismo descendiente con el devengo el 31-12-2026: cumple 3 años y pierde el aumento
  # (2.640,00). Los dos escenarios son la frontera del umbral en fechas, no en años.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-12-31| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Month_End_Before_Third_Birthday:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Month_End_Before_Third_Birthday:
  # Fecha de devengo de fin de mes (30-06-2026) con nacimiento el 01-07-2023: 2 años y 11 meses
  # cumplidos, 2 años → aumento: 5.720,00.
  definition result.accrual_date equals |2026-06-30|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-07-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Month_End_On_Third_Birthday:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Month_End_On_Third_Birthday:
  # Mismo devengo (30-06-2026) con nacimiento el 30-06-2023: el aniversario cae exactamente en la
  # fecha de devengo, cumple 3 años → sin aumento: 2.640,00.
  definition result.accrual_date equals |2026-06-30|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2023-06-30| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_29_February_Age_2:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_29_February_Age_2:
  # Nacido el 29-02-2024: en 2026 el 29 de febrero no existe y el aniversario se recorta al
  # 28-02 (ADR 003 §2.2 y Fiscal_types.CompletedAge). Tiene 2 años → 5.720,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_29_February_Age_6:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_29_February_Age_6:
  # Nacido el 29-02-2020, 6 años: el aniversario recortado al 28-02 no reabre el aumento, y la
  # edad sigue por debajo de los 25 años del art. 2 ter.1 → 2.640,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2020-02-29| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```

## El aumento se aplica por descendiente y también al tramo «cuarto y siguientes»

```catala
#[test]
declaration scope Test_Oracle_Asturias_First_And_Second_Under_Three:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_First_And_Second_Under_Three:
  # Dos menores de tres, con el mismo nacimiento, para fijar que el ordinal lo da el orden de la
  # lista y no la edad: (2.640,00 + 3.080,00) + (2.970,00 + 3.080,00) = 5.720,00 + 6.050,00
  # = 11.770,00. El aumento del art. 2 ter.2 se suma una vez por descendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $11,770.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Third_Under_Three:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Third_Under_Three:
  # Solo el tercero es menor de tres: 2.640,00 + 2.970,00 + (4.400,00 + 3.080,00) = 13.090,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $13,090.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Fourth_Under_Three:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Fourth_Under_Three:
  # El aumento alcanza al tramo «cuarto y siguientes»: 2.640,00 + 2.970,00 + 4.400,00 +
  # (4.950,00 + 3.080,00) = 18.040,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $18,040.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Five_All_Under_Three:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Five_All_Under_Three:
  # Aumento por los cinco, y el 4.º y el 5.º con la cuantía del tramo «y siguientes»:
  # 5.720,00 + 6.050,00 + 7.480,00 + 8.030,00 + 8.030,00 = 35.310,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2025-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-02-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-04-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2025-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $35,310.00
```

## Art. 2 ter.2, párrafo segundo — adopción y acogimiento

```catala
#[test]
declaration scope Test_Oracle_Asturias_Adopted_Over_Three_In_Window:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Adopted_Over_Three_In_Window:
  # Adoptado con 5 años y devengo en la ventana de la inscripción (el llamador la aporta en
  # adoption_or_foster_care_increase_period): el aumento se produce «con independencia de la edad
  # del menor» → 2.640,00 + 3.080,00 = 5.720,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2021-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Adopted_Over_Three_Out_Of_Window:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Adopted_Over_Three_Out_Of_Window:
  # La prórroga del aumento dura «el período impositivo en que se inscriba … y los dos
  # siguientes»; fuera de ella y con 5 años no hay aumento → 2.640,00. Es la frontera del
  # párrafo segundo: la misma edad, con y sin ventana, da importes distintos.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2021-03-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Adopted_Under_Three_No_Double_Increase:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Adopted_Under_Three_No_Double_Increase:
  # Adoptado de un año, dentro de la ventana: el aumento se aplica una sola vez, por la edad y
  # por la adopción a la vez. 2.640,00 + 3.080,00 = 5.720,00, no 8.800,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2025-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,720.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Second_Rung_Adopted_In_Window:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Second_Rung_Adopted_In_Window:
  # Acogido con 8 años y en la ventana, como segundo descendiente: el aumento se suma a la
  # cuantía de su ordinal, no a la del primero → 2.640,00 (1.º, 14 años) + (2.970,00 + 3.080,00)
  # (2.º acogido) = 2.640,00 + 6.050,00 = 8.690,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-09-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2018-05-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: true -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $8,690.00
```

## Art. 61.4.ª — descendiente fallecido (ADR 004 §4): 2.400 euros

```catala
#[test]
declaration scope Test_Oracle_Asturias_Deceased_Sole:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Deceased_Sole:
  # Fallecido el 30-06-2026 con 24 años: el art. 61.4.ª sustituye la cuantía del art. 2 ter por
  # 2.400 euros y Asturias no fija cuantía propia de fallecimiento (ADR 004 §4) → 2.400,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Deceased_Under_Three:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Deceased_Under_Three:
  # Menor de tres años fallecido el 01-03-2026: 2.400,00 y no 2.640,00 + 3.080,00, porque el
  # art. 61.4.ª fija «la cuantía» de esa persona y sustituye también el aumento del art. 2 ter.2
  # (ADR 004 §4 y nota 4 de Minimo_personal).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2024-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-03-01| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,400.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Deceased_Second_Rung_Kept:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Deceased_Second_Rung_Kept:
  # El fallecido ocupa su ordinal y no renumera la lista: 2.640,00 (1.º vivo) + 2.400,00 (2.º
  # fallecido) = 5.040,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $5,040.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Deceased_Fourth_Rung:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Deceased_Fourth_Rung:
  # 2.640,00 + 2.970,00 + 4.400,00 (tres vivos) + 2.400,00 (4.º fallecido) = 12.410,00: el
  # art. 61.4.ª también sustituye la cuantía del tramo «cuarto y siguientes».
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $12,410.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Deceased_Sharing_Two:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Deceased_Sharing_Two:
  # 2.400,00 / 2 = 1.200,00: el prorrateo del art. 61.1.ª se aplica sobre la cuantía del
  # art. 61.4.ª, que es la última regla que forma el importe del descendiente.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2002-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Present content |2026-06-30| -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,200.00
```

## Art. 61.1.ª — prorrateo por persona, con un solo redondeo

```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Two_Exact:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Sharing_Two_Exact:
  # 2.640,00 / 2 = 1.320,00 exacto: el mínimo del primer descendiente se prorratea «por partes
  # iguales» entre los dos contribuyentes con derecho (art. 61.1.ª).
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $1,320.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Three_Exact:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Sharing_Three_Exact:
  # (2.640,00 + 2.970,00) / 3 = 5.610,00 / 3 = 1.870,00 exacto.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $1,870.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Per_Person:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Sharing_Per_Person:
  # El prorrateo es por persona y no por declaración (art. 61.1.ª: «respecto de los mismos
  # descendientes»): 2.640,00 / 2 = 1.320,00 y 2.970,00 / 3 = 990,00; la suma exacta es
  # 2.310,00. Un único número por declaración no representa este caso.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 3 }]
  assertion result.regional_descendants_allowance = $2,310.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Seven_Single_Rounding:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Sharing_Seven_Single_Rounding:
  # La cadena se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1 y
  # §3.d.1), como manda la spec con `amount_per_descendant` en `decimal`:
  #   2.640,00 / 7 = 377,142857…;  2.970,00 (2.º, un solo titular);  4.400,00 (3.º);
  #   4.950,00 / 7 = 707,142857…   →  suma 8.454,285714…  →  $8,454.29.
  # Redondear cada parte por separado daría 377,14 + 2.970,00 + 4.400,00 + 707,14 = 8.454,28:
  # el céntimo discrimina las dos lecturas.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2014-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2012-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }
      ; Minimo_personal.Descendant { -- descendant_birth_date: |2010-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 7 }]
  assertion result.regional_descendants_allowance = $8,454.29
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Under_Three:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Sharing_Under_Three:
  # El prorrateo se aplica al mínimo ya aumentado, porque el aumento del art. 2 ter.2 forma parte
  # del mínimo «a que se refiere el apartado 1»: (2.640,00 + 3.080,00) / 2 = 2.860,00, y no
  # 2.640,00 / 2 + 3.080,00 = 4.400,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2025-06-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 2 }]
  assertion result.regional_descendants_allowance = $2,860.00
```

## Clases de entrada — divisor a cero y a negativo

```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Zero_Clamped_To_One:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
  internal sharing_divisor content integer

scope Test_Oracle_Asturias_Sharing_Zero_Clamped_To_One:
  # Un 0 en `taxpayers_sharing_minimum` está fuera del contrato del campo (número de
  # contribuyentes con derecho, entero ≥ 1) y hay que blindar la división: se acota a 1 y el
  # descendiente computa por su cuantía íntegra, 2.640,00.
  definition sharing_divisor equals 0
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_descendants_allowance = $2,640.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Sharing_Negative_Clamped_To_One:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
  internal sharing_divisor content integer

scope Test_Oracle_Asturias_Sharing_Negative_Clamped_To_One:
  # Un divisor negativo tampoco está en el contrato: se acota a 1 y no invierte el signo del
  # importe, que sigue siendo 2.640,00.
  definition sharing_divisor equals -3
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: sharing_divisor }]
  assertion result.regional_descendants_allowance = $2,640.00
```

## Clases de entrada — importe negativo literal

```catala
#[test]
declaration scope Test_Oracle_Asturias_Negative_Income_Literal:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Negative_Income_Literal:
  # Importes negativos literales en las rentas del descendiente. La lista llega ya depurada
  # (art. 2 ter.1 y art. 61.2.ª son de Minimo_personal) y este `scope` no vuelve a filtrar por
  # rentas ni compone nada con ellas, así que la cuantía no cambia: 2.640,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |2016-01-01| -- disability_level: None -- requires_assistance_or_reduced_mobility: false -- lives_with_taxpayer: true -- non_exempt_annual_income: -$1,234.56 -- files_declaration: true -- declaration_income: -$1.00 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```

## El filtro del art. 2 ter.1 es del llamador, no del `scope`

```catala
#[test]
declaration scope Test_Oracle_Asturias_Disabled_Adult_Thirty:
  output result scope Asturias_descendants_minimum.AsturiasDescendantsMinimum
scope Test_Oracle_Asturias_Disabled_Adult_Thirty:
  # 30 años con discapacidad: no cumple el «menor de 25 años» pero sí el «con discapacidad
  # cualquiera que sea su edad» del art. 2 ter.1, y el `scope` no vuelve a comprobar la edad
  # para decidir el derecho (es precondición del llamador). Sin aumento, porque no es menor de
  # tres años: 2.640,00.
  definition result.accrual_date equals |2026-12-31|
  definition result.allowance_generating_descendants equals
      [Minimo_personal.Descendant { -- descendant_birth_date: |1996-01-01| -- disability_level: AtLeast65 -- requires_assistance_or_reduced_mobility: true -- lives_with_taxpayer: true -- non_exempt_annual_income: $0 -- files_declaration: false -- declaration_income: $0 -- adoption_or_foster_care_increase_period: false -- death_date: Absent -- taxpayers_sharing_minimum: 1 }]
  assertion result.regional_descendants_allowance = $2,640.00
```
