> Using Asturias_school_materials_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AS-11 Libros de texto y material escolar (Asturias, art. 14 ter)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla,
el hallazgo es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala
con el cierre JSON del ticket (`docs/ticket_reports/W2-AS-11__oracle.json`).

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (`BOE-A-2015-945`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), **artículo 14 ter** (líneas 459-491). La interfaz
que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/asturias.json`, con huella
`b9a88af33cfb718d7ce18062dfc3e141ade8a65819ccb448717944033cce9760`.

## 0. Texto del artículo (cita literal)

**Artículo 14 ter. Deducción por adquisición de libros de texto y material escolar.**

1\. Los contribuyentes podrán deducirse los importes destinados a la adquisición de libros de texto para sus descendientes, que hayan sido editados para Educación Primaria y Educación Secundaria Obligatoria, así como las cantidades destinadas a la adquisición de material escolar para dichos niveles educativos con los siguientes límites:

a) En las declaraciones conjuntas, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

– Hasta 12 000,00 euros: 100 euros por descendiente.

– Entre 12 000,01 y 20 000,00 euros: 75 euros por descendiente.

– Entre 20 000,01 y 37 000,00 euros: 50 euros por descendiente.

b) En las declaraciones individuales, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

– Hasta 6 500,00 euros: 50 euros por descendiente.

– Entre 6 500,01 y 10 000,00: euros 37,50 euros por descendiente.

– Entre 10 000,01 y 26 000,00 euros: 25 euros por descendiente.

c) En el supuesto de contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales, el importe máximo de la deducción será de 150 euros en el supuesto de declaración conjunta y 75 euros cuando se opte por presentar declaración individual.

2\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26 000 euros en tributación individual, ni a 37 000 euros en tributación conjunta.

3\. La deducción corresponderá al ascendiente que haya satisfecho las cantidades destinadas a la adquisición de los libros de texto y del material escolar. Cuando exista más de un contribuyente con derecho a la aplicación del beneficio fiscal, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

4\. La deducción establecida en el presente artículo deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas percibidas en el período impositivo procedentes del Principado de Asturias o de cualquier otra Administración Pública que cubra la totalidad o parte de los gastos por adquisición de los libros de texto y material escolar.

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 007 §5)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «podrán deducirse los importes … con los siguientes límites» (art. 14 ter.1) | la deducción es el 100 % del gasto **acotado por el tope**: `min(gasto_i, tope)` por descendiente | lectura literal + nota de la spec congelada |
| «Hasta U» en cabecera de tramo (12.000,00 y 6.500,00) | `s <= U`: el valor exacto pertenece al tramo que abre | ADR 003 §1.1 y §1.2 |
| «Entre X,01 e Y,00» (12.000,01-20.000,00, etc.) | los dos extremos escritos son del tramo: el límite publicado es del tramo inferior | ADR 003 §1.2 |
| «no resulte superior a 26 000 euros … ni a 37 000» (art. 14 ter.2) | acceso = `s <= 26.000` en individual y `s <= 37.000` en conjunta; por encima no hay derecho, no el tope del último tramo | ADR 003 §1.1, fila «no supere U» |
| «la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro» (art. 14 ter.1) | `s = general_tax_base + savings_tax_base`, con el signo que traigan las bases | lectura literal (misma magnitud para el apartado 2) |
| «el importe máximo de la deducción será de 150 euros … y 75 euros» (art. 14 ter.1.c) | para la unidad con título de familia numerosa el límite es 150,00 en conjunta y 75,00 en individual, por cada hijo que origina el derecho | lectura literal del apartado 1.c) con la precisión del Manual recogida en la spec |
| «deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas» (art. 14 ter.4) | primero el tope y después la beca, hijo a hijo: `max($0, min(gasto_i, tope) − beca_i)` | lectura literal («la deducción … deberá minorarse») + Manual en la spec |
| «el importe de la deducción se prorrateará por partes iguales» (art. 14 ter.3) | el **tope** no se divide: se acota por hijo, se suma y se divide el importe entre los contribuyentes con derecho | literal «el importe de la deducción —no así el límite máximo—» de la spec congelada |
| toda deducción en cuota | el importe nunca es negativo y cada sumando se acota en `$0` por separado | ADR 003 §4.1 |
| reparto entre contribuyentes | una sola conversión a `money` al final de la cadena `decimal` | ADR 003 §3.d |

Dos precisiones de la spec congelada que **no** llegan al scope (ADR 003 §4.2): qué ediciones
de libros y qué material escolar dan derecho (art. 14 ter.1, calificación del gasto) y a qué
ascendiente corresponde la deducción cuando varios han pagado (art. 14 ter.3, primera frase):
el llamador entrega en `school_expenses` los importes que ya dan derecho y en
`taxpayers_sharing_deduction` el número de contribuyentes con derecho sobre el mismo gasto.

### 1.1 La tabla de topes que se deduce del artículo

Con `s = general_tax_base + savings_tax_base`:

| Modalidad | Título de familia numerosa | `s` | Tope por descendiente |
| :--- | :--- | :--- | ---: |
| Conjunta | no | `s <= 12.000,00` | $100.00 |
| Conjunta | no | 12.000,01 - 20.000,00 | $75.00 |
| Conjunta | no | 20.000,01 - 37.000,00 | $50.00 |
| Conjunta | sí | `s <= 37.000,00` (sin tramos) | $150.00 |
| Individual | no | `s <= 6.500,00` | $50.00 |
| Individual | no | 6.500,01 - 10.000,00 | $37.50 |
| Individual | no | 10.000,01 - 26.000,00 | $25.00 |
| Individual | sí | `s <= 26.000,00` (sin tramos) | $75.00 |
| cualquiera | cualquiera | por encima del límite del art. 14 ter.2 | sin derecho → $0.00 |

El límite de acceso del art. 14 ter.2 y el último tramo del cuadro cierran en la misma cifra
en las dos modalidades (26.000,00 y 37.000,00), de modo que no queda hueco entre «fuera de
tramo» y «sin derecho»: los casos `*_Above_*_01` prueban las dos cosas a la vez.

### 1.2 La cadena de excepciones: este artículo no necesita ninguna

El art. 14 ter no tiene dos reglas que puedan concurrir sobre el mismo hecho, así que no hay
ningún `label` que hacer prevalecer y ningún `Conflict` que silenciar (`AGENTS.md` §1.2):

- Las letras a) y b) del apartado 1 se reparten por la modalidad de tributación, que es un dato
  del contrato (`filing_mode`), y no se solapan.
- La letra c) **no compite** con el cuadro: sus dos importes (150,00 y 75,00) son mayores que
  todos los del cuadro en su modalidad (100,00 > 75,00 > 50,00 y 50,00 > 37,50 > 25,00), de modo
  que un máximo que se acumulase al cuadro nunca llegaría a recortar nada y la letra c) sería
  letra muerta. La única lectura operativa es la que se prueba aquí: para la unidad con título
  de familia numerosa el límite **es** el de la letra c). Los casos `LF_*_Base_*` con base baja
  son los que discriminan esa lectura frente a `min(cuadro; 150,00)`.
- El apartado 2 no es una excepción que compita con el importe: es la puerta de acceso, y sus
  casos (`*_Above_*_01`) devuelven $0.00 aunque el tope del tramo sea positivo.

### 1.3 La escala autonómica y la columna «cuota íntegra»

Este artículo **no trae escala de gravamen ni cuadro de cuota íntegra**: la deducción se resta
de una cuota que calcula otro módulo (`Asturias_tax_liability`) sobre la escala del art. 2, y
los únicos «tramos» de este precepto son los tres escalones de base imponible de cada modalidad,
que sí se prueban en sus dos extremos (`u − 0,01`, `u` y `u + 0,01`, ADR 003 §1.2) en los casos
`*_Base_*` de §3.1 y §3.2. La coherencia de la columna «cuota íntegra» del cuadro del art. 2 y
el caso de control de 11.377,61 frente a 11.377,62 son del ticket de la escala (`W2-AS-01`) y
de su módulo, y se deciden en `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §5: no se
replican aquí, donde no hay ninguna cuota que contrastar.

