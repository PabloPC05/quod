> Using Extremadura_school_materials_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-EX-07 Deducción autonómica por la compra de material escolar (Extremadura, art. 10)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (`BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), **artículo 10** (líneas 439-449) y **artículo 12 bis**
(líneas 705-721). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/extremadura.json`, con huella
`3371c3e95f619b064e05b5f7386786121a62657adda0f5fd3e3aa4bff939f74f`.

Para la edad escolar obligatoria se aplica la concreción del Manual práctico de Renta 2025 que la
spec congelada recoge: «una edad comprendida entre los 6 y 15 años en la fecha de devengo del
impuesto». Para la edad cumplida se aplica el cómputo de `Fiscal_types.CompletedAge` (art. 61.3.ª
LIRPF y ADR 001): años completos a la fecha de referencia, con el aniversario recortado al último
día del mes cuando el día de nacimiento no existe en ese año.

## 0. Texto del artículo (cita literal)

**Artículo 10. Deducción autonómica por la compra de material escolar.**

Los contribuyentes que tengan a su cargo hijos o descendientes en edad escolar obligatoria podrán deducir 30 euros de la cuota íntegra autonómica por la compra de material escolar, siempre que las sumas de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual o a 55.000 euros en caso de tributación conjunta.

Se podrá aplicar la deducción por cada hijo o descendiente por los que tengan derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio.

Solo tendrán derecho a practicar la deducción los padres o ascendientes que convivan con sus hijos o descendientes escolarizados. Cuando un hijo o descendiente conviva con ambos padres o ascendientes el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, en el caso de que optaran por tributación individual.

Notas de consolidación del BOE (copiadas sin el `>` inicial, que Catala leería como directiva de
módulo):

```text
<small>Se modifica por la disposición final 2.9 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>
```

**Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.**

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 002)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «podrán deducir 30 euros … por cada hijo o descendiente» (art. 10, párrafos 1 y 2) | el importe es `30,00 × descendientes en edad escolar` — un sumando por descendiente, sin tope agregado | lectura literal del párrafo 2 |
| «en edad escolar obligatoria» (art. 10, párrafo 1) | edad cumplida a la fecha de devengo en el intervalo cerrado `[6, 15]` | spec congelada + Manual 2025 (duda D-13) |
| «las sumas … no sea superior a 30.000 euros en caso de tributación individual o a 55.000» | acceso = `general + ahorro <= 30.000` (individual) o `<= 55.000` (conjunta); el valor exacto **sí** accede | ADR 003 §1.1, fila «no sea superior a U» |
| «no existirá ningún límite en las bases imponibles» (art. 12 bis) | el límite del art. 10 se elimina por completo cuando concurre el art. 12 bis, no se amplía | lectura literal del art. 12 bis |
| «población inferior a 3.000 habitantes» (art. 12 bis) | requisito estricto: `población < 3.000`; 2.999 entra y 3.000 no | ADR 003 §1.1, fila «inferior a U» |
| «formen parte de una familia … numerosa, o … sean ascendientes separado legalmente …» (art. 12 bis a y b) | el art. 12 bis exige población **y** (a **o** b); con la población sola no se aplica | lectura literal (el «y además» del encabezado) |
| «se prorrateará por partes iguales en la declaración de cada uno de ellos, en el caso de que optaran por tributación individual» (art. 10, párrafo 3) | `importe / contribuyentes` solo en tributación individual; en conjunta no hay prorrateo | lectura literal del párrafo 3 |
| toda deducción en cuota | el importe nunca es negativo y el suelo `$0` se aplica al total | ADR 003 §4.1 |
| el prorrateo | se compone en `decimal` (`importe del agregado × 1/n`) y se convierte a `money` una sola vez | ADR 003 §3.d |
| el divisor `taxpayers_sharing_deduction` | se blinda con `Integer.max of (n, 1)`: un cero no puede dividir | ADR 003 §3.e.3 |

Tres precisiones de la spec congelada que **no** se prueban aquí porque no llegan al scope
(ADR 003 §4.2 y §4.4):

- **Art. 10, párrafo 2** (solo los descendientes con derecho al mínimo por descendientes del art. 58
  LIRPF) es una precondición del llamador: la lista de fechas de nacimiento llega ya depurada.
- **Art. 10, párrafo 3, primera frase** (solo los padres o ascendientes que convivan con los hijos)
  es también una precondición del llamador: el scope no recibe ningún dato de convivencia.
