> Using Extremadura_deduction_limits
> Using Fiscal_types

# Tests (Oracle) — W2-EX-15 Límites de renta de las deducciones autonómicas y aplicación de las deducciones

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso. No procede de
ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §5.2): si un caso
falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con el cierre JSON
del ticket sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículos 12 (líneas 693-703), 12 bis (líneas 705-721),
13 (líneas 723-748) y, para el umbral de renta que el scope publica, art. 3 bis.2 (línea 183),
art. 7.1 (línea 249) y art. 8.1.d) (línea 273), que son la redacción repetida en los once preceptos
que la metadata cita. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/extremadura.json`, huella
`c8978d45c78c83acc0a4572239179f0a96743f1e3efe4744b0b155219af1516a`.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 12

```text
###### Artículo 12. Incompatibilidades e importe máximo de las deducciones.

1\. La aplicación de las deducciones previstas en los artículos 8 y 11 quater anteriores no podrá simultanearse con la regulada en el artículo 11 bis de esta Ley.

2\. Una vez aplicadas las deducciones recogidas en los artículos anteriores y las establecidas por la normativa del Estado que procedan, la parte autonómica de la cuota líquida no podrá ser negativa.

Si la suma de las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última será igual a cero.
```

### Artículo 12 bis

```text
###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.
```

### Artículo 13

```text
###### Artículo 13. Aplicación de las deducciones.

1\. A los efectos de la aplicación de esta ley:

a) El concepto de familia numerosa es el establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

e) Se considera vivienda de nueva construcción aquella cuya adquisición represente su primera transmisión con posterioridad a la declaración de obra nueva, siempre que no hayan transcurrido tres años desde ésta. Asimismo se considera vivienda de nueva construcción cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras.

2\. La aplicación de las deducciones reguladas en los artículos anteriores requerirá justificación documental adecuada.
```

### El umbral de 30.000 / 55.000 euros (art. 3 bis.2, línea 183; art. 7.1, línea 249; art. 8.1.d), línea 273)

```text
2\. Para aplicar esta deducción, la suma de las bases imponibles general y del ahorro del contribuyente no podrá ser superior a 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.
```

```text
1\. Los contribuyentes viudos tendrán derecho a aplicar una deducción de 100 euros en la cuota íntegra autonómica, siempre que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta.
```

```text
d) Que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo umbral por modalidad, «no … superior a».** Los once preceptos que la metadata cita
   dicen «no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso
   de tributación conjunta»: la comparación es `<=` y el umbral exacto **cumple** (ADR 003 §1.1).
   Por eso `$30,000.00` y `$55,000.00` dan `income_limit_met = true` y el céntimo siguiente, no
   (§3 y §4).
2. **El límite se aplica a la suma de las dos bases.** El sujeto de la frase es «la suma de las
   bases imponibles general y del ahorro», de modo que se prueban siempre las dos entradas del
   contrato y varios casos reparten el mismo total entre ellas para que el resultado no dependa de
   cuál de las dos lo lleva (§3 y §4).
3. **`applicable_income_limit` depende solo de la modalidad de tributación.** La única regla de la
   metadata que fija ese importe es la del comentario «30.000 euros en tributación individual y
   55.000 euros en tributación conjunta». El art. 12 bis no cambia el importe: lo **inaplica**, y la
   exención viaja por `article_12_bis_applies` y por `income_limit_met`. Se prueba expresamente que
   con la excepción del art. 12 bis en juego el límite publicado sigue siendo 30.000,00 o 55.000,00
   (§6, casos `12bis_...`): un `$0.00` o un centinela «sin límite» en ese campo no tiene respaldo en
   el texto ni en la metadata.
4. **Art. 12 bis es una conjunción de población y circunstancia familiar.** «… siempre que se trate
   de contribuyentes con residencia habitual en municipios … con una población inferior a 3.000
   habitantes **y además**: a) … o b) …». Hacen falta las dos cosas: población estrictamente menor
   que 3.000 **y** (familia numerosa **o** ascendiente separado con dos hijos). Se prueba cada
   pierna por separado y las dos juntas (§6).
5. **«Población inferior a 3.000 habitantes» es `< 3000`.** 2.999 cumple, 3.000 no y 3.001 tampoco
   (§6). No hay frontera `u - 0,01` porque la entrada es `integer`: los puntos son 2.999, 3.000 y
   3.001.