## 2. Las cuentas a mano

Para cada declarante, con `s = general_tax_base + savings_tax_base`:

```
                  ⎧ $0.00                                        si s supera el límite del
                  ⎪                                             art. 14 ter.2
  deducción =     ⎨
                  ⎪ Σ_i max( $0.00 , min(gasto_i, tope) − beca_i )
                  ⎩ ───────────────────────────────────────────── , un solo redondeo
                                  max(cotitulares, 1)
```

`tope` sale de la tabla de §1.1; `gasto_i` y `beca_i` son los dos campos del i-ésimo
`AsturiasSchoolExpense`. La suma se hace en `decimal`, se divide entre los contribuyentes con
derecho y se convierte a `money` una sola vez (ADR 003 §3.d).

### 2.1 Fronteras de cada umbral declarado

| Umbral `u` | Precepto | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- | :--- |
| 6.500,00 | art. 14 ter.1.b) tramo 1 | tope 50,00 | tope 50,00 | tope 37,50 |
| 10.000,00 | art. 14 ter.1.b) tramo 2 | tope 37,50 | tope 37,50 | tope 25,00 |
| 12.000,00 | art. 14 ter.1.a) tramo 1 | tope 100,00 | tope 100,00 | tope 75,00 |
| 20.000,00 | art. 14 ter.1.a) tramo 2 | tope 75,00 | tope 75,00 | tope 50,00 |
| 26.000,00 | art. 14 ter.2 (individual) | con derecho | con derecho | sin derecho |
| 37.000,00 | art. 14 ter.2 (conjunta) | con derecho | con derecho | sin derecho |
| 50,00 / 37,50 / 25,00 | topes individuales | `u − 0,01` no se recorta | igual al tope | `u + 0,01` recortado |
| 100,00 / 75,00 / 150,00 | topes de la conjunta y de la letra c) | `u − 0,01` no se recorta | igual al tope | `u + 0,01` recortado |

