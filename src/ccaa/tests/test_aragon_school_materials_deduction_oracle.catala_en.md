> Using Aragon_school_materials_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AR-08 Deducción por adquisición de libros de texto y material escolar (Aragón, art. 110-11)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (`BOA-d-2005-90006`, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), **artículo 110-11** (líneas 362-411) y, por remisión
del art. 110-11 y para el incremento del 20 por 100, el **artículo 160-2.6** (líneas 1833-1876).
La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/aragon.json`, con huella
`e9b741e753c2fedf98be5d6886e757ab0886b6801147813cb85739dbd4918cef`.

## 0. Texto del artículo (cita literal)

**Artículo 110-11. Deducción de la cuota íntegra autonómica por adquisición de libros de texto y material escolar.**

1\. Los contribuyentes podrán deducirse las cantidades destinadas a la adquisición de libros de texto para sus descendientes, que hayan sido editados para Educación Primaria y Educación Secundaria Obligatoria, así como las cantidades destinadas a la adquisición de "material escolar" para dichos niveles educativos.

A estos efectos, se entenderá por material escolar el conjunto de medios y recursos que facilitan la enseñanza y el aprendizaje, destinados a ser utilizados por los alumnos para el desarrollo y aplicación de los contenidos determinados por el currículo de las enseñanzas de régimen general establecidas por la normativa académica vigente, así como la equipación y complementos que la Dirección y/o el Consejo Escolar del centro educativo haya aprobado para la etapa educativa de referencia.

2\. La deducción se aplicará con los siguientes límites:

2.1 En las declaraciones conjuntas, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación podrán deducirse hasta las siguientes cuantías:

a) En el supuesto de contribuyentes que no tengan la condición legal de "familia numerosa":

Hasta 12.000 euros: 100 euros por descendiente.

Entre 12.000,01 y 20.000,00 euros: 50 euros por descendiente.

Entre 20.000,01 y 25.000,00 euros: 37,50 euros por descendiente

b) En el supuesto de contribuyentes que tengan la condición legal de "familia numerosa", por cada descendiente: una cuantía fija de 150 euros.

2.2 En las declaraciones individuales, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

a) En el supuesto de contribuyentes que no tengan la condición legal de "familia numerosa":

Hasta 6.500 euros: 50 euros por descendiente.

Entre 6.500,01 y 10.000,00 euros: 37,50 euros por descendiente.

Entre 10.000,01 y 12.500,00 euros: 25 euros por descendiente.

b) En el supuesto de contribuyentes que tengan la condición legal de "familia numerosa", por cada descendiente: una cuantía fija de 75 euros.

3\. La deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas percibidas, en el período impositivo de que se trate, de la Administración de la Comunidad Autónoma de Aragón o de cualquier otra Administración pública que cubran la totalidad o parte de los gastos por adquisición de los libros de texto y material escolar señalados en el apartado 1.

4\. Para la aplicación de la presente deducción, solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

5\. Asimismo, para la aplicación de la deducción se exigirá, según los casos:

a) Con carácter general, que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro, no supere la cuantía de 25.000 euros en tributación conjunta y de 12.500 euros en tributación individual.

b) En el supuesto de contribuyentes que tengan la condición legal de "familia numerosa", que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro, no supere la cuantía de 40.000 euros en tributación conjunta y de 30.000 euros en tributación individual.

**Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.**

6\. Deducción de la cuota íntegra autonómica del impuesto por adquisición de libros de texto y material escolar.

6.1 La deducción prevista en el punto 2.1 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6.2 La deducción prevista en el punto 2.2 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 004)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «podrán deducirse hasta las siguientes cuantías» (art. 110-11.2.1 y 2.2) | el importe por descendiente es `min(gasto, tope del tramo)`; la deducción es el 100 % del gasto y el tope es lo único que la acota | lectura literal + nota de la spec congelada («la deducción es el 100 % del gasto») |
| «Hasta U» en cabecera de tramo (12.000, 6.500) | `s <= U`: el valor exacto pertenece al tramo que abre | ADR 003 §1.1 y §1.2 |
| «Entre X,01 e Y,00» (12.000,01–20.000,00, etc.) | `s >= X.01 and s <= Y.00`: los dos extremos escritos son del tramo, y el límite es del tramo inferior | ADR 003 §1.2 |
| «no supere la cuantía de 25.000 … y de 12.500» (art. 110-11.5.a) | acceso = `s <= 25.000` (conjunta) o `s <= 12.500` (individual); el valor exacto **sí** accede | ADR 003 §1.1, fila «no supere U» |
| «no supere … 40.000 … y … 30.000» para familia numerosa (art. 110-11.5.b) | acceso = `s <= 40.000` (conjunta) o `s <= 30.000` (individual) | ADR 003 §1.1 |
| «por cada descendiente: una cuantía fija de 150 euros» (art. 110-11.2.1.b) | el tramo no se aplica a la familia numerosa: el tope es fijo e independiente de la base | lectura literal del apartado 2.1.b) |
| «deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas» (art. 110-11.3) | primero el tope y después la beca: `max(0, min(gasto_i, tope) − beca_i)`, sumando a sumando | lectura literal («la deducción resultante … deberá minorarse») |
| «los límites máximos … se aplican individualmente para cada uno de ellos» (Manual AEAT, recogido en la spec) | el tope no es del agregado: `Σ_i min(gasto_i, tope)` | ADR 004 §8 |
| toda deducción en cuota | el importe nunca es negativo: cada sumando se acota en `$0` y el total también | ADR 003 §4.1 |
| «se incrementará un 20 por 100» (art. 160-2.6) | se incrementa el **tope** del tramo, compuesto en `decimal` y convertido a `money` una sola vez: 100→120, 50→60, 37,50→45, 150→180, 25→30, 75→90 | lectura literal del art. 160-2.6 con el art. 110-11.1 (no puede deducirse más que lo gastado) y cuantías del Manual recogidas en la spec congelada |
| la suma de las dos bases (arts. 110-11.2 y 110-11.5) | `s = general_tax_base + savings_tax_base`, con el signo que traigan (una base negativa no quita derecho) | ADR 003 §4.1 |

Dos precisiones de la spec congelada que **no** se prueban aquí porque no llegan al scope (ADR 003
§4.2 y §4.4):

- **Art. 110-11.1 y 110-11.5.c)** (qué es material escolar, qué ediciones de libros valen y la
  acreditación con factura) son calificaciones del gasto: el llamador entrega el importe que ya da
  derecho a la deducción en `deductible_expense`.
- **Art. 110-11.4 y 110-11.6** (solo descendientes con derecho al mínimo por descendientes del
  art. 58 LIRPF, y la atribución al ascendiente que pagó o, en el consorcio conyugal aragonés, por
  partes iguales a los dos cónyuges) son precondiciones del llamador: la lista llega depurada y con
  el gasto ya atribuido a este declarante. Sin campo de reparto no hay divisor que probar en el
  scope (ver la duda abierta en el cierre JSON).

### 1.1 La interfaz congelada y los tramos

Las entradas son `descendants` (lista de `AragonSchoolMaterialsExpense`, cada uno con
`deductible_expense` y `public_scholarship_for_same_expenses`), `general_tax_base`,
`savings_tax_base`, `filing_mode`, `large_family_title` y `differentiated_taxation_regime`; la
salida es `school_materials_deduction`. La tabla de topes por descendiente que se deduce del art.
110-11.2 y del art. 160-2.6, con `s = general_tax_base + savings_tax_base`, es esta:

| Modalidad | Familia numerosa | `s` | Tope (régimen general) | Tope (fiscalidad diferenciada) |
| :--- | :--- | :--- | ---: | ---: |
| Conjunta | no | `s <= 12.000,00` | $100.00 | $120.00 |
| Conjunta | no | 12.000,01 – 20.000,00 | $50.00 | $60.00 |
| Conjunta | no | 20.000,01 – 25.000,00 | $37.50 | $45.00 |
| Conjunta | sí | `s <= 40.000,00` (sin tramos) | $150.00 | $180.00 |
| Individual | no | `s <= 6.500,00` | $50.00 | $60.00 |
| Individual | no | 6.500,01 – 10.000,00 | $37.50 | $45.00 |
| Individual | no | 10.000,01 – 12.500,00 | $25.00 | $30.00 |
| Individual | sí | `s <= 30.000,00` (sin tramos) | $75.00 | $90.00 |
| cualquiera | no | fuera del último tramo | sin acceso → $0.00 | sin acceso → $0.00 |

El art. 160-2.6 solo incrementa los topes: **no** toca los límites de acceso del art. 110-11.5, que
siguen siendo 25.000 / 12.500 (general) y 40.000 / 30.000 (familia numerosa). Los dos casos
`Diff_Does_Not_Raise_Access_*` lo aíslan.

### 1.2 La cadena de excepciones de este artículo

El artículo **no contiene ningún `label`** que hacer prevalecer: sus supuestos son excluyentes por
construcción y no hay dos reglas que puedan concurrir sobre el mismo hecho. La letra a) del apartado
2.1 habla «en el supuesto de contribuyentes que no tengan la condición legal de familia numerosa» y
la letra b) de quienes la tengan, de modo que la condición de familia numerosa reparte los supuestos
sin solaparlos (la familia numerosa no tiene tramos: casos `LF_*`); y el límite de acceso del
apartado 5 es una puerta previa, no una excepción que compita con el importe. Por eso este fichero
prueba la partición con casos que caen a los dos lados de cada frontera (misma base, `large_family_title`
verdadero y falso) en lugar de una cadena de `exception`. No se ha necesitado ninguna `label` ni
ninguna condición negativa artificial (`AGENTS.md` §1.2).

### 1.3 La escala autonómica y la columna «cuota íntegra»

Este artículo no trae escala de gravamen ni cuadro de cuota íntegra: la deducción se resta de una
cuota que calcula otro módulo (`Aragon_tax_liability`), y los únicos «tramos» del precepto son los
tres escalones de la **base imponible** de cada modalidad, que sí se prueban en sus dos extremos
(ADR 003 §1.2: el límite pertenece al tramo inferior del cuadro, que es el que se cierra con «hasta
U»). No hay, por tanto, columna «cuota íntegra» del BOE que contrastar en este ticket.

## 2. Las cuentas a mano

La deducción del scope es, para cada declarante, con `s = general_tax_base + savings_tax_base`:

```
                     ⎧ $0.00                                    si s no supera el límite de acceso
                     ⎪                                          del art. 110-11.5 (según modalidad y
                     ⎪                                          familia numerosa)
  deducción =        ⎨
                     ⎪ Σ_i  max( $0.00 , min(gasto_i, tope) − beca_i )
                     ⎩                                          con acceso