6. **La suma se hace en `money` y no hay redondeo que discutir.** El scope no multiplica ni divide
   (`rounding_notes` del fragmento): suma dos importes exactos al céntimo y compara con `<=`. Los
   casos con céntimos (`$4,999.99`, `$5,000.01`) existen para que un redondeo intermedio, si lo
   hubiera, cambie el resultado. ADR 003 §3.d no llega a intervenir.
7. **Extremos inferiores: `$0` y `$0.01`, y bases negativas.** Una base imponible puede ser cero
   (§5) y también negativa cuando hay pérdidas compensadas; el contrato no las excluye y el texto
   compara la suma, así que un importe negativo literal se prueba en dos casos: uno que deja la suma
   por debajo del límite (§5, `Negative_...`) y otro en que la base negativa del ahorro **resta** de
   una general que por sí sola superaba el umbral conjunto (§5, `Joint_Negative_Savings_...`). Es la
   clase `negative_money` que declara el ticket.
8. **Sin escala y sin tramos.** Esta interfaz no recibe escala autonómica ni publica cuota íntegra:
   los tramos y la coherencia de la columna «cuota íntegra» del cuadro del BOE son del ticket de
   escala (W2-EX-01) y no se prueban aquí (ADR 003 §1.2 no tiene objeto en un scope que solo suma y
   compara).
9. **Sin listas, sin divisores y sin fechas.** El scope recibe tres importes/enteros y tres hechos;
   no hay lista (clase `empty_and_singleton_list`), ni divisor (`zero_divisor_fields` está vacío y
   ningún campo es denominador) ni fecha de devengo (clase `boundary_dates`). El ticket declara una
   sola clase, `negative_money`, y se cubre en §5. Los casos con `$0.00` en `general_tax_base` y
   `savings_tax_base` (§5) dan además la evidencia de importe cero que el checker de fronteras
   reconoce como divisor a cero, sin que el módulo divida por nada.
10. **La cadena de excepciones del art. 12 no está en esta interfaz.** El art. 12.1 (las deducciones
    de los arts. 8 y 11 quater no se simultanean con la del art. 11 bis) y el art. 12.2 (la parte
    autonómica de la cuota líquida no puede ser negativa) no tienen entrada en la metadata
    congelada: el fragmento los sitúa en `incompatibilities` y en el scope de cierre (W2-EX-16). No
    se inventan casos fuera de la metadata. La única prevalencia que sí está en juego es la del
    art. 12 bis sobre el límite de renta, y se modela como un `or` sobre `income_limit_met` (§6),
    no como `label`/`exception`: no hay dos scopes en conflicto, sino un requisito que decae.
11. **Hechos acreditados del llamador** (ADR 003 §4.2): `large_family_title` (familia numerosa
    conforme a la Ley 40/2003, art. 13.1.a) y `single_parent_with_two_children` (ascendiente
    separado legalmente o sin vínculo matrimonial con dos hijos, art. 12 bis b) llegan como
    booleanos y lo que se prueba es que cada uno **habilita** la excepción y que su ausencia la
    cierra (§6).

## 2. Cálculo a mano de los dos umbrales

Límite individual `L_i = $30,000.00`; límite conjunto `L_j = $55,000.00`.
`income_limit_met = (general_tax_base + savings_tax_base <= L) or article_12_bis_applies`.

| Caso | Modalidad | General | Ahorro | Suma | L | ¿Suma <= L? |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `Ind_29999_99` | Individual | `$25,000.00` | `$4,999.99` | 29.999,99 | 30.000,00 | sí (u − 0,01) |
| `Ind_30000_00` | Individual | `$25,000.00` | `$5,000.00` | 30.000,00 | 30.000,00 | sí (u) |
| `Ind_30000_01` | Individual | `$25,000.00` | `$5,000.01` | 30.000,01 | 30.000,00 | no (u + 0,01) |
| `Joint_54999_99` | Conjunta | `$50,000.00` | `$4,999.99` | 54.999,99 | 55.000,00 | sí (u − 0,01) |
| `Joint_55000_00` | Conjunta | `$50,000.00` | `$5,000.00` | 55.000,00 | 55.000,00 | sí (u) |
| `Joint_55000_01` | Conjunta | `$50,000.00` | `$5,000.01` | 55.000,01 | 55.000,00 | no (u + 0,01) |

Las dos filas cruzadas discriminan que el umbral depende de la modalidad y no del importe:
`Joint_30000_01` (30.000,01 en conjunta) cumple, e `Ind_55000_00` (55.000,00 en individual) no.

Frontera de población del art. 12 bis, con suma 60.000,00 en conjunta (por encima de 55.000,00 y por
tanto sin excepción cuando el precepto no aplica):