- **Art. 10, párrafo 1** (que el gasto exista y sea de material escolar) no se modela: la cuantía es
  fija por descendiente y la ley no la condiciona a gasto acreditado.

### 1.1 La interfaz congelada y la fórmula

Entradas: `descendants_birth_dates` (lista de fechas de nacimiento), `accrual_date`,
`taxpayers_sharing_deduction` (entero), `general_tax_base`, `savings_tax_base`, `filing_mode`,
`municipality_population`, `large_family_title`, `single_parent_with_two_children`. Salida:
`school_materials_deduction`.

```
  s = general_tax_base + savings_tax_base
  límite  = 30.000,00 si filing_mode = Individual ; 55.000,00 si filing_mode = Joint
  acceso  = article_12_bis_applies or (s <= límite)
  n_escolares = cuántas fechas de descendants_birth_dates dan edad cumplida en [6, 15] a accrual_date

  deducción = 0,00                                     si no hay acceso
            = max( $0.00 , n_escolares × 30,00 × 1/k )  si hay acceso

  k = taxpayers_sharing_deduction  si filing_mode = Individual   (blindado: max(k, 1))
    = 1                            si filing_mode = Joint        (el párrafo 3 no prorratea)
```

`article_12_bis_applies` es `municipality_population < 3000 and (large_family_title or
single_parent_with_two_children)`, literal del encabezado del art. 12 bis («siempre que … y además:»).

### 1.2 La cadena de excepciones de este artículo

El art. 10 no contiene ningún `label` que hacer prevalecer entre dos reglas de cuantía: la cuantía
es única (30 euros por descendiente) y sus dos restricciones son una puerta de renta y una regla de
reparto. La única precedencia que el texto impone es la del **art. 12 bis sobre el límite de renta
del art. 10** («no existirá ningún límite»), y no es una excepción que compita por el importe sino
la supresión del requisito. Por eso este fichero la prueba por parejas de casos idénticos salvo el
hecho que la dispara (§3.5) en lugar de con una cadena de `exception`. No se ha necesitado ninguna
`label` ni ninguna condición negativa artificial (`AGENTS.md` §1.2).

### 1.3 La escala autonómica y la columna «cuota íntegra»

El art. 10 no trae escala de gravamen ni cuadro de cuota íntegra: la deducción se resta de una cuota
que calcula otro módulo (`Extremadura_tax_liability`, W2-EX-01), y el precepto no publica ninguna
tabla de tramos. Los únicos «tramos» que este ticket declara son los **umbrales de renta** del
art. 10 y el **umbral de población** del art. 12 bis, que sí se prueban en sus dos extremos y en el
valor exacto. No hay, por tanto, columna «cuota íntegra» del BOE que contrastar en este ticket, y el
`clerk typecheck` de este fichero no puede verificar una escala que el artículo no contiene.

## 2. Las cuentas a mano

La cuantía por descendiente es fija y exacta: `30,00 × 1 = 30,00`; `30,00 × 2 = 60,00`;
`30,00 × 3 = 90,00`; `30,00 × 4 = 120,00`; `30,00 × 6 = 180,00`. No hay producto con fracción de
céntimo en la cuantía, así que el único redondeo posible es el del prorrateo:

| `n_escolares` | `k` | cadena en `decimal` | `money` (mitad fuera de cero) |
| ---: | ---: | :--- | ---: |
| 1 | 1 | `30 × 1,0 = 30` | $30.00 |
| 2 | 1 | `60 × 1,0 = 60` | $60.00 |
| 1 | 2 | `30 / 2 = 15` | $15.00 |
| 2 | 2 | `60 / 2 = 30` | $30.00 |
| 1 | 3 | `30 / 3 = 10` | $10.00 |
| 3 | 3 | `90 / 3 = 30` | $30.00 |
| 1 | 7 | `30 / 7 = 4,285714…` | $4.29 |
| 2 | 7 | `60 / 7 = 8,571428…` | $8.57 |

Los casos con `k = 2` y `k = 3` son exactos y no discriminan redondeo; los dos últimos sí: con `k = 7`
un módulo que redondease **por descendiente** daría `4,29 × 2 = 8,58` en el caso de dos escolares,
y el redondeo único del ADR 003 §3.d da `8,57`.

## 3. Casos

