> Using Aragon_support_classes_and_autonomy_training_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AR-12 Deducciones por clases de apoyo o refuerzo (art. 110-21) y por formación para la autonomía y la vida independiente (art. 110-22)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla,
el hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se
escala con el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículo 110-21 (líneas 540-581) y artículo 110-22
(líneas 582-623), añadidos por el art. 64.2 y el art. 64.12 de la Ley 17/2023, de 22 de diciembre.
La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/aragon.json`, con huella
`b24ded83d5dba4283f58865418716447d3f5214ed4095351b06d65c577c81013`:
`descendants content list of AragonDescendantTrainingExpense` (con `deductible_expense` y
`public_aid_for_same_expenses`), `general_tax_base`, `savings_tax_base`,
`filing_mode content Fiscal_types.FilingMode` y `large_family_title content boolean`, con salidas
`support_classes_deduction` y `autonomy_training_deduction`.

## 0. Texto de los dos artículos (cita literal)

### Artículo 110-21 — gastos en clases de apoyo o refuerzo

```text
###### Artículo 110-21. Deducción de la cuota íntegra autonómica por gastos en clases de apoyo o refuerzo.

1\. Los contribuyentes podrán deducirse las cantidades destinadas al pago de las clases de apoyo o refuerzo recibidas por sus descendientes, en horario extraescolar, de las materias objeto de enseñanza en Educación Infantil, Educación Básica Obligatoria y Formación Profesional Básica, desarrolladas o impartidas tanto en los propios centros educativos como en centros externos, sean públicos o privados, así como las cantidades abonadas a personas físicas, dadas de alta en el correspondiente epígrafe del Impuesto sobre Actividades Económicas (IAE), en contraprestación por las clases particulares impartidas sobre dichas materias.

2\. El importe de la deducción será el 25 % de las cantidades satisfechas con los siguientes límites y condiciones:

2.1 En las declaraciones conjuntas:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 40.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 25.000 euros:

b.1) Cuando la suma de bases imponibles no supere los 12.000 euros: hasta un máximo de 200 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 12.000,01 y 20.000,00 euros: hasta un máximo de 100 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 20.000,01 y 25.000,00 euros: hasta un máximo de 80 euros por descendiente

2.2 En las declaraciones individuales:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 30.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 12.500 euros:

b.1) Cuando la suma de bases imponibles no supere los 6.500 euros: hasta un máximo de 100 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 6.500,01 y 10.000,00 euros: hasta un máximo de 80 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 10.000,01 y 12.500,00 euros: hasta un máximo de 50 euros por descendiente.

3\. La deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada descendiente, en la cantidad correspondiente a las ayudas percibidas, en el período impositivo de que se trate, de la Administración de la Comunidad Autónoma de Aragón o de cualquier otra Administración pública que cubran la totalidad o parte de los gastos señalados en el apartado 1.

4\. Para la aplicación de la presente deducción, solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

5\. A los efectos de lo dispuesto en este artículo, el concepto de familia numerosa es el establecido por la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

6\. La deducción corresponderá a quien haya satisfecho las cantidades destinadas al pago de las clases de apoyo o refuerzo. No obstante, si se trata de matrimonios con el régimen económico del consorcio conyugal aragonés o análogo, las cantidades satisfechas se atribuirán a ambos cónyuges por partes iguales.

7\. La acreditación documental del gasto deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

> <small>Se añade por el art. 64.2 de la Ley 17/2023, de 22 de diciembre. [Ref. BOE-A-2024-903](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-903)</small>
```

### Artículo 110-22 — gastos en formación para la autonomía y la vida independiente

```text
###### Artículo 110-22. Deducción de la cuota íntegra autonómica por gastos en formación para la autonomía y la vida independiente de menores con discapacidad.

1\. Los contribuyentes podrán deducirse las cantidades destinadas al pago de actividades de formación dirigidas al fomento de la autonomía y de la vida independiente de los descendientes menores de edad con una discapacidad igual o superior al 65 por 100.

2\. El importe de la deducción será el 25 % de las cantidades satisfechas con los siguientes límites y condiciones:

2.1 En las declaraciones conjuntas:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 40.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 25.000 euros:

b.1) Cuando la suma de bases imponibles no supere los 12.000 euros: hasta un máximo de 200 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 12.000,01 y 20.000,00 euros: hasta un máximo de 100 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 20.000,01 y 25.000,00 euros: hasta un máximo de 80 euros por descendiente

2.2 En las declaraciones individuales:

a) En el supuesto de contribuyentes que formen parte de una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 30.000 euros: hasta un máximo de 300 euros por descendiente.

b) En el supuesto de contribuyentes no integrados en una “familia numerosa” y la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 12.500 euros:

b.1) Cuando la suma de bases imponibles no supere los 6.500 euros: hasta un máximo de 100 euros por descendiente.