```

`tope` es el de la tabla de §1.1 (el del tramo de `s`, o el fijo de familia numerosa), se aplica
descendiente a descendiente (ADR 004 §8) y cada sumando se acota en `$0` antes de sumar (ADR 003
§4.1). No hay producto ni división sobre `money`: la única composición es el 20 por 100 del art.
160-2.6 sobre el tope, que en todos los tramos de este artículo da un importe exacto
(100 × 1,2 = 120; 50 × 1,2 = 60; 37,50 × 1,2 = 45; 150 × 1,2 = 180; 25 × 1,2 = 30; 75 × 1,2 = 90),
así que el redondeo único del ADR 003 §3.d no tiene céntimos que decidir aquí.

### 2.1 Fronteras de acceso (art. 110-11.5)

| Modalidad | Familia numerosa | Límite `u` | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | ---: | :--- | :--- | :--- |
| Individual | no | 12.500,00 | accede | accede | **no** accede |
| Conjunta | no | 25.000,00 | accede | accede | **no** accede |
| Individual | sí | 30.000,00 | accede | accede | **no** accede |
| Conjunta | sí | 40.000,00 | accede | accede | **no** accede |

### 2.2 Fronteras de los tramos (art. 110-11.2)

Conjunta, sin familia numerosa: 12.000,00 es del tramo de 100; 12.000,01 abre el de 50; 20.000,00 es
del tramo de 50; 20.000,01 abre el de 37,50. Individual, sin familia numerosa: 6.500,00 es del tramo
de 50; 6.500,01 abre el de 37,50; 10.000,00 es del tramo de 37,50; 10.000,01 abre el de 25.

En **cada** uno de esos topes se prueba además el corte del tope sobre el gasto: el gasto igual al
tope, un céntimo por debajo y un céntimo por encima. El céntimo por encima es el que el tope recorta;
el céntimo por debajo es el que el tope no toca.

### 2.3 La beca se resta después del tope (art. 110-11.3)

«La deducción resultante de la aplicación de los apartados anteriores deberá minorarse» significa
que primero se aplica el tope y después se resta la beca, no al revés. Los dos órdenes solo discrepan
cuando el gasto supera el tope y la beca es mayor que el exceso:

| Caso | Tope | Gasto | Beca | Tope → beca (la ley) | Beca → gasto (lectura descartada) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Joint_Beca_Over_Excess` | 100,00 | 1.000,00 | 30,00 | 100 − 30 = **70,00** | min(970, 100) = 100,00 |
| `Ind_Beca_Reduces` | 50,00 | 300,00 | 10,00 | 50 − 10 = **40,00** | min(290, 50) = 50,00 |