Los umbrales en importe se prueban, además, por el lado del **gasto**: con el tope ya fijado,
`gasto = tope − 0,01`, `gasto = tope` y `gasto = tope + 0,01` en cada uno de los siete topes
(100,00, 75,00, 50,00, 37,50, 25,00, 150,00 y el 75,00 de la letra c) en individual).

### 2.2 Desambiguaciones que fijan los casos

| Caso | Lectura que fija | La lectura descartada daría |
| :--- | :--- | :--- |
| `Ind_Beca_Reduces_20_00` | tope y después beca: 50 − 30 = **20,00** | beca y después tope: min(970; 50) = 50,00 |
| `Joint_Becas_Per_Descendant_Spread_100_00` | suelo por hijo: 0 + 100 = **100,00** | becas sobre el total: 50,00 |
| `Sharing_Three_Cap_First_33_33` | tope y después reparto: 100 ÷ 3 = **33,33** | reparto y después tope: 100,00 |
| `Sharing_Three_Single_Rounding_50_00` | una sola conversión: 150 ÷ 3 = **50,00** | 16,67 × 3 = 50,01 |
| `Joint_Two_Descendants_200_00` | tope por hijo: 100 × 2 = **200,00** | tope único por declaración: 100,00 |
| `Ind_Base_20000_00_25_00` | cada modalidad con su columna: **25,00** | la columna conjunta: 75,00 |
| `LF_Joint_Base_12000_00` | la letra c) es el límite de la familia numerosa: **150,00** | min(100; 150) = 100,00 |

## 3. Casos

Todos los escenarios fijan las seis entradas del contrato congelado (`school_expenses`,
`large_family_title`, `general_tax_base`, `savings_tax_base`, `filing_mode` y
`taxpayers_sharing_deduction`) y aseveran la salida `school_materials_deduction`. Las listas se
escriben con el nombre completo de la estructura
(`Asturias_school_materials_deduction.AsturiasSchoolExpense`) y con sus dos campos siempre
presentes, aunque valgan cero.

### 3.1 Art. 14 ter.1.b) y .2 — fronteras en tributación individual