b.2) Cuando la suma de bases imponibles se sitúe entre 6.500,01 y 10.000,00 euros: hasta un máximo de 80 euros por descendiente.

b.3) Cuando la suma de bases imponibles se sitúe entre 10.000,01 y 12.500,00 euros: hasta un máximo de 50 euros por descendiente.

3\. La deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada descendiente, en la cantidad correspondiente a las ayudas percibidas, en el período impositivo de que se trate, de la Administración de la Comunidad Autónoma de Aragón o de cualquier otra Administración pública que cubran la totalidad o parte de los gastos señalados en el apartado 1.

4\. Para la aplicación de la presente deducción, solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

5\. A los efectos de lo dispuesto en este artículo, el concepto de familia numerosa es el establecido por la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

6\. La deducción corresponderá a quien haya satisfecho las cantidades destinadas al pago de la formación. No obstante, si se trata de matrimonios con el régimen económico del consorcio conyugal aragonés o análogo, las cantidades satisfechas se atribuirán a ambos cónyuges por partes iguales.

7\. La acreditación documental del gasto deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

> <small>Se añade por el art. 64.12 de la Ley 17/2023, de 22 de diciembre. [Ref. BOE-A-2024-903](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-903)</small>
```

## 1. Convenciones con las que se fijan los valores esperados

1. **La deducción es una suma de importes por descendiente, no un importe sobre la suma.** El texto
   acota con un tope «**por descendiente**» en las ocho letras del apartado 2 de los dos artículos
   (300, 200, 100, 80 y 50 euros), y la estructura de entrada trae un gasto y una ayuda **por
   descendiente**. Cada sumando es, en consecuencia,

   `sumando_i = max($0.00, min(25 % × gasto_i, tope_del_tramo) − ayuda_i)`

   y la salida es `Σ sumandos`. La lectura agregada —`min(25 % × gasto_total, tope × n)`— no es la
   del texto y este fichero la descarta en los casos de §7, que enfrentan las tres lecturas
   posibles. Es la misma lectura que el ADR 004 §8 fijó para el art. 5.Veinticinco de Galicia
   (tope y beca por descendiente sobre una lista de descendientes) y la que declaran los
   `rounding_notes` del ticket: «El límite por descendiente se agota por descendiente y no de forma
   global».
2. **El 25 % se compone en `decimal` y se convierte a `money` una sola vez por sumando**
   (ADR 003 §3.c.1 y §3.d.1). El tope se aplica en `decimal`, antes de esa conversión, y la ayuda y
   el suelo en `$0` se aplican después, en `money` (`rounding_notes` del ticket). No hay ningún otro
   producto ni división encadenado, así que el redondeo es único.
3. **«no supere U» es `<= U`** (ADR 003 §1.1, fila «no supere / no exceda»): el valor exacto queda
   dentro. Por eso `$6,500.00`, `$12,000.00`, `$12,500.00`, `$20,000.00`, `$25,000.00`, `$30,000.00`
   y `$40,000.00` cumplen su umbral, y el céntimo siguiente no.
4. **«se sitúe entre X.XXX,01 y Y.YYY,00» es `> X.XXX` y `<= Y.YYY`** (ADR 003 §1.1 y §1.2, con la
   nota de que los umbrales con céntimos explícitos no necesitan operador especial: en `money` no
   existe ningún importe mayor que 12.000,00 y menor que 12.000,01). El límite pertenece al tramo
   inferior (§1.2.2 y §1.2.3): `$12,000.00` es del tramo b.1) y `$12,000.01` abre el b.2).
5. **La suma que fija el tramo es `general_tax_base + savings_tax_base`.** Los dos artículos dicen
   «la cantidad resultante de la suma de la base imponible general y de la base imponible del
   ahorro», y la metadata congelada expone las dos bases como entradas separadas y una `income_sum`
   interna. Los casos reparten la suma entre las dos entradas para que se vea que se suman las dos
   (§9, `SC_Negative_Savings_Base`).
6. **La ayuda minora la deducción ya acotada, no el gasto** (art. 110-21.3 y 110-22.3: «La
   deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada
   descendiente, en la cantidad correspondiente a las ayudas percibidas»). El caso
   `SC_Aid_Applies_After_Cap` discrimina las dos lecturas: con 10.000,00 de gasto, tope 100,00 y
   50,00 de ayuda, minorar la deducción da `$50.00` y minorar el gasto daría `$100.00`.
7. **Suelo en `$0.00` por sumando y en el total** (ADR 003 §4.1: toda deducción en cuota es una
   minoración y su importe nunca es negativo). Un gasto negativo o una ayuda mayor que el tope no
   restan de la cuota: llevan el sumando a `$0.00` y no arrastran al resto de la lista (§9).
8. **No hay prorrateo ni divisor en este ticket.** `zero_divisor_fields` está vacío en el backlog y
   ninguno de los dos artículos reparte el importe entre contribuyentes: el apartado 6 de los dos
   artículos atribuye el gasto a quien lo satisfizo (o por mitades en el consorcio conyugal
   aragonés) **antes** de llamar al scope, y la lista llega ya atribuida. La clase `zero_divisor` se
   documenta con las entradas que el chequeo de fronteras reconoce como divisor potencial —los
   campos `general_tax_base` y `savings_tax_base` a `$0.00`— y con el importe cero `$0.01`, que es
   el otro extremo del suelo (§3 y §9).
9. **No hay escala autonómica ni columna «cuota íntegra» en este ticket.** Los importes 12.000,
   20.000, 25.000, 6.500, 10.000, 12.500, 30.000 y 40.000 euros de los dos artículos **no son
   tramos de la escala de Aragón**: son tramos del límite por descendiente y umbrales de acceso a
   la deducción. La escala aragonesa y su columna «Cuota íntegra» son el ticket `W2-AR-01`
   (`Aragon_scale`, `test_aragon_scale_oracle.catala_en.md`), y aquí «la cuota íntegra autonómica»
   es solo el destino de la deducción. Por eso este fichero no tiene tramos de escala que probar.
10. **No hay cadena de excepciones.** La `catala-metadata` congelada no publica ningún `label` ni
    `exception`, y el texto no tiene supuestos que prevalezcan unos sobre otros: los tramos del
    apartado 2 son mutuamente excluyentes por importe y por modo de declaración, y el requisito de
    acceso es copulativo con el tramo. La prelación que el texto sí contiene se resuelve en el
    llamador y se documenta aquí sin test: el apartado 4 (solo los descendientes con derecho al
    mínimo por descendientes del art. 58 LIRPF), el apartado 6 (atribución del gasto) y el art.
    110-22.1 (menor de edad y discapacidad ≥ 65 %).
11. **Los umbrales de 18 años y del 65 % no son representables en el scope.** El comentario
    congelado de `autonomy_training_deduction` dice que «la lista llega ya depurada por el
    llamador», así que el módulo no re-filtra por edad ni por grado: `menor de edad` es
    `completed_age < 18` (ADR 003 §1.1, fila «menor de N años») y el 65 % es
    `Fiscal_types.DisabilityLevel.AtLeast65`, ambos comprobados en el llamador. Ningún caso de este
    fichero puede distinguirlos sin inventar un campo que la metadata no tiene, y por eso se
    declaran aquí como contrato y no como aserción.

## 2. Aritmética a mano

### 2.1 La fórmula y sus cuatro ramas

| Modo | Familia numerosa | Umbral de acceso | Tope por descendiente | Tramos de la suma |
| :--- | :--- | ---: | :--- | :--- |
| Conjunta | sí | `$40,000.00` | `$300.00` | único |
| Conjunta | no | `$25,000.00` | 200 / 100 / 80 | `≤ $12,000.00` / `12.000,01–20.000,00` / `20.000,01–25.000,00` |
| Individual | sí | `$30,000.00` | `$300.00` | único |
| Individual | no | `$12,500.00` | 100 / 80 / 50 | `≤ $6,500.00` / `6.500,01–10.000,00` / `10.000,01–12.500,00` |

Si la suma de bases supera el umbral de acceso de su rama, la deducción es `$0.00` aunque haya
gasto: es lo que prueban los casos `…_Over` de acceso y `SC_Ind_Access_20000_No_Right`. La rama de
familia numerosa **no** tiene sub-tramos: dentro de su umbral el tope es siempre `$300.00`
(`SC_Joint_LF_12000_Over_No_Subtramos`, `SC_Ind_LF_6500_Over_No_Subtramos`).

### 2.2 Fronteras de la suma de bases (los ocho umbrales, con `u − 0,01`, `u` y `u + 0,01`)

El gasto de cada caso de esta tabla es `$2,000.00`, cuyo 25 % (500,00) supera todos los topes: el
importe esperado **es** el tope del tramo, y así la frontera se lee directamente.

| Umbral | Rama | `u − 0,01` | `u` | `u + 0,01` |
| ---: | :--- | :--- | :--- | :--- |
| `$6,500.00` | individual, sin FN | 6.499,99 → tope `$100.00` | 6.500,00 → tope `$100.00` | 6.500,01 → tope `$80.00` |
| `$10,000.00` | individual, sin FN | 9.999,99 → tope `$80.00` | 10.000,00 → tope `$80.00` | 10.000,01 → tope `$50.00` |
| `$12,500.00` | individual, sin FN | 12.499,99 → tope `$50.00` | 12.500,00 → tope `$50.00` | 12.500,01 → **sin derecho**, `$0.00` |
| `$12,000.00` | conjunta, sin FN | 11.999,99 → tope `$200.00` | 12.000,00 → tope `$200.00` | 12.000,01 → tope `$100.00` |
| `$20,000.00` | conjunta, sin FN | 19.999,99 → tope `$100.00` | 20.000,00 → tope `$100.00` | 20.000,01 → tope `$80.00` |
| `$25,000.00` | conjunta, sin FN | 24.999,99 → tope `$80.00` | 25.000,00 → tope `$80.00` | 25.000,01 → **sin derecho**, `$0.00` |
| `$30,000.00` | individual, con FN | 29.999,99 → tope `$300.00` | 30.000,00 → tope `$300.00` | 30.000,01 → **sin derecho**, `$0.00` |
| `$40,000.00` | conjunta, con FN | 39.999,99 → tope `$300.00` | 40.000,00 → tope `$300.00` | 40.000,01 → **sin derecho**, `$0.00` |

La misma suma de `$20,000.00` da `$100.00` en conjunta (`SC_Joint_Tramo_20000_At`) y `$0.00` en
individual (`SC_Ind_Access_20000_No_Right`): el umbral de la conjunta no se extiende a la
individual. Y `$25,000.01` da `$0.00` sin familia numerosa (`SC_Joint_Access_25000_Over`) y
`$300.00` con ella (`SC_Joint_LF_25000_Over_Keeps_Top_300`).

### 2.3 El 25 % y el redondeo al céntimo (ADR 003 §3.d.1: se redondea, no se trunca)

| Gasto | `0,25 × gasto` | Esperado | Truncado (lo que NO es) |
| ---: | ---: | ---: | ---: |
| `$0.01` | 0,0025 | `$0.00` | `$0.00` |
| `$0.02` | 0,005 | `$0.01` (mitad al alza) | `$0.00` |
| `$0.10` | 0,025 | `$0.03` (mitad al alza) | `$0.02` |
| `$16.67` | 4,1675 | `$4.17` | `$4.16` |
| `$400.00` | 100,0000 | `$100.00` (coincide con el tope del tramo b.1) | `$100.00` |
| `$399.96` | 99,9900 | `$99.99` | `$99.99` |
| `$400.04` | 100,0100 | `$100.00` (el tope lo devuelve) | `$100.01` del producto, recortado a `$100.00` |

Los topes en euros enteros hacen que aplicar el tope antes o después del redondeo dé el mismo
importe, así que estos casos fijan el valor, no el orden de las dos operaciones.

### 2.4 Tope por descendiente frente a las lecturas agregadas

Con tope de `$100.00` (individual, tramo b.1) y estas listas:

| Lista de gastos | BOE: suma de sumandos | Tope único sobre la suma | `tope × n` sobre la suma |
| :--- | ---: | ---: | ---: |
| 2.000,00 + 2.000,00 | `$200.00` | `$100.00` | `$200.00` |
| 1.000,00 + 100,00 | `$125.00` (100,00 + 25,00) | `$100.00` | `$200.00` |
| 400,00 × 3 | `$300.00` | `$100.00` | `$300.00` |
| 400,00 (uno solo) | `$100.00` | `$100.00` | `$100.00` |

La segunda fila es la que separa las tres lecturas a la vez: solo la del BOE da `$125.00`.

### 2.5 Minoración por ayudas

Con tope de `$100.00` (individual, tramo b.1):

| Gasto | `min(25 %, tope)` | Ayuda | Sumando |
| ---: | ---: | ---: | ---: |
| `$2,000.00` | `$100.00` | `$30.00` | `$70.00` |
| `$2,000.00` | `$100.00` | `$100.00` | `$0.00` |
| `$2,000.00` | `$100.00` | `$150.00` | `$0.00` (suelo, no `-$50.00`) |
| `$10,000.00` | `$100.00` | `$50.00` | `$50.00` (la ayuda no reduce el gasto) |
| `$400.00` | `$100.00` | `$100.00` | `$0.00` |

## 3. Art. 110-21.2.2.b) — tramos y umbral de acceso en declaración individual

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Sum_Zero_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Sum_Zero_At:
  # Declaración individual, sin familia numerosa: suma de bases $0,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Sum_One_Cent:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Sum_One_Cent:
  # Declaración individual, sin familia numerosa: suma de bases $0,01 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_6500_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_6500_Under:
  # Declaración individual, sin familia numerosa: suma de bases $6.499,99 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $499.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_6500_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_6500_At:
  # Declaración individual, sin familia numerosa: suma de bases $6.500,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_6500_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_6500_Over:
  # Declaración individual, sin familia numerosa: suma de bases $6.500,01 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.01
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_10000_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_10000_Under:
  # Declaración individual, sin familia numerosa: suma de bases $9.999,99 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $1,999.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_10000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_10000_At:
  # Declaración individual, sin familia numerosa: suma de bases $10.000,00 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_10000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_10000_Over:
  # Declaración individual, sin familia numerosa: suma de bases $10.000,01 y tope de $50,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.01
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_12500_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_12500_Under:
  # Declaración individual, sin familia numerosa: suma de bases $12.499,99 y tope de $50,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,499.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_12500_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_12500_At:
  # Declaración individual, sin familia numerosa: suma de bases $12.500,00 y tope de $50,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_12500_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Tramo_12500_Over:
  # Declaración individual, sin familia numerosa: la suma de bases $12.500,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Access_20000_No_Right:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Access_20000_No_Right:
  # Declaración individual, sin familia numerosa: la suma de bases $20.000,00 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

## 4. Art. 110-21.2.1.b) — tramos y umbral de acceso en declaración conjunta

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_12000_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_12000_Under:
  # Declaración conjunta, sin familia numerosa: suma de bases $11.999,99 y tope de $200,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $200,00 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $3,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_12000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_12000_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $12.000,00 y tope de $200,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $200,00 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_12000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_12000_Over:
  # Declaración conjunta, sin familia numerosa: suma de bases $12.000,01 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.01
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_20000_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_20000_Under:
  # Declaración conjunta, sin familia numerosa: suma de bases $19.999,99 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_20000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_20000_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $20.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_20000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_20000_Over:
  # Declaración conjunta, sin familia numerosa: suma de bases $20.000,01 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $15,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_25000_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_25000_Under:
  # Declaración conjunta, sin familia numerosa: suma de bases $24.999,99 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_25000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Tramo_25000_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $25.000,00 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Access_25000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Access_25000_Over:
  # Declaración conjunta, sin familia numerosa: la suma de bases $25.000,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

## 5. Art. 110-21.2.1.a) y 2.2.a) — familia numerosa: tope único de `$300.00`

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_25000_Over_Keeps_Top_300:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_25000_Over_Keeps_Top_300:
  # Declaración conjunta, familia numerosa: suma de bases $25.000,01 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_12000_Over_No_Subtramos:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_12000_Over_No_Subtramos:
  # Declaración conjunta, familia numerosa: suma de bases $12.000,01 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.01
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_40000_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_40000_Under:
  # Declaración conjunta, familia numerosa: suma de bases $39.999,99 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_40000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_40000_At:
  # Declaración conjunta, familia numerosa: suma de bases $40.000,00 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_40000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_LF_40000_Over:
  # Declaración conjunta, familia numerosa: la suma de bases $40.000,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_12500_Over_Keeps_Top_300:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_12500_Over_Keeps_Top_300:
  # Declaración individual, familia numerosa: suma de bases $12.500,01 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_6500_Over_No_Subtramos:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_6500_Over_No_Subtramos:
  # Declaración individual, familia numerosa: suma de bases $6.500,01 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.01
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_30000_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_30000_Under:
  # Declaración individual, familia numerosa: suma de bases $29.999,99 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_30000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_30000_At:
  # Declaración individual, familia numerosa: suma de bases $30.000,00 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_30000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_LF_30000_Over:
  # Declaración individual, familia numerosa: la suma de bases $30.000,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.support_classes_deduction = $0.00
```