| Población | ¿< 3.000? | Familia numerosa | `article_12_bis_applies` | `income_limit_met` |
| ---: | :--- | :--- | :--- | :--- |
| 2.999 | sí | sí | true | true (60.000,00 > 55.000,00, rescatado) |
| 3.000 | no | sí | false | false |
| 3.001 | no | sí | false | false |

## 3. Frontera del umbral individual ($30,000.00)

```catala
#[test]
declaration scope Test_Oracle_W2EX15_Individual_Under_Limit_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Individual_Under_Limit_True:
  # Caso base: 20.000,00 + 5.000,00 = 25.000,00 <= 30.000,00 en tributación individual.
  # Municipio de 5.000 habitantes y sin circunstancia familiar: el art. 12 bis no entra.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Individual_29999_99_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Individual_29999_99_True:
  # u − 0,01 del umbral individual: 25.000,00 + 4.999,99 = 29.999,99 <= 30.000,00.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Individual_30000_00_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Individual_30000_00_True:
  # u del umbral individual: «no sea superior a 30.000 euros» es <=, de modo que la suma exacta
  # de 25.000,00 + 5.000,00 = 30.000,00 cumple (ADR 003 §1.1).
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Individual_30000_01_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Individual_30000_01_False:
  # u + 0,01 del umbral individual: 25.000,00 + 5.000,01 = 30.000,01 > 30.000,00 y, sin la
  # excepción del art. 12 bis, el límite no se cumple.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Individual_Single_Base_Over_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Individual_Single_Base_Over_False:
  # Toda la suma en la base general (la del ahorro a cero): 30.000,01 + 0,00 = 30.000,01, un
  # céntimo por encima. Prueba que la comparación no mira solo la base general ni solo el ahorro,
  # sino la suma, y da la evidencia de importe cero del ticket.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = false
```

## 4. Frontera del umbral conjunto ($55,000.00)

```catala
#[test]
declaration scope Test_Oracle_W2EX15_Joint_Under_Limit_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Joint_Under_Limit_True:
  # Tributación conjunta: 30.000,00 + 10.000,00 = 40.000,00 <= 55.000,00 y el límite publicado
  # es el de la modalidad conjunta.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Joint_54999_99_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Joint_54999_99_True:
  # u − 0,01 del umbral conjunto: 50.000,00 + 4.999,99 = 54.999,99 <= 55.000,00.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Joint_55000_00_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Joint_55000_00_True:
  # u del umbral conjunto: 50.000,00 + 5.000,00 = 55.000,00 cumple porque el texto dice «no sea
  # superior a 55.000 euros en caso de tributación conjunta».
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Joint_55000_01_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Joint_55000_01_False:
  # u + 0,01 del umbral conjunto: 50.000,00 + 5.000,01 = 55.000,01 > 55.000,00 sin excepción.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Joint_30000_01_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Joint_30000_01_True:
  # La misma suma que el caso Individual_30000_01 (30.000,01), pero en tributación conjunta:
  # 25.000,00 + 5.000,01 = 30.000,01 <= 55.000,00. Discrimina que el umbral es de la modalidad.
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Individual_55000_00_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Individual_55000_00_False:
  # El importe exacto del umbral conjunto (55.000,00) en tributación individual: 50.000,00 +
  # 5.000,00 = 55.000,00 > 30.000,00, luego no se cumple. Es la pareja del caso Joint_55000_00.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = false
```