El gasto es 1.000,00 euros, muy por encima del tope de cualquier tramo, para que lo que se mida
sea la puerta y el tramo, no el tope (eso lo hacen los casos de §3.5).

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_6499_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_6499_99:
  # Art. 14 ter.1.b) tramo 1 y art. 14 ter.2: s = 6.499,99 < 6.500,00 → tramo «Hasta 6.500
  # euros: 50 euros por descendiente». Gasto 1.000,00 > 50,00 → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_6500_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_6500_00:
  # u del tramo 1 individual: 6.500,00 es del tramo «Hasta 6 500,00 euros» (el límite publicado
  # es del tramo inferior, ADR 003 §1.2) → tope 50,00 → 50,00 y no 37,50.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_6500_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_6500_01:
  # u + 0,01: 6.500,01 abre el tramo «Entre 6 500,01 y 10 000,00 euros: … 37,50 euros» → 37,50.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_9999_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_9999_99:
  # Tramo 2 individual por su extremo superior, un céntimo antes del límite: 37,50.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_10000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_10000_00:
  # u del tramo 2 individual: «Entre 6 500,01 y 10 000,00» incluye 10.000,00 → 37,50.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_10000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_10000_01:
  # u + 0,01: 10.000,01 abre el tramo «Entre 10 000,01 y 26 000,00 euros: 25 euros» → 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_25999_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_25999_99:
  # Último céntimo del tramo de 25,00 en individual: 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $25,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_26000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_26000_00:
  # u del art. 14 ter.2 en individual: «no resulte superior a 26 000 euros» incluye el valor
  # exacto (ADR 003 §1.1) → hay derecho y el tramo es el de 25,00 → 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_26000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_26000_01:
  # u + 0,01 del art. 14 ter.2 en individual: 26.000,01 supera el límite y el apartado 2 deja
  # sin derecho → 0,00, no el tope de 25,00 del tramo anterior.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

### 3.2 Art. 14 ter.1.a) y .2 — fronteras en tributación conjunta

El gasto sigue siendo 1.000,00 euros para que lo medido sea el tramo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_11999_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_11999_99:
  # Tramo 1 de la conjunta un céntimo por debajo: «Hasta 12 000,00 euros: 100 euros por
  # descendiente» → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_12000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_12000_00:
  # u del tramo 1 de la conjunta: 12.000,00 pertenece a «Hasta 12 000,00» → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_12000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_12000_01:
  # u + 0,01: «Entre 12 000,01 y 20 000,00 euros: 75 euros por descendiente» → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_19999_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_19999_99:
  # Tramo 2 de la conjunta un céntimo por debajo de 20.000,00 → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_20000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_20000_00:
  # u del tramo 2 de la conjunta: 20.000,00 es del tramo que se cierra con «20 000,00» → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_20000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_20000_01:
  # u + 0,01: «Entre 20 000,01 y 37 000,00 euros: 50 euros por descendiente» → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_36999_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_36999_99:
  # Último céntimo del tramo de 50,00 en conjunta → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $36,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_37000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_37000_00:
  # u del art. 14 ter.2 en conjunta: «ni a 37 000 euros en tributación conjunta» incluye el
  # valor exacto → hay derecho, tramo de 50,00 → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $37,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_37000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_37000_01:
  # u + 0,01 del art. 14 ter.2 en conjunta → sin derecho → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $37,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

### 3.3 La modalidad y la suma de las dos bases