Convenciones de los bloques de abajo: `Individual` y `Joint` son los constructores de
`Fiscal_types.FilingMode`; las fechas se escriben `|AAAA-MM-DD|`; el municipio por defecto de los
casos que no prueban el art. 12 bis es de 20.000 habitantes (no entra en el umbral de 3.000) y los
hechos del art. 12 bis van a `false`.

### 3.1 Art. 10, párrafos 1 y 2 — cuantía fija por descendiente

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_One_Descendant_Full_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_One_Descendant_Full_30_00:
  # Un descendiente de 10 años (nacido 2016-05-04, devengo 2026-12-31), bases muy por debajo del
  # límite individual y un solo declarante: 30,00 × 1 × 1 = 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Two_Descendants_Full_60_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Two_Descendants_Full_60_00:
  # Dos descendientes en edad escolar (8 y 12 años): 30,00 × 2 = 60,00. La deducción se aplica «por
  # cada hijo o descendiente» (párrafo 2), no una sola vez por declaración.
  definition result.descendants_birth_dates equals [|2014-03-15|; |2018-07-12|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Zero_Descendants_Empty_List_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Zero_Descendants_Empty_List_0_00:
  # Lista vacía de descendientes con derecho al mínimo por descendientes: no hay sumando que contar,
  # 30,00 × 0 = 0,00 (art. 10, párrafo 2).
  definition result.descendants_birth_dates equals []
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Singleton_List_One_Descendant_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Singleton_List_One_Descendant_30_00:
  # El otro extremo del recorrido: lista de un solo elemento. Descendiente de 14 años (nacido
  # 2012-09-09): 30,00 × 1 = 30,00.
  definition result.descendants_birth_dates equals [|2012-09-09|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Four_Descendants_120_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Four_Descendants_120_00:
  # Cuatro descendientes, todos entre 6 y 15 años a 2026-12-31: 30,00 × 4 = 120,00.
  definition result.descendants_birth_dates equals [|2011-02-10|; |2013-08-01|; |2016-11-23|; |2019-04-30|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $28,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Six_Descendants_180_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Six_Descendants_180_00:
  # Seis descendientes en edad escolar, familia numerosa pero en un municipio grande (20.000): el
  # art. 12 bis no aplica y las bases quedan por debajo del límite individual.
  # 30,00 × 6 = 180,00.
  definition result.descendants_birth_dates equals [|2011-01-15|; |2012-05-05|; |2014-06-06|; |2016-07-07|; |2018-08-08|; |2020-09-09|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $180.00
```

### 3.2 Art. 10, párrafo 1 — «en edad escolar obligatoria» (umbrales de 6 y 15 años)

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_At_Six_Years_Exact_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_At_Six_Years_Exact_30_00:
  # Umbral inferior u = 6 años en su valor exacto: nacido 2020-12-31, el día del devengo 2026-12-31
  # cumple 6 años → «comprendida entre los 6 y 15 años» lo incluye → 30,00.
  definition result.descendants_birth_dates equals [|2020-12-31|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Below_Six_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Below_Six_0_00:
  # u − 1 día del umbral inferior: nacido 2021-01-01 tiene 5 años a 2026-12-31 (cumple 6 el
  # 2027-01-01), fuera del intervalo → 0,00.
  definition result.descendants_birth_dates equals [|2021-01-01|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_At_Fifteen_Years_Exact_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_At_Fifteen_Years_Exact_30_00:
  # Umbral superior u = 15 años en su valor exacto: nacido 2011-12-31 cumple 15 el día del devengo
  # 2026-12-31 → incluido → 30,00.
  definition result.descendants_birth_dates equals [|2011-12-31|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Sixteen_Years_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Sixteen_Years_0_00:
  # u + 1 año del umbral superior: nacido 2010-12-31 tiene 16 años a 2026-12-31 → fuera → 0,00. Un
  # módulo que solo comprobase el umbral inferior daría 30,00.
  definition result.descendants_birth_dates equals [|2010-12-31|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Fifteen_Until_Day_Before_Sixteen_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Fifteen_Until_Day_Before_Sixteen_30_00:
  # El lado interior del umbral superior: nacido 2011-01-01 tiene 15 años a 2026-12-31 (cumple 16 el
  # 2027-01-01) → incluido → 30,00. Junto con el caso anterior fija la frontera del día.
  definition result.descendants_birth_dates equals [|2011-01-01|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Mixed_List_Counts_Only_School_Age_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Mixed_List_Counts_Only_School_Age_30_00:
  # Lista mixta: un descendiente de 15 años y otro de 16. Solo el primero entra en el intervalo, así
  # que la deducción es 30,00 × 1 = 30,00 y no 60,00 (art. 10, párrafo 1).
  definition result.descendants_birth_dates equals [|2011-06-10|; |2010-06-10|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Leap_Birth_At_February_End_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Leap_Birth_At_February_End_30_00:
  # Nacido el 29 de febrero de 2020 (bisiesto) con devengo en fin de mes, 2026-02-28: el aniversario
  # se recorta al último día de febrero (ADR 001 y Fiscal_types.CompletedAge), así que cumple 6 años
  # ese mismo día → 30,00. Un cómputo que exigiera el 1 de marzo daría 0,00.
  definition result.descendants_birth_dates equals [|2020-02-29|]
  definition result.accrual_date equals |2026-02-28|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_March_First_Birth_At_February_End_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_March_First_Birth_At_February_End_0_00:
  # El otro lado de la misma frontera: nacido 2020-03-01 con devengo 2026-02-28 todavía no ha
  # cumplido 6 años → 0,00. Los dos casos separan el recorte al último día del mes del cómputo por
  # días.
  definition result.descendants_birth_dates equals [|2020-03-01|]
  definition result.accrual_date equals |2026-02-28|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Leap_Birth_Year_End_Accrual_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Leap_Birth_Year_End_Accrual_30_00:
  # El mismo nacido el 29 de febrero de 2020 con el devengo ordinario del ejercicio (2026-12-31):
  # 6 años cumplidos en febrero → 30,00.
  definition result.descendants_birth_dates equals [|2020-02-29|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Leap_2012_Birth_Fourteen_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Leap_2012_Birth_Fourteen_30_00:
  # Nacido el 29 de febrero de 2012: 14 años al devengo 2026-12-31 (el aniversario de 2026 se recorta
  # al 2026-02-28) → dentro del intervalo → 30,00.
  definition result.descendants_birth_dates equals [|2012-02-29|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Leap_2024_Birth_Two_Years_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Leap_2024_Birth_Two_Years_0_00:
  # Nacido el 29 de febrero de 2024 (bisiesto): 2 años a 2026-12-31, por debajo del intervalo
  # → 0,00.
  definition result.descendants_birth_dates equals [|2024-02-29|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_June_End_Accrual_At_Six_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_June_End_Accrual_At_Six_30_00:
  # Devengo en fin de mes distinto del 31 de diciembre (art. 13.2 LIRPF: una liquidación puede
  # devengarse antes): nacido 2020-06-30 cumple 6 años el 2026-06-30 → 30,00.
  definition result.descendants_birth_dates equals [|2020-06-30|]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_June_End_Accrual_Day_After_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_June_End_Accrual_Day_After_0_00:
  # Mismo devengo 2026-06-30 con nacimiento 2020-07-01: un día más joven, 5 años → 0,00.
  definition result.descendants_birth_dates equals [|2020-07-01|]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Age_Uses_Accrual_Date_Second_Year_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Age_Uses_Accrual_Date_Second_Year_0_00:
  # La misma fecha de nacimiento que el caso de 15 años exactos, con el devengo un año después
  # (2027-12-31): el descendiente tiene 16 años y queda fuera → 0,00. Aísla que la edad se mide en
  # `accrual_date` y no en una fecha fija del módulo.
  definition result.descendants_birth_dates equals [|2011-12-31|]
  definition result.accrual_date equals |2027-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

### 3.3 Art. 10, párrafo 1 — límite de renta en tributación individual (u = $30,000.00)

Todas las bases van con un descendiente de 10 años: el límite es lo único que separa 30,00 de 0,00.

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_Below_29999_99_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_Below_29999_99_30_00:
  # u − 0,01 del límite individual: 29.999,99 «no es superior a» 30.000 → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_At_30000_00_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_At_30000_00_30_00:
  # u del límite individual: «no sea superior a 30.000 euros» incluye el valor exacto (ADR 003 §1.1)
  # → acceso → 30,00 y no 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_Above_30000_01_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_Above_30000_01_0_00:
  # u + 0,01 del límite individual: 30.000,01 ya es superior a 30.000 → sin derecho → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_Split_Bases_At_30000_00_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_Split_Bases_At_30000_00_30_00:
  # El límite se mide sobre «las sumas de las bases imponibles general y del ahorro»:
  # 15.000,00 + 15.000,00 = 30.000,00 = u → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_Split_Bases_Above_30000_01_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_Split_Bases_Above_30000_01_0_00:
  # 29.999,99 + 0,02 = 30.000,01: cada base por separado está muy por debajo del límite, pero la
  # suma lo supera en un céntimo → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_Savings_Only_At_30000_00_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_Savings_Only_At_30000_00_30_00:
  # Todo el límite consumido por la base del ahorro: 0,00 + 30.000,00 = u → acceso → 30,00. Un
  # módulo que mirase solo la base general daría aquí lo mismo, pero fallaría en el caso siguiente.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $30,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Limit_Savings_Only_Above_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Limit_Savings_Only_Above_0_00:
  # 0,00 + 30.000,01 = 30.000,01 > u con base general cero → sin derecho → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $30,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

### 3.4 Art. 10, párrafo 1 — límite de renta en tributación conjunta (u = $55,000.00)

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Joint_Limit_Below_54999_99_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Joint_Limit_Below_54999_99_30_00:
  # u − 0,01 del límite conjunto: 54.999,99 → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Joint_Limit_At_55000_00_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Joint_Limit_At_55000_00_30_00:
  # u del límite conjunto: 55.000,00 exactos «no es superior a» 55.000 → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Joint_Limit_Above_55000_01_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Joint_Limit_Above_55000_01_0_00:
  # u + 0,01 del límite conjunto: 55.000,01 → sin derecho → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Joint_Limit_Split_Bases_At_55000_00_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Joint_Limit_Split_Bases_At_55000_00_30_00:
  # Suma sobre las dos bases en conjunta: 40.000,00 + 15.000,00 = 55.000,00 = u → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Joint_Ignores_Individual_Limit_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Joint_Ignores_Individual_Limit_30_00:
  # 30.000,01 en tributación conjunta: supera el límite individual pero el del art. 10 es 55.000
  # cuando se tributa conjuntamente → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Ind_Ignores_Joint_Limit_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Ind_Ignores_Joint_Limit_0_00:
  # 55.000,00 en tributación individual: cabe en el límite conjunto pero el suyo es 30.000 → sin
  # derecho → 0,00. Los dos casos juntos fijan que el límite depende de `filing_mode`.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Joint_Four_Descendants_120_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Joint_Four_Descendants_120_00:
  # Cuatro escolares en conjunta con la base justo en el límite: 30,00 × 4 = 120,00.
  definition result.descendants_birth_dates equals [|2011-02-10|; |2013-08-01|; |2016-11-23|; |2019-04-30|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $120.00
```

### 3.5 Art. 12 bis — exclusión de los límites de renta (umbral de 3.000 habitantes)

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Population_2999_Large_Family_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Population_2999_Large_Family_30_00:
  # u − 1 del umbral de población: 2.999 habitantes y familia numerosa (art. 12 bis a) → «no existirá
  # ningún límite» → 100.000,00 de base no impide la deducción → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Population_3000_Large_Family_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Population_3000_Large_Family_0_00:
  # u del umbral de población: 3.000 habitantes no es «inferior a 3.000» → el art. 12 bis no aplica
  # y rige el límite individual de 30.000 → 0,00. Junto al caso anterior fija la frontera.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Population_3001_Large_Family_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Population_3001_Large_Family_0_00:
  # u + 1 del umbral de población: 3.001 habitantes, mismo resultado que 3.000 → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Single_Parent_2999_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Single_Parent_2999_30_00:
  # La letra b) del art. 12 bis basta por sí sola: 2.999 habitantes y ascendiente separado con dos
  # hijos, base 90.000,00 → sin límite → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $90,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Neither_Condition_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Neither_Condition_0_00:
  # La población sola no basta: el encabezado del art. 12 bis exige «y además» la letra a) o la b).
  # 2.999 habitantes con los dos hechos a `false` → rige el límite de 30.000 → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Large_Family_Big_Town_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Large_Family_Big_Town_0_00:
  # Familia numerosa en un municipio de 50.000 habitantes: falta el requisito de población → límite
  # individual de 30.000 sobre 40.000,00 → 0,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 50000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Below_Limit_Still_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Below_Limit_Still_30_00:
  # El art. 12 bis no cambia la cuantía, solo el acceso: 2.999 habitantes, familia numerosa y base
  # 29.999,99 (por debajo también del límite) → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Single_Parent_Above_Individual_60_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Single_Parent_Above_Individual_60_00:
  # Un céntimo por encima del límite individual con la letra b) del art. 12 bis: 30.000,01 y dos
  # escolares → sin límite → 30,00 × 2 = 60,00.
  definition result.descendants_birth_dates equals [|2014-03-15|; |2018-07-12|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Joint_Above_Joint_Limit_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Joint_Above_Joint_Limit_30_00:
  # El art. 12 bis también deja sin efecto el límite de 55.000 en tributación conjunta: 60.000,00
  # con familia numerosa en un municipio de 2.999 habitantes → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Art12Bis_Zero_Population_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Art12Bis_Zero_Population_30_00:
  # Población 0 (entidad local menor sin datos o municipio deshabitado) sigue siendo «inferior a
  # 3.000»: con familia numerosa y base 200.000,00 → sin límite → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $200,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 0
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

### 3.6 Art. 10, párrafo 3 — prorrateo por partes iguales en tributación individual

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_One_Descendant_15_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_One_Descendant_15_00:
  # El caso del párrafo 3 con sus palabras: el hijo convive con ambos padres y optan por tributación
  # individual → 30,00 / 2 = 15,00 en cada declaración.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_Two_Descendants_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_Two_Descendants_30_00:
  # Dos escolares con dos declarantes: 30,00 × 2 = 60,00 y 60,00 / 2 = 30,00.
  definition result.descendants_birth_dates equals [|2014-03-15|; |2018-07-12|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_One_Taxpayer_Two_Descendants_60_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_One_Taxpayer_Two_Descendants_60_00:
  # Un solo declarante: no hay prorrateo y la deducción es entera, 60,00. Es el control frente al
  # caso anterior, que con los mismos dos hijos da la mitad.
  definition result.descendants_birth_dates equals [|2014-03-15|; |2018-07-12|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Three_Taxpayers_One_Descendant_10_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Three_Taxpayers_One_Descendant_10_00:
  # «por partes iguales» no fija el número de declarantes: dos padres y un ascendiente conviven con
  # el escolar → 30,00 / 3 = 10,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $10.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Three_Taxpayers_Three_Descendants_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Three_Taxpayers_Three_Descendants_30_00:
  # Tres escolares entre tres declarantes: 30,00 × 3 = 90,00 y 90,00 / 3 = 30,00.
  definition result.descendants_birth_dates equals [|2011-02-10|; |2014-06-06|; |2018-08-08|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Seven_Taxpayers_One_Descendant_4_29:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Seven_Taxpayers_One_Descendant_4_29:
  # Redondeo único sobre un reparto que no es exacto: 30,00 / 7 = 4,285714… → 4,29 (mitad fuera de
  # cero, ADR 003 §3.d). El prorrateo se compone en `decimal` y se convierte a `money` una sola vez.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 7
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $4.29
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Seven_Taxpayers_Two_Descendants_8_57:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Seven_Taxpayers_Two_Descendants_8_57:
  # El caso que discrimina el redondeo único: (30,00 × 2) / 7 = 60 / 7 = 8,571428… → 8,57. Un
  # módulo que redondease por descendiente antes de sumar daría 4,29 × 2 = 8,58.
  definition result.descendants_birth_dates equals [|2014-03-15|; |2018-07-12|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 7
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $8.57
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Zero_Taxpayers_Divisor_Guarded_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Zero_Taxpayers_Divisor_Guarded_30_00:
  # Divisor a cero: `taxpayers_sharing_deduction = 0` no es un supuesto del párrafo 3, pero el
  # divisor se blinda con `Integer.max of (n, 1)` (ADR 003 §3.e.3) → 30,00 / 1 = 30,00 y nunca una
  # división por cero.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_Joint_No_Prorateo_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_Joint_No_Prorateo_30_00:
  # El prorrateo del párrafo 3 solo se aplica «en el caso de que optaran por tributación
  # individual»: declaración conjunta con dos convivientes → 30,00 enteros.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_Joint_Two_Descendants_60_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_Two_Taxpayers_Joint_Two_Descendants_60_00:
  # Conjunta con dos convivientes y dos escolares: 30,00 × 2 = 60,00 sin dividir por 2.
  definition result.descendants_birth_dates equals [|2014-03-15|; |2018-07-12|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Sharing_With_Art12Bis_Two_Taxpayers_15_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Sharing_With_Art12Bis_Two_Taxpayers_15_00:
  # Las dos reglas a la vez: art. 12 bis (2.999 habitantes, familia numerosa, base 80.000,00 → sin
  # límite), prorrateo entre dos declarantes en individual y un escolar fuera de edad en la lista.
  # (30,00 × 1) / 2 = 15,00.
  definition result.descendants_birth_dates equals [|2016-05-04|; |2009-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $15.00
```

### 3.7 Clases de entrada — importes negativos, bases a cero y listas extremas

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Negative_General_Base_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Negative_General_Base_30_00:
  # Importe negativo literal: la base liquidable general puede ser negativa y la ley no la prohíbe.
  # s = (−5.000,00) + 0,00 = −5.000,00 <= 30.000 → acceso → 30,00. El signo no quita el derecho.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Negative_Both_Bases_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Negative_Both_Bases_30_00:
  # Las dos bases negativas: s = (−1.000,00) + (−2.000,00) = −3.000,00 → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Negative_General_Plus_Savings_Above_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Negative_General_Plus_Savings_Above_0_00:
  # s = (−5.000,00) + 35.000,01 = 30.000,01 > 30.000 → sin derecho → 0,00. Discrimina una suma que
  # ignorase el signo de la base general: con (−5.000,00) + 35.000,00 = 30.000,00 el valor absoluto
  # daría 40.000,00 y el mismo 0,00, pero en el límite exacto se separan.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $35,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Negative_Savings_At_Limit_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Negative_Savings_At_Limit_30_00:
  # Base del ahorro negativa que deja la suma un céntimo por debajo del límite: 30.000,00 +
  # (−0,01) = 29.999,99 → acceso → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals -$0.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Zero_Bases_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Zero_Bases_30_00:
  # El punto inferior del umbral se prueba en $0: s = 0,00 + 0,00 = 0,00 <= 30.000 → 30,00.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_One_Cent_Bases_30_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_One_Cent_Bases_30_00:
  # Y en $0,01: s = 0,01 + 0,00 = 0,01 → acceso → 30,00. No hay suelo ni umbral en cero.
  definition result.descendants_birth_dates equals [|2016-05-04|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Empty_List_With_Art12Bis_0_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Empty_List_With_Art12Bis_0_00:
  # Sin descendientes no hay sumando, aunque el art. 12 bis elimine el límite y la base sea enorme:
  # 30,00 × 0 = 0,00.
  definition result.descendants_birth_dates equals []
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $250,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 500
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Extremadura_W2EX07_Singleton_List_Sharing_Two_Taxpayers_15_00:
  output result scope Extremadura_school_materials_deduction.ExtremaduraSchoolMaterialsDeduction

scope Test_Extremadura_W2EX07_Singleton_List_Sharing_Two_Taxpayers_15_00:
  # Lista de un solo elemento con prorrateo: 30,00 / 2 = 15,00.
  definition result.descendants_birth_dates equals [|2013-10-20|]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.school_materials_deduction = $15.00
```

## 4. Cobertura de umbrales y clases de entrada

| Umbral / clase | Casos de este fichero |
| :--- | :--- |
| `$30,000.00` (individual) | 29.999,99 · 30.000,00 · 30.000,01 (§3.3), suma partida en el límite y en el céntimo que lo rompe |
| `$55,000.00` (conjunta) | 54.999,99 · 55.000,00 · 55.000,01 (§3.4), suma partida en el límite |
| 6 años | 6 años exactos · 5 años y un día · nacido el 29 de febrero con devengo al fin de febrero (§3.2) |
| 15 años | 15 años exactos · 16 años · 15 años y un día antes de los 16 · la misma fecha un año después (§3.2) |
| 3.000 habitantes | 2.999 · 3.000 · 3.001 · 0 · 50.000 (§3.5) y el caso sin la letra a) ni la b) |
| `$30.00` (cuantía fija) | 1, 2, 3, 4 y 6 descendientes (§3.1) y 0 descendientes con lista vacía |
| `negative_money` | −$5.000,00 · −$1.000,00 · −$2.000,00 · −$0,01 (§3.7) |
| `zero_divisor` | `taxpayers_sharing_deduction = 0` (§3.6) y bases a `$0.00` (§3.7) |
| `empty_and_singleton_list` | `[]` en dos casos y listas de un solo elemento en dos casos (§3.1, §3.6, §3.7) |
| `boundary_dates` | 2026-12-31 · 2026-06-30 · 2026-02-28 · 2024-02-29 · 2020-02-29 (§3.2) |