Y la beca es de cada descendiente: la beca de uno no consume el tope del hermano
(`Beca_Per_Descendant`).

## 3. Casos

Todos los escenarios fijan las seis entradas del contrato congelado y aseveran la salida
`school_materials_deduction`. Las listas se escriben con el nombre completo de la estructura
(`Aragon_school_materials_deduction.AragonSchoolMaterialsExpense`) y con sus dos campos siempre
presentes, aunque valgan cero.

### 3.1 Art. 110-11.5.a) — frontera de 12.500,00 € en tributación individual

El gasto es siempre 1.000,00 euros —muy por encima del tope de cualquier tramo— para que lo que se
mida sea la puerta y el tramo, no el tope.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_Below_12500_00_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_Below_12500_00_25_00:
  # u − 0,01 del límite individual general: 12.499,99 «no supera» 12.500 → acceso (art. 110-11.5.a).
  # Tramo individual de 10.000,01 a 12.500,00 → tope 25,00. Gasto 1.000,00 > 25,00 → 25,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_At_12500_00_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_At_12500_00_25_00:
  # u del límite individual general: «no supere la cuantía de 12.500 euros» incluye el valor exacto
  # (ADR 003 §1.1). Tramo 10.000,01–12.500,00 → tope 25,00 → 25,00 y no 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_Above_12500_01_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_Above_12500_01_0_00:
  # u + 0,01 del límite individual general: 12.500,01 sí supera 12.500 y el art. 110-11.5.a) deja
  # sin derecho. La deducción es 0,00 aunque el gasto dé 25,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_Split_Bases_At_12500_00_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_Split_Bases_At_12500_00_25_00:
  # El límite se mide sobre la suma: 6.250,00 + 6.250,00 = 12.500,00 = u → acceso (art. 110-11.2.2
  # y 110-11.5.a: «la cantidad resultante de la suma de la base imponible general y la del ahorro»).
  # Tramo de 25,00 → 25,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,250.00
  definition result.savings_tax_base equals $6,250.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_Split_Bases_Above_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_Split_Bases_Above_0_00:
  # Suma 6.250,00 + 6.250,01 = 12.500,01: cada base por separado está muy por debajo de 12.500,
  # pero la suma lo supera un céntimo → 0,00 (art. 110-11.5.a).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,250.00
  definition result.savings_tax_base equals $6,250.01
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_Savings_Only_At_12500_00_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_Savings_Only_At_12500_00_25_00:
  # Suma con la base del ahorro sola: 0,00 + 12.500,00 = 12.500,00 = u → acceso → tope 25,00.
  # Una implementación que mirase solo la base general daría acceso aquí y también en el caso
  # 12.499,99 + 0,02, donde la respuesta es 0,00; el caso siguiente lo separa.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $12,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Access_Last_Cent_From_Savings_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Access_Last_Cent_From_Savings_0_00:
  # Último céntimo que rompe el límite: 12.499,99 + 0,02 = 12.500,01 → sin derecho → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_With_Joint_Threshold_25000_00_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_With_Joint_Threshold_25000_00_0_00:
  # 25.000,00 es el límite de la tributación conjunta y aquí la modalidad es individual: la base
  # supera 12.500 y no hay derecho → 0,00. Separa los dos límites del art. 110-11.5.a).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