El art. 14 ter.1 mide el tramo sobre «la cantidad resultante de la suma de la
base imponible general y de la base imponible del ahorro», y el art. 14 ter.2
sobre la misma magnitud: estos casos aíslan las dos cosas.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_20000_00_25_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_20000_00_25_00:
  # La misma base de 20.000,00 en individual: el tope es el del tramo 3 individual
  # (10.000,01–26.000,00) = 25,00, no los 75,00 de la conjunta. Fija que la modalidad entra
  # en el cálculo y que cada columna del cuadro es la suya.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Base_30000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Base_30000_00:
  # Conjunta con 30.000,00: dentro del límite de 37.000 del apartado 2 y del tramo 3 → 50,00.
  # El caso siguiente prueba que en individual esa misma base no da derecho.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Base_30000_00_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Base_30000_00_0_00:
  # Individual con 30.000,00: supera los 26.000 del art. 14 ter.2 → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Split_Bases_At_26000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Split_Bases_At_26000_00:
  # El límite se mide sobre «la suma de la base imponible general y de la base imponible del
  # ahorro»: 13.000,00 + 13.000,00 = 26.000,00 = u → derecho → tramo de 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $13,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Split_Bases_26000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Split_Bases_26000_01:
  # Las dos bases por separado están muy por debajo de 26.000, pero la suma da 26.000,01 →
  # 0,00. Una implementación que comparase una sola base daría 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $13,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Savings_Only_At_26000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Savings_Only_At_26000_00:
  # Base del ahorro sola: 0,00 + 26.000,00 = u → derecho, tramo de 25,00 → 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $26,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Savings_Only_26000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Savings_Only_26000_01:
  # Base del ahorro sola un céntimo por encima del límite → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $26,000.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Split_Bases_At_37000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Split_Bases_At_37000_00:
  # Conjunta: 20.000,00 + 17.000,00 = 37.000,00 = u → derecho, tramo 3 → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $17,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Split_Bases_37000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Split_Bases_37000_01:
  # Conjunta: la suma da 37.000,01 → sin derecho → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $17,000.01
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

### 3.4 Art. 14 ter.1.c) — familia numerosa

«El importe máximo de la deducción será de 150 euros en el supuesto de
declaración conjunta y 75 euros cuando se opte por presentar declaración
individual», referido a cada hijo que origina el derecho. La letra c) no exime del
límite de base imponible del apartado 2: los casos `*_Above_*_01` lo fijan.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_6500_00_75_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_6500_00_75_00:
  # Familia numerosa en individual con base del tramo 1: la letra c) fija el máximo en 75,00
  # (el cuadro daría 50,00) → 75,00. Los dos importes de la letra c) están referidos a cada
  # hijo que origina el derecho (Manual AEAT, recogido en la spec congelada).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_26000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_26000_00:
  # Familia numerosa en individual en el límite del art. 14 ter.2: 26.000,00 da derecho y el
  # máximo de la letra c) es 75,00 en todos los tramos → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_26000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_26000_01:
  # El art. 14 ter.2 no distingue: la familia numerosa con 26.000,01 en individual tampoco
  # tiene derecho → 0,00, aunque el máximo de la letra c) sea 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $26,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_10000_01_75_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Base_10000_01_75_00:
  # El máximo de la letra c) es único por hijo en individual: 75,00 también en el tramo
  # 10.000,01–26.000,00, donde el cuadro daría 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_12000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_12000_00:
  # Familia numerosa en conjunta con base del tramo 1: la letra c) da 150,00 frente a los
  # 100,00 del cuadro → 150,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_20000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_20000_01:
  # Familia numerosa en conjunta en el tercer tramo: 150,00 frente a los 50,00 del cuadro.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_30000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_30000_00:
  # Familia numerosa en conjunta con 30.000,00: dentro del límite de 37.000 del apartado 2 y
  # con el máximo de 150,00 de la letra c).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_37000_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_37000_00:
  # Familia numerosa en conjunta en el límite exacto del art. 14 ter.2 → 150,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $37,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_37000_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Base_37000_01:
  # Familia numerosa en conjunta un céntimo por encima del límite del art. 14 ter.2 → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $37,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Two_Descendants_300_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Two_Descendants_300_00:
  # La letra c) es un máximo por cada hijo que origina el derecho (spec congelada y Manual):
  # dos hijos × 150,00 = 300,00, no un único máximo de 150,00 para el conjunto.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $300.00