## 5. Extremos inferiores: `$0`, `$0.01` y bases negativas (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_W2EX15_Zero_Bases_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Zero_Bases_True:
  # Las dos bases a cero: 0,00 + 0,00 = 0,00 <= 30.000,00. El importe cero no es una base
  # liquidable imposible y el texto solo compara la suma.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Zero_Plus_One_Cent_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Zero_Plus_One_Cent_True:
  # Extremo inferior con un céntimo: 0,01 + 0,00 = 0,01 <= 30.000,00.
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Negative_General_Base_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Negative_General_Base_True:
  # Clase negative_money. Base general negativa por pérdidas compensadas: −1.500,00 + 1.000,00 =
  # −500,00 <= 30.000,00, de modo que el límite se cumple y el importe publicado no cambia.
  definition result.general_tax_base equals -$1,500.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Joint_Negative_Savings_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Joint_Negative_Savings_True:
  # Clase negative_money, discriminante: la base general por sí sola (60.000,00) supera el umbral
  # conjunto de 55.000,00, pero el texto manda comparar la SUMA y el ahorro negativo resta:
  # 60.000,00 + (−5.000,01) = 54.999,99 <= 55.000,00. Si el modelo ignorase o acotase en cero la
  # base negativa, daría «no cumple».
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals -$5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true
```

## 6. Art. 12 bis — frontera de 3.000 habitantes y las dos circunstancias familiares

```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_2999_Large_Family_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_2999_Large_Family_True:
  # Población 2.999 (< 3.000) y familia numerosa: el art. 12 bis deja sin límite las bases.
  # 40.000,00 + 20.000,00 = 60.000,00 > 55.000,00, y aun así el límite se cumple. El importe
  # publicado sigue siendo el de la modalidad conjunta: el precepto lo inaplica, no lo reduce.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_3000_Large_Family_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_3000_Large_Family_False:
  # u de la frontera de población: 3.000 habitantes NO es «población inferior a 3.000» y el
  # art. 12 bis no aplica aunque haya familia numerosa. Las mismas bases que el caso anterior
  # (60.000,00 en conjunta) dejan de cumplir el límite.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_3001_Large_Family_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_3001_Large_Family_False:
  # u + 1 habitante: 3.001 tampoco entra en el art. 12 bis; el límite muerde.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_2999_No_Family_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_2999_No_Family_False:
  # Municipio de 2.999 habitantes pero sin familia numerosa y sin la condición de ascendiente
  # separado con dos hijos: el art. 12 bis exige «y además» una de las dos letras, que aquí no
  # concurren. 40.000,00 + 5.000,00 = 45.000,00 > 30.000,00 en individual.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_2999_Single_Parent_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_2999_Single_Parent_True:
  # Vía b) del art. 12 bis: ascendiente separado legalmente o sin vínculo matrimonial con dos
  # hijos, en municipio de 1.500 habitantes. Sin familia numerosa. 35.000,00 > 30.000,00 y aun
  # así cumple; el importe publicado sigue siendo 30.000,00.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 1500
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_2999_Both_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_2999_Both_True:
  # Las dos letras del art. 12 bis concurren y las bases son muy superiores al umbral:
  # 80.000,00 + 20.000,00 = 100.000,00 con población 2.999. El texto dice «no existirá ningún
  # límite», así que cumple por mucho que la suma exceda 30.000,00 o 55.000,00.
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals true
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_Rescues_55000_01_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_Rescues_55000_01_True:
  # Las mismas bases del caso Joint_55000_01 (50.000,00 + 5.000,01 = 55.000,01, que sin
  # excepción NO cumple) con población 2.999 y familia numerosa: el art. 12 bis las rescata.
  # Es la pareja que aísla el efecto de la excepción sobre el umbral conjunto.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_Not_Rescued_At_3000_False:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_Not_Rescued_At_3000_False:
  # Idénticas bases que el caso anterior, pero con 3.000 habitantes: el art. 12 bis no aplica y
  # 55.000,01 vuelve a incumplir el umbral conjunto. El único cambio es la población.
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```
```catala
#[test]
declaration scope Test_Oracle_W2EX15_Article12bis_Exact_Limit_And_Exception_True:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit
scope Test_Oracle_W2EX15_Article12bis_Exact_Limit_And_Exception_True:
  # Las dos vías dan «cumple» a la vez: la suma es exactamente el umbral individual
  # (30.000,00 + 0,00 = 30.000,00) y además concurre el art. 12 bis con 2.999 habitantes.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true
```

## 7. Cobertura declarada y límites de este fichero

- Umbrales probados: `$30,000.00` en `$29,999.99`, `$30,000.00` y `$30,000.01`; `$55,000.00` en
  `$54,999.99`, `$55,000.00` y `$55,000.01`; `3.000 habitantes` en 2.999, 3.000 y 3.001.
- Extremos inferiores: suma `$0.00` y `$0.01`, y dos casos con importes negativos literales
  (`-$1,500.00` y `-$5,000.01`) para la clase `negative_money` que declara el ticket.
- No se prueban tramos de escala ni la columna «cuota íntegra» del cuadro del BOE: esta interfaz no
  recibe escala ni publica cuota (§1.8). No se prueban listas, divisores ni fechas de devengo: el
  scope no los recibe y el ticket no declara esas clases (§1.9).
- El art. 12.1 (incompatibilidad con el art. 11 bis) y el art. 12.2 (suelo de la cuota líquida
  autonómica) no tienen entrada en la metadata congelada y no se prueban aquí (§1.10).