### 3.2 Art. 110-11.5.a) — frontera de 25.000,00 € en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Access_Below_24999_99_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Access_Below_24999_99_37_50:
  # u − 0,01 del límite conjunto general: 24.999,99 accede; tramo conjunto 20.000,01–25.000,00 →
  # tope 37,50. Gasto 1.000,00 > 37,50 → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Access_At_25000_00_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Access_At_25000_00_37_50:
  # u del límite conjunto general: 25.000,00 exactos acceden («no supere»), y el último tramo del
  # apartado 2.1.a) cierra en 25.000,00 con 37,50 → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Access_Above_25000_01_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Access_Above_25000_01_0_00:
  # u + 0,01 del límite conjunto general: 25.000,01 no accede → 0,00 (art. 110-11.5.a).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Access_Split_Bases_At_25000_00_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Access_Split_Bases_At_25000_00_37_50:
  # La suma manda: 12.500,00 + 12.500,00 = 25.000,00 = u → acceso; tramo de 37,50 → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Access_Split_Bases_Above_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Access_Split_Bases_Above_0_00:
  # 12.500,00 + 12.500,01 = 25.000,01: cada base está en el límite individual y no en el conjunto,
  # pero la suma supera el límite conjunto → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.01
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_At_Individual_Threshold_12500_00_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_At_Individual_Threshold_12500_00_50_00:
  # 12.500,00 en conjunta: el límite individual no aplica aquí y la base cae en el tramo conjunto
  # 12.000,01–20.000,00, que da 50,00 → 50,00. Con los límites cruzados saldría 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

### 3.3 Art. 110-11.5.b) — frontera de 30.000,00 € en tributación individual con familia numerosa

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Access_Below_29999_99_75_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Access_Below_29999_99_75_00:
  # u − 0,01 del límite individual de familia numerosa: accede; art. 110-11.2.2.b) → cuantía fija
  # de 75,00 por descendiente, sin tramos. Gasto 1.000,00 > 75,00 → 75,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Access_At_30000_00_75_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Access_At_30000_00_75_00:
  # u del límite individual de familia numerosa: 30.000,00 exactos acceden → 75,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Access_Above_30000_01_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Access_Above_30000_01_0_00:
  # u + 0,01: 30.000,01 supera el límite del art. 110-11.5.b) → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Above_General_Limit_20000_00_75_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Above_General_Limit_20000_00_75_00:
  # 20.000,00 con familia numerosa en individual: por encima del límite general (12.500,00) pero
  # dentro del límite de la letra b) del apartado 5. El tope es la cuantía fija de 75,00, no el
  # 37,50 del tramo de 10.000,01–12.500,00 ni el 0,00 de la declaración general: 75,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Tramo_Does_Not_Apply_10000_00_75_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Tramo_Does_Not_Apply_10000_00_75_00:
  # 10.000,00 con familia numerosa en individual: el tramo del 2.2.a) daría 37,50, pero la letra
  # b) del 2.2 fija «una cuantía fija de 75 euros por cada descendiente» → 75,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