```

### 3.5 El tope recorta el gasto: cada tope en `u − 0,01`, `u` y `u + 0,01`

Ningún tope del artículo es un importe fijo que se sume: todos acotan el gasto, así
que el resultado es `min(gasto, tope)` y el céntimo por encima del tope no se deduce.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_99_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_99_99:
  # Conjunta tramo 1 (tope 100,00) con gasto un céntimo por debajo del tope: 99,99.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $99.99 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_At_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_At_100_00:
  # Gasto exactamente igual al tope de 100,00 → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $100.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_100_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_100_01:
  # Gasto un céntimo por encima del tope de 100,00: el tope lo recorta → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $100.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_74_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_74_99:
  # Conjunta tramo 2 (tope 75,00) con gasto de 74,99: no lo toca el tope → 74,99.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $74.99 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $74.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_At_75_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_At_75_00:
  # Gasto exactamente igual al tope de 75,00 → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $75.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_75_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_75_01:
  # Gasto un céntimo por encima del tope de 75,00 → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $75.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_49_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_49_99:
  # Conjunta tramo 3 (tope 50,00) con gasto de 49,99 → 49,99.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $49.99 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $49.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_50_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_50_01:
  # Gasto un céntimo por encima del tope de 50,00 → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $50.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_At_50_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_At_50_00:
  # Individual tramo 1 (tope 50,00), gasto igual al tope → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $50.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_50_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_50_01:
  # Gasto un céntimo por encima del tope de 50,00 en individual → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $50.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_37_49:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_37_49:
  # Individual tramo 2 (tope 37,50) con gasto de 37,49 → 37,49.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $37.49 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.49
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_At_37_50:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_At_37_50:
  # Gasto exactamente igual al tope de 37,50 → 37,50.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $37.50 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_37_51:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_37_51:
  # Gasto un céntimo por encima del tope de 37,50 → 37,50.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $37.51 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_24_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_24_99:
  # Individual tramo 3 (tope 25,00) con gasto de 24,99 → 24,99.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $24.99 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $24.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Expense_25_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Expense_25_01:
  # Gasto un céntimo por encima del tope de 25,00 → 25,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $25.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Expense_149_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Expense_149_99:
  # Familia numerosa en conjunta (máximo 150,00) con gasto de 149,99 → 149,99.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $149.99 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Expense_At_150_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Expense_At_150_00:
  # Gasto exactamente igual al máximo de 150,00 de la letra c) → 150,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $150.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Joint_Expense_150_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Joint_Expense_150_01:
  # Gasto un céntimo por encima del máximo de 150,00 → 150,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $150.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Expense_74_99:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Expense_74_99:
  # Familia numerosa en individual (máximo 75,00) con gasto de 74,99 → 74,99.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $74.99 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $74.99
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Expense_At_75_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Expense_At_75_00:
  # Gasto exactamente igual al máximo de 75,00 de la letra c) en individual → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $75.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_LF_Ind_Expense_75_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_LF_Ind_Expense_75_01:
  # Gasto un céntimo por encima del máximo de 75,00 → 75,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $75.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $75.00
```

### 3.6 El suelo $0 y el primer céntimo

ADR 003 §4.1: el suelo se prueba en `$0` y en `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Expense_Zero_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Expense_Zero_0_00:
  # Gasto $0,00 con tope de 50,00: no hay importe que deducir → 0,00 (ADR 003 §4.1).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $0.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Expense_One_Cent_0_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Expense_One_Cent_0_01:
  # Gasto de un céntimo por debajo del tope → 0,01.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $0.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Expense_One_Cent_0_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Expense_One_Cent_0_01:
  # El mismo primer céntimo en conjunta → 0,01.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $0.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.01
```

### 3.7 Art. 14 ter.4 — la beca minora la deducción ya limitada, hijo a hijo