## 6. El 25 % (art. 110-21.2): productos exactos, tope y redondeo al céntimo

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Sum_Zero_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Sum_Zero_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $200,00 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Coef_At_Cap_100:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Coef_At_Cap_100:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $400,00 × 25 % = 100,0000 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Coef_Under_Cap_100:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Coef_Under_Cap_100:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $399,96 × 25 % = 99,9900 = $99,99
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $399.96 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Coef_Over_Cap_100:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Coef_Over_Cap_100:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $400,04 × 25 % = 100,0100 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.04 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Round_Tie_Ten_Cents:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Round_Tie_Ten_Cents:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $0,10 × 25 % = 0,0250 → redondeo $0,03 = $0,03
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $0.10 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Round_Two_Cents:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Round_Two_Cents:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $0,02 × 25 % = 0,0050 → redondeo $0,01 = $0,01
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $0.02 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Round_One_Cent:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Round_One_Cent:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $0,01 × 25 % = 0,0025 → redondeo $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $0.01 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Round_No_Truncation:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Round_No_Truncation:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $16,67 × 25 % = 4,1675 → redondeo $4,17 = $4,17
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $16.67 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $4.17
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Cap_200_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Cap_200_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $800,00 × 25 % = 200,0000 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $800.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Cap_200_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Cap_200_Under:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $799,96 × 25 % = 199,9900 = $199,99
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $799.96 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $199.99
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Joint_Cap_200_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Joint_Cap_200_Over:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $800,04 × 25 % = 200,0100 → tope $200,00 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $800.04 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Cap_50_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Cap_50_At:
  # Declaración individual, sin familia numerosa: suma de bases $12.000,00 y tope de $50,00 por descendiente.
  # Gasto $200,00 × 25 % = 50,0000 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $200.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Cap_50_Under:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Cap_50_Under:
  # Declaración individual, sin familia numerosa: suma de bases $12.000,00 y tope de $50,00 por descendiente.
  # Gasto $199,96 × 25 % = 49,9900 = $49,99
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $199.96 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $49.99
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Ind_Cap_50_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Ind_Cap_50_Over:
  # Declaración individual, sin familia numerosa: suma de bases $12.000,00 y tope de $50,00 por descendiente.
  # Gasto $200,04 × 25 % = 50,0100 → tope $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $200.04 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Singleton_Uncapped_Joint:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Singleton_Uncapped_Joint:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $1.000,00 × 25 % = 250,0000 → tope $200,00 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $1,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