### 3.4 Art. 110-11.5.b) — frontera de 40.000,00 € en tributación conjunta con familia numerosa

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Access_Below_39999_99_150_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Access_Below_39999_99_150_00:
  # u − 0,01 del límite conjunto de familia numerosa: accede; art. 110-11.2.1.b) → 150,00 fijos.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Access_At_40000_00_150_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Access_At_40000_00_150_00:
  # u del límite conjunto de familia numerosa: 40.000,00 exactos acceden → 150,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Access_Above_40000_01_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Access_Above_40000_01_0_00:
  # u + 0,01: 40.000,01 supera el límite → 0,00 (art. 110-11.5.b).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Above_General_Limit_25000_01_150_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Above_General_Limit_25000_01_150_00:
  # 25.000,01 en conjunta con familia numerosa: el límite general está superado un céntimo, pero
  # el del art. 110-11.5.b) es 40.000,00 → acceso y cuantía fija de 150,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Tramo_Does_Not_Apply_12000_01_150_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Tramo_Does_Not_Apply_12000_01_150_00:
  # 12.000,01 en conjunta con familia numerosa: el tramo del 2.1.a) daría 50,00, pero la letra b)
  # del 2.1 da 150,00 fijos → 150,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

### 3.5 Art. 110-11.2.1.a) — tramos de la declaración conjunta sin familia numerosa

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Tramo1_Below_11999_99_100_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Tramo1_Below_11999_99_100_00:
  # u − 0,01 de la frontera de 12.000: 11.999,99 está en «Hasta 12.000 euros: 100 euros por
  # descendiente» → 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Tramo1_At_12000_00_100_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Tramo1_At_12000_00_100_00:
  # u de la frontera de 12.000: «Hasta 12.000 euros» incluye el valor exacto (ADR 003 §1.1 y
  # §1.2) → 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Tramo2_Above_12000_01_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Tramo2_Above_12000_01_50_00:
  # u + 0,01 de la frontera de 12.000: 12.000,01 abre «Entre 12.000,01 y 20.000,00 euros: 50
  # euros por descendiente» → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Tramo2_Below_19999_99_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Tramo2_Below_19999_99_50_00:
  # u − 0,01 de la frontera de 20.000: 19.999,99 sigue en el tramo de 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Tramo2_At_20000_00_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Tramo2_At_20000_00_50_00:
  # u de la frontera de 20.000: el tramo escrito «Entre 12.000,01 y 20.000,00» incluye el extremo
  # superior (el límite es del tramo inferior, ADR 003 §1.2) → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Tramo3_Above_20000_01_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Tramo3_Above_20000_01_37_50:
  # u + 0,01 de la frontera de 20.000: 20.000,01 abre «Entre 20.000,01 y 25.000,00 euros: 37,50
  # euros por descendiente» → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

### 3.6 Art. 110-11.2.2.a) — tramos de la declaración individual sin familia numerosa

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Tramo1_Below_6499_99_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Tramo1_Below_6499_99_50_00:
  # u − 0,01 de la frontera de 6.500: «Hasta 6.500 euros: 50 euros por descendiente» → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Tramo1_At_6500_00_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Tramo1_At_6500_00_50_00:
  # u de la frontera de 6.500: «Hasta 6.500 euros» incluye el valor exacto → 50,00 (el tramo del
  # 37,50 empieza en 6.500,01).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Tramo2_Above_6500_01_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Tramo2_Above_6500_01_37_50:
  # u + 0,01 de la frontera de 6.500: 6.500,01 abre «Entre 6.500,01 y 10.000,00 euros: 37,50 euros
  # por descendiente» → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Tramo2_Below_9999_99_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Tramo2_Below_9999_99_37_50:
  # u − 0,01 de la frontera de 10.000: 9.999,99 sigue en el tramo de 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Tramo2_At_10000_00_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Tramo2_At_10000_00_37_50:
  # u de la frontera de 10.000: «Entre 6.500,01 y 10.000,00 euros» incluye el extremo superior
  # → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Tramo3_Above_10000_01_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Tramo3_Above_10000_01_25_00:
  # u + 0,01 de la frontera de 10.000: 10.000,01 abre «Entre 10.000,01 y 12.500,00 euros: 25 euros
  # por descendiente» → 25,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

### 3.7 El tope se aplica al gasto, descendiente a descendiente (art. 110-11.2 y Manual AEAT)