«La deducción … deberá minorarse, por cada descendiente, en la cantidad
correspondiente a las becas y ayudas»: primero el tope, después la beca, y el suelo
de $0 por cada sumando.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Reduces_20_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Reduces_20_00:
  # Tope 50,00 menos beca de 30,00 → 20,00. El orden importa: si la beca se restase antes del
  # tope daría min(970,00; 50,00) = 50,00; la ley dice «la deducción … deberá minorarse».
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $30.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Equals_Cap_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Equals_Cap_0_00:
  # Beca igual al tope ya aplicado: 50,00 − 50,00 = 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $50.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Exceeds_Cap_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Exceeds_Cap_0_00:
  # Beca un céntimo por encima del tope: 50,00 − 50,01 = −0,01, y el sumando se acota en $0
  # → 0,00 (ADR 003 §4.1: la deducción no puede ser negativa).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $50.01 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_One_Cent_Below_Cap_0_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_One_Cent_Below_Cap_0_01:
  # Beca un céntimo por debajo del tope: 50,00 − 49,99 = 0,01.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $49.99 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_On_Expense_Below_Cap_30_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_On_Expense_Below_Cap_30_00:
  # Gasto 40,00 (por debajo del tope de 50,00) con beca de 10,00: la beca resta del gasto, no
  # del tope → 40,00 − 10,00 = 30,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $40.00 -- scholarships_for_same_expense: $10.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_On_Zero_Expense_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_On_Zero_Expense_0_00:
  # Gasto 0,00 con beca de 0,01: 0,00 − 0,01 = −0,01 acotado en $0 → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $0.00 -- scholarships_for_same_expense: $0.01 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Becas_Per_Descendant_Spread_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Becas_Per_Descendant_Spread_100_00:
  # El suelo es de cada sumando: hijo 1, tope 100,00 − beca 150,00 → 0,00 (no −50,00); hijo 2 →
  # 100,00. Suma 100,00. Restar las becas del total daría 50,00, que es lo que este caso
  # descarta («por cada descendiente», art. 14 ter.4).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $150.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Becas_Per_Descendant_160_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Becas_Per_Descendant_160_00:
  # Dos hijos con tope de 100,00 cada uno y becas distintas: (100 − 30) + (100 − 10) = 160,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $30.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $10.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $160.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Zero_At_Cap_50_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Ind_Beca_Zero_At_Cap_50_00:
  # Beca $0,00 declarada de forma explícita: el tope no se toca → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

### 3.8 Art. 14 ter.3 — prorrateo por partes iguales del importe

El límite es por descendiente y no se divide; lo que se divide es el importe
resultante. La cadena se arrastra en `decimal` y se convierte a `money` una sola
vez (ADR 003 §3.d), y el divisor se blinda con `Integer.max of (n, 1)`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Two_Descendants_200_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Two_Descendants_200_00:
  # El tope es por descendiente y se aplica a cada uno, no de forma global (spec congelada):
  # 100,00 × 2 = 200,00. Un tope único por declaración daría 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Joint_Two_Descendants_Sharing_Two_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Joint_Two_Descendants_Sharing_Two_100_00:
  # Los mismos 200,00 entre dos contribuyentes con derecho: 200,00 ÷ 2 = 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Three_Cap_First_33_33:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Three_Cap_First_33_33:
  # Se acota primero (tope 100,00) y se prorratea después: 100,00 ÷ 3 = 33,333… → 33,33. La otra
  # lectura —repartir el gasto y luego acotar— daría min(333,333…; 100,00) = 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $33.33
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Two_Expense_Below_Cap_20_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Two_Expense_Below_Cap_20_00:
  # Gasto 40,00 por debajo del tope de 100,00, entre dos contribuyentes → 20,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $40.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_One_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_One_100_00:
  # Un solo contribuyente con derecho: el importe no se divide → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Zero_Divisor_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Zero_Divisor_100_00:
  # zero_divisor: el art. 14 ter.3 prevé más de un contribuyente con derecho, así que 0 está
  # fuera de dominio; el divisor se blinda con Integer.max of (1) y el importe es el íntegro
  # → 100,00 (nunca una división por cero ni 0,00).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Negative_Divisor_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Negative_Divisor_100_00:
  # Un número negativo de contribuyentes está fuera de dominio y el mismo blindaje
  # Integer.max of (n, 1) lo lleva a 1 → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Zero_Divisor_No_Right_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Zero_Divisor_No_Right_0_00:
  # El divisor blindado no inventa derecho: sin derecho por el art. 14 ter.2 (30.000,00 en
  # individual) y con 0 contribuyentes la deducción es 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Three_Single_Rounding_50_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Three_Single_Rounding_50_00:
  # Redondeo único (ADR 003 §3.d): tres hijos a tope de 50,00 son 150,00 y 150,00 ÷ 3 = 50,00.
  # Dividir cada hijo en money antes de sumar daría 16,67 × 3 = 50,01.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Four_Descendants_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Four_Descendants_100_00:
  # Cuatro hijos con tope de 100,00 son 400,00 entre cuatro contribuyentes → 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Two_With_Beca_85_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Two_With_Beca_85_00:
  # Importes por hijo 70,00 y 100,00 (suma 170,00), prorrateados entre dos → 85,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $30.00 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $85.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Three_Fraction_Sum_66_66:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Three_Fraction_Sum_66_66:
  # Importes por hijo 99,99 y 100,00 (suma 199,99), ÷ 3 = 66,6633… → 66,66 (una sola conversión).
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.01 };
       Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.school_materials_deduction = $66.66
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Sharing_Half_Cent_Half_Up_0_01:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Sharing_Half_Cent_Half_Up_0_01:
  # Fracción de céntimo exacta: 0,01 ÷ 2 = 0,005, y el redondeo al céntimo más próximo con la
  # mitad al alza (ADR 003 §3.d.4) da 0,01.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $0.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.school_materials_deduction = $0.01