## 7. El tope es por descendiente, no global (art. 110-21.2)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Two_Descendants_Both_Capped:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Two_Descendants_Both_Capped:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Descendiente 1: $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  # Descendiente 2: $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  # Total = $200,00.
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Three_Descendants_Each_At_Cap:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Three_Descendants_Each_At_Cap:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Descendiente 1: $400,00 × 25 % = 100,0000 = $100,00
  # Descendiente 2: $400,00 × 25 % = 100,0000 = $100,00
  # Descendiente 3: $400,00 × 25 % = 100,0000 = $100,00
  # Total = $300,00.
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $0.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $0.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Two_Descendants_One_Capped:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Two_Descendants_One_Capped:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Descendiente 1: $1.000,00 × 25 % = 250,0000 → tope $100,00 = $100,00
  # Descendiente 2: $100,00 × 25 % = 25,0000 = $25,00
  # Total = $125,00.
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $1,000.00 -- public_aid_for_same_expenses: $0.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $100.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Two_Descendants_Joint_Cap_200:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Two_Descendants_Joint_Cap_200:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Descendiente 1: $5.000,00 × 25 % = 1.250,0000 → tope $200,00 = $200,00
  # Descendiente 2: $20,00 × 25 % = 5,0000 = $5,00
  # Total = $205,00.
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $5,000.00 -- public_aid_for_same_expenses: $0.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $20.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $205.00
```

## 8. Art. 110-21.3 — minoración por ayudas, por cada descendiente

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Below_Reduced_Cap:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Below_Reduced_Cap:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 → menos ayuda $30,00 = $70,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $30.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Equal_To_Cap:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Equal_To_Cap:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 → menos ayuda $100,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $100.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Over_Cap_Floor_Zero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Over_Cap_Floor_Zero:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 → menos ayuda $150,00 = $0,00 → suelo $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $150.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Two_Descendants_One_Floored:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Two_Descendants_One_Floored:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Descendiente 1: $2.000,00 × 25 % = 500,0000 → tope $100,00 → menos ayuda $150,00 = $0,00 → suelo $0,00
  # Descendiente 2: $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  # Total = $100,00.
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $150.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Applies_After_Cap:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Applies_After_Cap:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $10.000,00 × 25 % = 2.500,0000 → tope $100,00 → menos ayuda $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $10,000.00 -- public_aid_for_same_expenses: $50.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Joint_Cap_200:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Joint_Cap_200:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $800,00 × 25 % = 200,0000 → menos ayuda $150,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $800.00 -- public_aid_for_same_expenses: $150.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Aid_Exact_Leaves_Zero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Aid_Exact_Leaves_Zero:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $400,00 × 25 % = 100,0000 → menos ayuda $100,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $100.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

## 9. Importes negativos, importes cero y listas vacías (clases de entrada)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Negative_Expense_Floor_Zero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Negative_Expense_Floor_Zero:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto -$500,00 × 25 % = -125,0000 = $0,00 → suelo $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: -$500.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Negative_General_Base:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Negative_General_Base:
  # Declaración individual, sin familia numerosa: suma de bases -$1.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Negative_Savings_Base:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Negative_Savings_Base:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Zero_Expense:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Zero_Expense:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $0,00 × 25 % = 0,0000 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $0.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Empty_List:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Empty_List:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Lista vacía: no hay descendiente con gasto atribuido, la suma sobre la lista
  # vacía es $0.00 y el suelo de ADR 003 §4.1 no cambia nada.
  definition result.descendants equals
      []
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_SC_Singleton_Zero_Expense:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonSupportClassesDeduction
scope Test_Oracle_Aragon_W2AR12_SC_Singleton_Zero_Expense:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $0,00 × 25 % = 0,0000 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $0.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.support_classes_deduction = $0.00
```