Cada tope se prueba en el gasto igual al tope, un céntimo por debajo y un céntimo por encima.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_100_Below_99_99_99_99:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_100_Below_99_99_99_99:
  # Tope 100,00 (conjunta, «hasta 12.000»), gasto 99,99: el tope no toca nada → 99,99.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $99.99 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_100_At_100_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_100_At_100_00:
  # Tope 100,00, gasto 100,00 exactos: la deducción es el 100 % del gasto y el tope no recorta
  # («podrán deducirse hasta 100 euros por descendiente») → 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_100_Above_100_01_100_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_100_Above_100_01_100_00:
  # Tope 100,00, gasto 100,01: el céntimo de más queda fuera → 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $100.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_50_At_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_50_At_50_00:
  # Tope 50,00 (conjunta, 12.000,01–20.000,00), gasto 50,00 → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $50.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_50_Above_50_01_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_50_Above_50_01_50_00:
  # Tope 50,00, gasto 50,01 → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $50.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_37_50_At_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_37_50_At_37_50:
  # Tope 37,50 (conjunta, 20.000,01–25.000,00), gasto 37,50 → 37,50. Es el único tope con
  # céntimos en el régimen general: el corte cae en el medio euro del tope.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $37.50 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Cap_37_50_Above_37_51_37_50:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Cap_37_50_Above_37_51_37_50:
  # Tope 37,50, gasto 37,51 → 37,50.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $37.51 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $24,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Cap_50_Above_50_01_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Cap_50_Above_50_01_50_00:
  # Tope 50,00 (individual, hasta 6.500), gasto 50,01 → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $50.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Cap_25_At_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Cap_25_At_25_00:
  # Tope 25,00 (individual, 10.000,01–12.500,00), gasto 25,00 → 25,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $25.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Cap_25_Above_25_01_25_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Cap_25_Above_25_01_25_00:
  # Tope 25,00, gasto 25,01 → 25,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $25.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Cap_75_At_75_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Cap_75_At_75_00:
  # Familia numerosa individual, cuantía fija 75,00, gasto 75,00 → 75,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $75.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Ind_Cap_75_Above_75_01_75_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Ind_Cap_75_Above_75_01_75_00:
  # Familia numerosa individual, cuantía fija 75,00, gasto 75,01 → 75,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $75.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Cap_150_At_150_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Cap_150_At_150_00:
  # Familia numerosa conjunta, cuantía fija 150,00, gasto 150,00 → 150,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $150.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Cap_150_Above_150_01_150_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Cap_150_Above_150_01_150_00:
  # Familia numerosa conjunta, cuantía fija 150,00, gasto 150,01 → 150,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $150.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $150.00
```

### 3.8 Suelo en `$0` y gasto mínimo (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Expense_Zero_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Expense_Zero_0_00:
  # $0 del gasto: no hay cantidad destinada y la deducción es 0,00 (primer punto del suelo).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $0.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Expense_One_Cent_0_01:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Expense_One_Cent_0_01:
  # Segundo punto del suelo: un céntimo de gasto es el mínimo positivo y pasa entero → 0,01.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $0.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.01
```

### 3.9 El tope es por descendiente, no del agregado (Manual AEAT; ADR 004 §8)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Two_Descendants_Sum_Of_Caps_200_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Two_Descendants_Sum_Of_Caps_200_00:
  # Conjunta en el tramo de 100,00. Dos descendientes con 1.000,00 cada uno:
  # 100,00 + 100,00 = 200,00. Con un tope único de la declaración saldría 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 };
       Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Two_Descendants_One_At_Cap_105_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Two_Descendants_One_At_Cap_105_00:
  # Conjunta en el tramo de 100,00. Descendiente A con 100,00 (tope exacto) y B con 5,00 (por
  # debajo del tope): 100,00 + 5,00 = 105,00. Con tope global saldría 100,00; con reparto del tope
  # entre hermanos, menos de 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_expenses: $0.00 };
       Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $5.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $105.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Three_Descendants_Sum_Of_Caps_300_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Three_Descendants_Sum_Of_Caps_300_00:
  # Tres descendientes con 500,00 cada uno en el tramo de 100,00: 3 × 100,00 = 300,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $500.00 -- public_scholarship_for_same_expenses: $0.00 };
       Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $500.00 -- public_scholarship_for_same_expenses: $0.00 };
       Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $500.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $300.00