```

### 3.9 `negative_money` — importes fuera de dominio

El artículo no admite gastos ni bases negativas, pero una entrada fuera de dominio
no puede producir una deducción negativa (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Negative_Expense_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Negative_Expense_0_00:
  # Gasto negativo literal −100,00: min(−100,00; tope 100,00) = −100,00 y el sumando se acota
  # en $0 → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: -$100.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Negative_Expense_One_Cent_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Negative_Expense_One_Cent_0_00:
  # Gasto −0,01: el sumando es −0,01 y el suelo lo lleva a $0 → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: -$0.01 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Negative_General_Base_50_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Negative_General_Base_50_00:
  # Base general negativa con base del ahorro 0,00: s = −1.000,00 no supera 26.000 y cae en el
  # tramo de 50,00; una base negativa no quita derecho → gasto 300,00 acotado a 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $300.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Negative_Both_Bases_50_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Negative_Both_Bases_50_00:
  # Las dos bases negativas: s = −10.000,00, tramo de 50,00, gasto 300,00 → 50,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $300.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Negative_Base_Joint_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Negative_Base_Joint_100_00:
  # Conjunta con base general de −1,00: s = −1,00 cae en «Hasta 12 000,00» → tope 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $1,000.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals -$1.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

### 3.10 `empty_and_singleton_list` — los dos extremos del recorrido

El contrato recibe una lista de hijos y el recorrido tiene que funcionar con cero y con
un elemento.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Empty_List_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Empty_List_0_00:
  # Lista vacía: no hay descendiente que origine la deducción y la suma es la suma vacía → 0,00
  # aunque la base de 0,00 esté holgadamente dentro del límite.
  definition result.school_expenses equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Empty_List_Above_Income_Limit_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Empty_List_Above_Income_Limit_0_00:
  # Lista vacía y base por encima del límite del art. 14 ter.2 → 0,00 por las dos vías.
  definition result.school_expenses equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Singleton_List_At_Cap_100_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Singleton_List_At_Cap_100_00:
  # Lista de un solo elemento en el tope exacto: el recorrido de un elemento da 100,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $100.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS11_Singleton_List_Zero_Expense_0_00:
  output result scope Asturias_school_materials_deduction.AsturiasSchoolMaterialsDeduction

scope Test_Oracle_Asturias_W2AS11_Singleton_List_Zero_Expense_0_00:
  # Lista de un solo elemento con gasto $0,00: sumando 0,00 → 0,00.
  definition result.school_expenses equals
      [Asturias_school_materials_deduction.AsturiasSchoolExpense { -- deductible_expense: $0.00 -- scholarships_for_same_expense: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.school_materials_deduction = $0.00
```

## 4. Cobertura de las clases de entrada del ticket

| Clase | Dónde |
| :--- | :--- |
| `negative_money` | §3.9: gasto `-$100.00` y `-$0.01`, base general `-$1,000.00`, las dos bases negativas y base conjunta de `-$1.00` |
| `zero_divisor` | §3.8: `taxpayers_sharing_deduction` a `0` (con y sin derecho) y a `-2`, con el divisor blindado a 1 |
| `empty_and_singleton_list` | §3.10: lista vacía (con y sin derecho por base) y listas de un solo elemento |

`boundary_dates` no aplica a este ticket: el art. 14 ter no computa ningún plazo ni edad, y la
única referencia temporal es «a fecha de devengo», que llega resuelta en `large_family_title`.

Total: **92 escenarios** `#[test]` independientes.