## 10. Art. 110-22 — formación para la autonomía y la vida independiente

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Sum_Zero_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Sum_Zero_At:
  # Declaración individual, sin familia numerosa: suma de bases $0,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_6500_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_6500_At:
  # Declaración individual, sin familia numerosa: suma de bases $6.500,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_6500_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_6500_Over:
  # Declaración individual, sin familia numerosa: suma de bases $6.500,01 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.01
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_10000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_10000_At:
  # Declaración individual, sin familia numerosa: suma de bases $10.000,00 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_10000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_10000_Over:
  # Declaración individual, sin familia numerosa: suma de bases $10.000,01 y tope de $50,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.01
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_12500_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Tramo_12500_At:
  # Declaración individual, sin familia numerosa: suma de bases $12.500,00 y tope de $50,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $50,00 = $50,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_Access_12500_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_Access_12500_Over:
  # Declaración individual, sin familia numerosa: la suma de bases $12.500,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_12000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_12000_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $12.000,00 y tope de $200,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $200,00 = $200,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_12000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_12000_Over:
  # Declaración conjunta, sin familia numerosa: suma de bases $12.000,01 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $8,000.01
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_20000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_20000_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $20.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_20000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_20000_Over:
  # Declaración conjunta, sin familia numerosa: suma de bases $20.000,01 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $15,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_25000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_Tramo_25000_At:
  # Declaración conjunta, sin familia numerosa: suma de bases $25.000,00 y tope de $80,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $80,00 = $80,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_Access_25000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_Access_25000_Over:
  # Declaración conjunta, sin familia numerosa: la suma de bases $25.000,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_LF_25000_Over_Keeps_Top_300:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_LF_25000_Over_Keeps_Top_300:
  # Declaración conjunta, familia numerosa: suma de bases $25.000,01 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.autonomy_training_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_LF_40000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_LF_40000_At:
  # Declaración conjunta, familia numerosa: suma de bases $40.000,00 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.autonomy_training_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Joint_LF_40000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Joint_LF_40000_Over:
  # Declaración conjunta, familia numerosa: la suma de bases $40.000,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_LF_12500_Over_Keeps_Top_300:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_LF_12500_Over_Keeps_Top_300:
  # Declaración individual, familia numerosa: suma de bases $12.500,01 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.autonomy_training_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_LF_30000_At:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_LF_30000_At:
  # Declaración individual, familia numerosa: suma de bases $30.000,00 y tope de $300,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $300,00 = $300,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.autonomy_training_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Ind_LF_30000_Over:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Ind_LF_30000_Over:
  # Declaración individual, familia numerosa: la suma de bases $30.000,01 supera el umbral de
  # acceso de su rama, así que no hay deducción aunque la lista traiga gasto.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $0,00 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Two_Descendants_Both_Capped:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Two_Descendants_Both_Capped:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Descendiente 1: $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  # Descendiente 2: $2.000,00 × 25 % = 500,0000 → tope $100,00 = $100,00
  # Total = $200,00.
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 };
       Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Aid_Below_Reduced_Cap:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Aid_Below_Reduced_Cap:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 → menos ayuda $30,00 = $70,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $30.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Aid_Over_Cap_Floor_Zero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Aid_Over_Cap_Floor_Zero:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $2.000,00 × 25 % = 500,0000 → tope $100,00 → menos ayuda $150,00 = $0,00 → suelo $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $2,000.00 -- public_aid_for_same_expenses: $150.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Empty_List:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Empty_List:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Lista vacía: no hay descendiente con gasto atribuido, la suma sobre la lista
  # vacía es $0.00 y el suelo de ADR 003 §4.1 no cambia nada.
  definition result.descendants equals
      []
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Singleton_Zero_Expense:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Singleton_Zero_Expense:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $0,00 × 25 % = 0,0000 = $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $0.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Negative_Expense_Floor_Zero:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Negative_Expense_Floor_Zero:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto -$500,00 × 25 % = -125,0000 = $0,00 → suelo $0,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: -$500.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Round_No_Truncation:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Round_No_Truncation:
  # Declaración conjunta, sin familia numerosa: suma de bases $0,00 y tope de $200,00 por descendiente.
  # Gasto $16,67 × 25 % = 4,1675 → redondeo $4,17 = $4,17
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $16.67 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $4.17
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR12_AT_Coef_At_Cap_100:
  output result scope Aragon_support_classes_and_autonomy_training_deductions.AragonAutonomyTrainingDeduction