```

### 3.10 Art. 110-11.3 — minoración por becas y ayudas

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Beca_Reduces_40_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Beca_Reduces_40_00:
  # Individual, tramo de 50,00. Gasto 300,00 → tope 50,00; beca 10,00:
  # 50,00 − 10,00 = 40,00. Restar la beca del gasto antes del tope daría 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $300.00 -- public_scholarship_for_same_expenses: $10.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $40.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Beca_At_Cap_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Beca_At_Cap_0_00:
  # Beca igual a la deducción resultante: 50,00 − 50,00 = 0,00 (la beca cubre todo el gasto).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $300.00 -- public_scholarship_for_same_expenses: $50.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Ind_Beca_Above_Cap_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Ind_Beca_Above_Cap_0_00:
  # Beca 50,01 sobre una deducción de 50,00: 50,00 − 50,01 = −0,01, que no tiene encaje legal
  # como deducción y se acota en 0,00 (ADR 003 §4.1).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $300.00 -- public_scholarship_for_same_expenses: $50.01 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Joint_Beca_Over_Excess_70_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Joint_Beca_Over_Excess_70_00:
  # Conjunta, tope 100,00, gasto 1.000,00, beca 30,00: el art. 110-11.3 manda minorar «la
  # deducción resultante», así que 100,00 − 30,00 = 70,00. La lectura beca-primero, que restaría
  # la beca del gasto, daría 100,00 (y solo se distingue aquí porque la beca, 30,00, es menor que
  # el exceso del gasto sobre el tope, 900,00).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $30.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Beca_Per_Descendant_100_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Beca_Per_Descendant_100_00:
  # «por cada descendiente»: la beca de A (150,00 sobre un tope de 100,00 → 100,00 − 150,00 < 0
  # → 0,00) no consume el tope de B (200,00 → 100,00). Total 0,00 + 100,00 = 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $200.00 -- public_scholarship_for_same_expenses: $150.00 };
       Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $200.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Beca_Exceeds_Expense_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Beca_Exceeds_Expense_0_00:
  # Gasto 30,00 (por debajo del tope de 50,00) y beca 80,00: 30,00 − 80,00 = −50,00 → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $30.00 -- public_scholarship_for_same_expenses: $80.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_LF_Joint_Beca_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_LF_Joint_Beca_50_00:
  # Familia numerosa conjunta, cuantía fija 150,00, gasto 500,00, beca 100,00: 150,00 − 100,00 =
  # 50,00. La minoración del apartado 3 se aplica también a la cuantía fija de la letra b).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $500.00 -- public_scholarship_for_same_expenses: $100.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

### 3.11 Art. 160-2.6 — incremento del 20 por 100 con fiscalidad diferenciada

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Joint_Tramo1_120_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Joint_Tramo1_120_00:
  # Conjunta, tramo de 100,00 incrementado: 100,00 × 1,20 = 120,00. Gasto 1.000,00 → 120,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Joint_Tramo2_60_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Joint_Tramo2_60_00:
  # Conjunta, tramo de 50,00 incrementado: 50,00 × 1,20 = 60,00 (s = 12.000,01).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Joint_Tramo3_45_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Joint_Tramo3_45_00:
  # Conjunta, tramo de 37,50 incrementado: 37,50 × 1,20 = 45,00 (s = 20.000,01).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Tramo1_60_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Tramo1_60_00:
  # Individual, tramo de 50,00 incrementado: 50,00 × 1,20 = 60,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Tramo2_45_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Tramo2_45_00:
  # Individual, tramo de 37,50 incrementado: 37,50 × 1,20 = 45,00 (s = 6.500,01).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Tramo3_30_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Tramo3_30_00:
  # Individual, tramo de 25,00 incrementado: 25,00 × 1,20 = 30,00 (s = 10.000,01).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_LF_Joint_180_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_LF_Joint_180_00:
  # Familia numerosa conjunta, cuantía fija 150,00 incrementada: 150,00 × 1,20 = 180,00. El
  # art. 160-2.6.1 alcanza a la letra b) del apartado 2.1, que es la que fija esa cuantía.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_LF_Ind_90_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_LF_Ind_90_00:
  # Familia numerosa individual, cuantía fija 75,00 incrementada: 75,00 × 1,20 = 90,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_LF_Joint_Beca_80_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_LF_Joint_Beca_80_00:
  # Familia numerosa conjunta diferenciada, cuantía fija 180,00, gasto 500,00, beca 100,00:
  # 180,00 − 100,00 = 80,00. El incremento del 20 por 100 se aplica al tope antes de la minoración.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $500.00 -- public_scholarship_for_same_expenses: $100.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Cap_60_At_60_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Cap_60_At_60_00:
  # Tope incrementado de 60,00, gasto 60,00 → 60,00 (el tope del régimen general, 50,00, ya no
  # recorta aquí).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $60.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Cap_60_Above_60_01_60_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Cap_60_Above_60_01_60_00:
  # Tope incrementado de 60,00, gasto 60,01 → 60,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $60.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Expense_Below_Cap_40_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Ind_Expense_Below_Cap_40_00:
  # Gasto 40,00 con tope incrementado de 60,00: la deducción es el 100 % del gasto porque el tope
  # no se alcanza → 40,00. Lo que el art. 160-2.6 incrementa es el límite del apartado 2.2, no la
  # deducción ya calculada; multiplicar la deducción daría 48,00 (duda abierta en el cierre JSON).
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $40.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $40.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Does_Not_Raise_Access_Ind_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Does_Not_Raise_Access_Ind_0_00:
  # El art. 160-2.6 incrementa los topes por descendiente, no los límites de acceso del art.
  # 110-11.5: con 12.500,01 en individual y fiscalidad diferenciada no hay deducción → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Diff_Does_Not_Raise_Access_Joint_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Diff_Does_Not_Raise_Access_Joint_0_00:
  # Igual en conjunta: 25.000,01 con fiscalidad diferenciada sigue sin acceso → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $1,000.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals true
  assertion result.school_materials_deduction = $0.00
```