scope Test_Oracle_Aragon_W2AR12_AT_Coef_At_Cap_100:
  # Declaración individual, sin familia numerosa: suma de bases $6.000,00 y tope de $100,00 por descendiente.
  # Gasto $400,00 × 25 % = 100,0000 = $100,00
  definition result.descendants equals
      [Aragon_support_classes_and_autonomy_training_deductions.AragonDescendantTrainingExpense { -- deductible_expense: $400.00 -- public_aid_for_same_expenses: $0.00 }]
  definition result.general_tax_base equals $6,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  assertion result.autonomy_training_deduction = $100.00
```

## 11. Cobertura: umbrales, clases de entrada y qué no se prueba aquí

### 11.1 Umbrales del backlog y su caso

| Umbral | Artículo | Casos (los tres puntos) |
| :--- | :--- | :--- |
| `$6,500.00` | 110-21.2.2.b.1) y 110-22.2.2.b.1) | `SC_Ind_Tramo_6500_Under/At/Over`, `AT_Ind_Tramo_6500_At/Over` |
| `$10,000.00` | 110-21.2.2.b.2) y 110-22.2.2.b.2) | `SC_Ind_Tramo_10000_Under/At/Over`, `AT_Ind_Tramo_10000_At/Over` |
| `$12,500.00` | 110-21.2.2.b) y 110-22.2.2.b) | `SC_Ind_Tramo_12500_Under/At/Over`, `AT_Ind_Tramo_12500_At`, `AT_Ind_Access_12500_Over` |
| `$12,000.00` | 110-21.2.1.b.1) y 110-22.2.1.b.1) | `SC_Joint_Tramo_12000_Under/At/Over`, `AT_Joint_Tramo_12000_At/Over` |
| `$20,000.00` | 110-21.2.1.b.2) y 110-22.2.1.b.2) | `SC_Joint_Tramo_20000_Under/At/Over`, `AT_Joint_Tramo_20000_At/Over` |
| `$25,000.00` | 110-21.2.1.b.3) y 2.1.b) | `SC_Joint_Tramo_25000_Under/At`, `SC_Joint_Access_25000_Over`, `AT_Joint_Tramo_25000_At`, `AT_Joint_Access_25000_Over` |
| `$30,000.00` | 110-21.2.2.a) y 110-22.2.2.a) | `SC_Ind_LF_30000_Under/At/Over`, `AT_Ind_LF_30000_At/Over` |
| `$40,000.00` | 110-21.2.1.a) y 110-22.2.1.a) | `SC_Joint_LF_40000_Under/At/Over`, `AT_Joint_LF_40000_At/Over` |
| `65 %` | 110-22.1 | No representable: la lista llega depurada (§1.11). Contrato del llamador: `DisabilityLevel.AtLeast65` |
| `18 años` | 110-22.1 | No representable: la lista llega depurada (§1.11). Contrato del llamador: `completed_age < 18` |

### 11.2 Importes fijos del backlog

`$300.00` (§5 y §10), `$200.00` (`SC_Joint_Tramo_12000_Under/At`, `SC_Joint_Cap_200_*`,
`AT_Joint_Tramo_12000_At`), `$100.00` (§3, §6 y §7), `$80.00` (§3 y §4) y `$50.00` (§3, `SC_Ind_Cap_50_*`).

### 11.3 Clases de entrada (`edge_classes_strict`)

| Clase | Evidencia |
| :--- | :--- |
| `negative_money` | `SC_Negative_Expense_Floor_Zero` y `AT_Negative_Expense_Floor_Zero` (gasto `-$500.00`), `SC_Negative_General_Base` (`general_tax_base = -$1,000.00`) y `SC_Negative_Savings_Base` (`savings_tax_base = -$500.00`) |
| `zero_divisor` | `SC_Ind_Sum_Zero_At`, `SC_Joint_Sum_Zero_At` y `AT_Ind_Sum_Zero_At` (las dos bases a `$0.00`), `SC_Zero_Expense`, `SC_Singleton_Zero_Expense`, `AT_Singleton_Zero_Expense` (`deductible_expense = $0`), y `SC_Ind_Sum_One_Cent` (`$0.01`, el otro extremo del suelo) |
| `empty_and_singleton_list` | `SC_Empty_List` y `AT_Empty_List` (`[]`), `SC_Singleton_Zero_Expense`, `SC_Singleton_Uncapped_Joint` y `AT_Singleton_Zero_Expense` (un solo elemento) |

La clase `boundary_dates` no la declara el ticket y no se inventa: ni el art. 110-21 ni el art.
110-22 reciben fechas, y los dos requisitos temporales del art. 110-22.1 (menor de edad) se
resuelven en el llamador (§1.11). Añadir una fecha al modelo exigiría un campo que la
`catala-metadata` congelada no tiene.

### 11.4 Qué no se prueba en este fichero, y por qué

- **Escala autonómica y «cuota íntegra»**: otro ticket (`W2-AR-01`, `Aragon_scale`), §1.9.
- **Prorrateo entre cónyuges del consorcio conyugal aragonés** (art. 110-21.6 y 110-22.6): el
  reparto lo hace el llamador antes de construir la lista, §1.8.
- **Mínimo por descendientes del art. 58 LIRPF** (apartado 4): requisito de admisión de la lista,
  §1.10.
- **Régimen de fiscalidad diferenciada del medio rural** (art. 160-2): ninguno de los dos artículos
  figura en él, así que no hay incremento que probar.

Este fichero se entrega con `clerk typecheck` en verde, que es la puerta del rol Oracle
(`AGENTS.md` §5.5): prueba que los casos encajan con la `catala-metadata` congelada. No se ejecuta
`clerk test` como criterio de entrega porque el módulo se implementa en paralelo; el cruce de estas
aserciones contra la implementación lo hace la auditoría *streaming*.