### 3.12 `negative_money` — importes fuera de dominio

El art. 110-11 no admite gastos ni bases negativas, pero una entrada fuera de dominio no puede
producir una deducción negativa (ADR 003 §4.1: la deducción es una minoración y su importe nunca es
negativo).

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Negative_Expense_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Negative_Expense_0_00:
  # Gasto negativo literal −100,00: min(−100,00; tope 100,00) = −100,00 y el sumando se acota en
  # $0 → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: -$100.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Negative_Expense_One_Cent_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Negative_Expense_One_Cent_0_00:
  # Gasto −0,01: el sumando es −0,01 y el suelo lo lleva a $0 → 0,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: -$0.01 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Negative_General_Base_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Negative_General_Base_50_00:
  # Base imponible general negativa (−1.000,00) con base del ahorro 0,00: s = −1.000,00 cae en
  # «Hasta 6.500 euros: 50 euros por descendiente», y una base negativa no quita derecho
  # (ADR 003 §4.1). Gasto 300,00 → tope 50,00 → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $300.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Negative_Both_Bases_50_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Negative_Both_Bases_50_00:
  # Las dos bases negativas: s = −5.000,00 + (−5.000,00) = −10.000,00, que no supera 6.500 y cae
  # en el tramo de 50,00. Gasto 300,00 → 50,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $300.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $50.00
```

### 3.13 `empty_and_singleton_list` — los dos extremos del recorrido

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Empty_List_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Empty_List_0_00:
  # Lista vacía: no hay descendiente con gasto, así que la suma es la suma vacía → 0,00, aunque
  # el acceso al art. 110-11.5.a) se cumpla con s = 0,00.
  definition result.descendants equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Singleton_List_100_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Singleton_List_100_00:
  # Lista de un solo elemento en el tope exacto: el recorrido de un elemento da 100,00.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $100.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR08_Singleton_List_Zero_Expense_0_00:
  output result scope Aragon_school_materials_deduction.AragonSchoolMaterialsDeduction

scope Test_Oracle_Aragon_W2AR08_Singleton_List_Zero_Expense_0_00:
  # Lista de un solo elemento con gasto $0,00 y beca $0,00: sumando 0,00 → 0,00. Es el «$0» del
  # suelo dentro de una lista no vacía.
  definition result.descendants equals
      [Aragon_school_materials_deduction.AragonSchoolMaterialsExpense { -- deductible_expense: $0.00 -- public_scholarship_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.differentiated_taxation_regime equals false
  assertion result.school_materials_deduction = $0.00
```

## 4. Cobertura de las clases de entrada y de las fronteras

| Clase / umbral | Dónde se prueba |
| :--- | :--- |
| `negative_money` | §3.12: gasto `-$100.00` y `-$0.01`, bases `-$1,000.00` y `-$5,000.00` |
| `zero_divisor` | bases a `$0.00` en §3.1 (`Ind_Access_Savings_Only_At_12500_00_25_00`, `general_tax_base equals $0.00`) y en todos los casos del tope; el scope no tiene ningún campo divisor porque el reparto del art. 110-11.6 es del llamador |
| `empty_and_singleton_list` | §3.13: `descendants equals []` y tres listas de un solo elemento |
| `boundary_dates` | no declarada por el ticket y sin aplicación: el art. 110-11 no computa plazos ni edades |
| `$12,000.00` | §3.5: 11.999,99 / 12.000,00 / 12.000,01 |
| `$20,000.00` | §3.5: 19.999,99 / 20.000,00 / 20.000,01 |
| `$25,000.00` | §3.2: 24.999,99 / 25.000,00 / 25.000,01 (y §3.1 en individual) |
| `$6,500.00` | §3.6: 6.499,99 / 6.500,00 / 6.500,01 |
| `$10,000.00` | §3.6: 9.999,99 / 10.000,00 / 10.000,01 |
| `$12,500.00` | §3.1: 12.499,99 / 12.500,00 / 12.500,01 |
| `$30,000.00` | §3.3: 29.999,99 / 30.000,00 / 30.000,01 |
| `$40,000.00` | §3.4: 39.999,99 / 40.000,00 / 40.000,01 |
| topes 100 / 50 / 37,50 / 25 / 150 / 75 | §3.7, cada uno en el tope, un céntimo por debajo y uno por encima |
| topes diferenciados 120 / 60 / 45 / 30 / 180 / 90 | §3.11, con el tope de 60,00 en sus tres puntos |
| suelo `$0` en `$0` y `$0.01` | §3.8 y `Singleton_List_Zero_Expense_0_00` |
