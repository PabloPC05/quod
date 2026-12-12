> Using Lgt_penalty_common_rules

# Tests (Oracle) — W6-SAN-02 Calificación de las infracciones: clases, ocultación, medios fraudulentos y base de la sanción (art. 184)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 183 en las líneas 3634-3640 y artículo 184 en
las líneas 3642-3664.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`6dbf89931cb116dc6993f822ed295776b0cac40923c723c7bad46d9750d38068`. Los tres *scopes* del ticket
son `LgtPenaltyBaseApplication`, `LgtOcultation` y `LgtFraudulentMeans`, y todos los escenarios de
este fichero se declaran con el prefijo `Test_W6SAN02_`.

## 0. Texto fijado que se aplica

```text
###### Artículo 183. Concepto y clases de infracciones tributarias.

1\. Son infracciones tributarias las acciones u omisiones dolosas o culposas con cualquier grado de negligencia que estén tipificadas y sancionadas como tales en esta u otra ley.

2\. Las infracciones tributarias se clasifican en leves, graves y muy graves.

3\. Las infracciones y sanciones en materia de contrabando se regirán por su normativa específica.
```

```text
###### Artículo 184. Calificación de las infracciones tributarias.

1\. Las infracciones tributarias se calificarán como leves, graves o muy graves de acuerdo con lo dispuesto en cada caso en los artículos 191 a 206 de esta ley.

Cada infracción tributaria se calificará de forma unitaria como leve, grave o muy grave y, en el caso de multas proporcionales, la sanción que proceda se aplicará sobre la totalidad de la base de la sanción que en cada caso corresponda, salvo en el supuesto del apartado 6 del artículo 191 de esta ley.

2\. A efectos de lo establecido en este título, se entenderá que existe ocultación de datos a la Administración tributaria cuando no se presenten declaraciones o se presenten declaraciones en las que se incluyan hechos u operaciones inexistentes o con importes falsos, o en las que se omitan total o parcialmente operaciones, ingresos, rentas, productos, bienes o cualquier otro dato que incida en la determinación de la deuda tributaria, siempre que la incidencia de la deuda derivada de la ocultación en relación con la base de la sanción sea superior al 10 por ciento.

3\. A efectos de lo establecido en este título, se consideran medios fraudulentos:

a) Las anomalías sustanciales en la contabilidad y en los libros o registros establecidos por la normativa tributaria.

Se consideran anomalías sustanciales:

1.º El incumplimiento absoluto de la obligación de llevanza de la contabilidad o de los libros o registros establecidos por la normativa tributaria.

2.º La llevanza de contabilidades distintas que, referidas a una misma actividad y ejercicio económico, no permitan conocer la verdadera situación de la empresa.

3.º La llevanza incorrecta de los libros de contabilidad o de los libros o registros establecidos por la normativa tributaria, mediante la falsedad de asientos, registros o importes, la omisión de operaciones realizadas o la contabilización en cuentas incorrectas de forma que se altere su consideración fiscal. La apreciación de esta circunstancia requerirá que la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 50 por ciento del importe de la base de la sanción.

b) El empleo de facturas, justificantes u otros documentos falsos o falseados, siempre que la incidencia de los documentos o soportes falsos o falseados represente un porcentaje superior al 10 por ciento de la base de la sanción.

c) La utilización de personas o entidades interpuestas cuando el sujeto infractor, con la finalidad de ocultar su identidad, haya hecho figurar a nombre de un tercero, con o sin su consentimiento, la titularidad de los bienes o derechos, la obtención de las rentas o ganancias patrimoniales o la realización de las operaciones con trascendencia tributaria de las que se deriva la obligación tributaria cuyo incumplimiento constituye la infracción que se sanciona.
```

Las tres comparaciones que este fichero prueba traducen «**superior** al 10 por ciento» (art. 184.2 y
184.3.b) y «**superior** al 50 por ciento» (art. 184.3.a) 3.º) con el operador `>` (ADR 003 §1.1): el
valor exactamente igual al umbral **no** cumple la condición, y el céntimo por encima de la
proporción exacta sí. Las tres son cocientes de dos importes en euros y se calculan en `decimal`,
nunca en `money` (ADR 003 §3.a y §3.c.1), de modo que la proporción no redondea a céntimos antes de
compararse. Con base de la sanción igual a cero el cociente no está definido: la spec declara los
tres cocientes como `optional of decimal` y la salida booleana correspondiente es `false` en esa rama
(ADR 003 §3.e.4), que es el criterio que este fichero fija en los casos de divisor cero.

## 1. `LgtPenaltyBaseApplication`: art. 184.1, párrafo segundo

El párrafo segundo del art. 184.1 contiene dos mandatos y una única excepción:

1. «Cada infracción tributaria se calificará de forma unitaria como leve, grave o muy grave»: la
   calificación es unitaria siempre, sin ningún supuesto en contra, así que
   `unitary_classification` vale `true` en todos los casos del fichero, incluidos los de base cero y
   los de importe negativo.
2. «en el caso de multas proporcionales, la sanción que proceda se aplicará sobre la totalidad de la
   base de la sanción que en cada caso corresponda, **salvo en el supuesto del apartado 6 del
   artículo 191** de esta ley»: la multa proporcional alcanza a toda la base salvo en ese supuesto,
   de modo que `penalty_applies_over_whole_sanction_base` es exactamente la negación del booleano
   `falls_under_article_191_six` que el llamador entrega.

El supuesto exceptuado no es una invención de la spec: el art. 191.6, líneas 3862 y 3864 de la misma
norma fijada, dice «siempre constituirá infracción leve la falta de ingreso en plazo de tributos o
pagos a cuenta que hubieran sido incluidos o regularizados por el mismo obligado tributario en una
autoliquidación presentada con posterioridad sin cumplir los requisitos establecidos en el apartado 4
del artículo 27», es decir, una calificación por cada falta de ingreso regularizada y no una sanción
sobre la base agregada. El módulo no lo calcula —el art. 191.6 pertenece a `W6-SAN-03`— y lo recibe
como entrada, que es lo que el contrato congelado declara.

`sanction_base` es la base de la sanción que fija el precepto tipificador de cada infracción (arts.
191.1 a 195.1); el art. 184 no la transforma ni dice nada de su signo, así que este scope la devuelve
tal como la recibe y el fichero lo prueba en el importe positivo, en el céntimo y en el negativo. El
signo se conserva porque el art. 184 no acota la base en `$0` en ninguna de sus letras: acotar un
importe que el texto no acota oculta información y está prohibido por ADR 003 §4.1. Un resultado rojo
en los dos casos negativos es un hallazgo sobre el módulo, no sobre el test.

| Caso | `sanction_base_amount` | `falls_under_article_191_six` | `sanction_base` | `unitary_classification` | `penalty_applies_over_whole_sanction_base` |
| :--- | ---: | :---: | ---: | :---: | :---: |
| `Base_Zero_No_Art191Six` | `$0.00` | `false` | `$0.00` | `true` | `true` |
| `Base_Zero_Art191Six` | `$0.00` | `true` | `$0.00` | `true` | `false` |
| `Base_One_Cent_No_Art191Six` | `$0.01` | `false` | `$0.01` | `true` | `true` |
| `Base_One_Cent_Art191Six` | `$0.01` | `true` | `$0.01` | `true` | `false` |
| `Base_Twelve_Thousand_No_Art191Six` | `$12,345.67` | `false` | `$12,345.67` | `true` | `true` |
| `Base_Twelve_Thousand_Art191Six` | `$12,345.67` | `true` | `$12,345.67` | `true` | `false` |
| `Base_Minus_One_Cent` | `-$0.01` | `false` | `-$0.01` | `true` | `true` |
| `Base_Negative_Thousand` | `-$1,234.56` | `false` | `-$1,234.56` | `true` | `true` |

Frontera `$0.00` del umbral en dinero del ticket: se prueba en `$0.00` exacto (dos casos, uno por
rama de la excepción del art. 191.6), en `$0.01` (dos casos), y por el lado negativo en `-$0.01` y
`-$1,234.56`, que es el punto `$0.00 - 0.01` del umbral. El importe de `$12,345.67` es el caso de
control: ni base cero ni céntimo, para que un `Absent` o un acotado accidental no se esconda tras un
importe pequeño.

```catala
#[test]
declaration scope Test_W6SAN02_Base_Zero_No_Art191Six:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_Zero_No_Art191Six:
  definition result.sanction_base_amount equals $0.00
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = $0.00
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true

#[test]
declaration scope Test_W6SAN02_Base_Zero_Art191Six:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_Zero_Art191Six:
  definition result.sanction_base_amount equals $0.00
  definition result.falls_under_article_191_six equals true
  assertion result.sanction_base = $0.00
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = false

#[test]
declaration scope Test_W6SAN02_Base_One_Cent_No_Art191Six:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_One_Cent_No_Art191Six:
  definition result.sanction_base_amount equals $0.01
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = $0.01
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true

#[test]
declaration scope Test_W6SAN02_Base_One_Cent_Art191Six:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_One_Cent_Art191Six:
  definition result.sanction_base_amount equals $0.01
  definition result.falls_under_article_191_six equals true
  assertion result.sanction_base = $0.01
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = false

#[test]
declaration scope Test_W6SAN02_Base_Twelve_Thousand_No_Art191Six:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_Twelve_Thousand_No_Art191Six:
  definition result.sanction_base_amount equals $12,345.67
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = $12,345.67
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true

#[test]
declaration scope Test_W6SAN02_Base_Twelve_Thousand_Art191Six:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_Twelve_Thousand_Art191Six:
  definition result.sanction_base_amount equals $12,345.67
  definition result.falls_under_article_191_six equals true
  assertion result.sanction_base = $12,345.67
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = false

#[test]
declaration scope Test_W6SAN02_Base_Minus_One_Cent:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_Minus_One_Cent:
  definition result.sanction_base_amount equals -$0.01
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = -$0.01
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true

#[test]
declaration scope Test_W6SAN02_Base_Negative_Thousand:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_W6SAN02_Base_Negative_Thousand:
  definition result.sanction_base_amount equals -$1,234.56
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = -$1,234.56
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true
```

## 2. `LgtOcultation`: art. 184.2

El apartado tiene dos elementos que se acumulan con «siempre que»: (i) el hecho objetivo —«cuando no
se presenten declaraciones o se presenten declaraciones en las que se incluyan hechos u operaciones
inexistentes o con importes falsos, o en las que se omitan total o parcialmente operaciones, ingresos,
rentas, productos, bienes o cualquier otro dato que incida en la determinación de la deuda
tributaria»— y (ii) la incidencia —«siempre que la incidencia de la deuda derivada de la ocultación en
relación con la base de la sanción sea **superior al 10 por ciento**»—. La spec recibe el hecho
objetivo desdoblado en dos booleanos, `declaration_not_filed_or_with_inexistent_or_false_data` y
`operations_income_or_other_data_partially_omitted`, que no se suman: cualquiera de los dos basta,
pero ninguno de los dos sustituye a la incidencia. Por eso el fichero prueba las tres combinaciones
del hecho objetivo (solo el primero, solo el segundo, ninguno) contra la misma incidencia por encima
del umbral, y prueba la incidencia contra un hecho objetivo ya declarado.

Con base de la sanción igual a `$0.00` la incidencia es un cociente con denominador nulo: no existe
—`hidden_debt_share` vale `Absent`— y `ocultation_exists` es `false` aunque el hecho objetivo conste
(ADR 003 §3.e.4). Es el umbral `$0.00` del ticket, y el otro extremo del mismo umbral se prueba en
`$0.01`.

Frontera del 10 por ciento, con base de `$1,000.00`:

| Caso | `sanction_base` | `debt_derived_from_ocultation` | Incidencia exacta | ¿«Superior al 10 %»? |
| :--- | ---: | ---: | ---: | :---: |
| `Threshold_999_Per_Mille` | `$1,000.00` | `$99.99` | 99,99 ÷ 1.000 = 0,09999 = 9,999 % | no |
| `Threshold_Exactly_Ten_Percent` | `$1,000.00` | `$100.00` | 100,00 ÷ 1.000 = 0,1 = 10 % | no: el texto dice «superior» |
| `Threshold_Above_Ten_Percent` | `$1,000.00` | `$100.01` | 100,01 ÷ 1.000 = 0,10001 = 10,001 % | sí |

Resto de casos del scope, con la incidencia ya calculada a mano:

| Caso | Hecho objetivo | `debt_derived_from_ocultation` | `sanction_base` | Incidencia | `ocultation_exists` |
| :--- | :--- | ---: | ---: | ---: | :---: |
| `Base_Zero_Fact_Declared` | primero | `$500.00` | `$0.00` | indefinida (`Absent`) | `false` |
| `Base_Zero_No_Fact` | ninguno | `$0.00` | `$0.00` | indefinida (`Absent`) | `false` |
| `Threshold_999_Per_Mille` | primero | `$99.99` | `$1,000.00` | 9,999 % | `false` |
| `Threshold_Exactly_Ten_Percent` | primero | `$100.00` | `$1,000.00` | 10 % | `false` |
| `Threshold_Above_Ten_Percent` | primero | `$100.01` | `$1,000.00` | 10,001 % | `true` |
| `Omitted_Operations_Above_Threshold` | segundo | `$500.00` | `$1,000.00` | 50 % | `true` |
| `Both_Facts_Absent` | ninguno | `$900.00` | `$1,000.00` | 90 % | `false` |
| `Zero_Hidden_Debt` | primero | `$0.00` | `$1,000.00` | 0 % | `false` |
| `Base_One_Cent` | primero | `$0.01` | `$0.01` | 100 % | `true` |
| `Base_One_Cent_Zero_Debt` | primero | `$0.00` | `$0.01` | 0 % | `false` |
| `Hidden_Debt_Equals_Base` | primero | `$1,000.00` | `$1,000.00` | 100 % | `true` |
| `Negative_Hidden_Debt` | primero | `-$1,234.56` | `$1,000.00` | −123,456 % | `false` |

`Negative_Hidden_Debt` es la clase `negative_money` en este scope: una deuda ocultada negativa, dato
fuera de dominio del llamador, no puede superar un umbral positivo. La conclusión no depende de que
el módulo acote o no la proporción en el intervalo cerrado de fracciones —da `false` por las dos
vías—, así que un rojo aquí es un hallazgo independiente de esa convención.

`Base_One_Cent` y `Base_One_Cent_Zero_Debt` son los dos extremos de la frontera `$0.01` del divisor:
el mismo céntimo en el numerador da 100 % y en cero da 0 %.

```catala
#[test]
declaration scope Test_W6SAN02_Ocult_Base_Zero_Fact_Declared:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Base_Zero_Fact_Declared:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $500.00
  definition result.sanction_base equals $0.00
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Base_Zero_No_Fact:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Base_Zero_No_Fact:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals false
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $0.00
  definition result.sanction_base equals $0.00
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Threshold_999_Per_Mille:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Threshold_999_Per_Mille:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $99.99
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Threshold_Exactly_Ten_Percent:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Threshold_Exactly_Ten_Percent:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $100.00
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Threshold_Above_Ten_Percent:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Threshold_Above_Ten_Percent:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $100.01
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = true

#[test]
declaration scope Test_W6SAN02_Ocult_Omitted_Operations_Above_Threshold:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Omitted_Operations_Above_Threshold:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals false
  definition result.operations_income_or_other_data_partially_omitted equals true
  definition result.debt_derived_from_ocultation equals $500.00
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = true

#[test]
declaration scope Test_W6SAN02_Ocult_Both_Facts_Absent:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Both_Facts_Absent:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals false
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $900.00
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Zero_Hidden_Debt:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Zero_Hidden_Debt:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $0.00
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Base_One_Cent:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Base_One_Cent:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $0.01
  definition result.sanction_base equals $0.01
  assertion result.ocultation_exists = true

#[test]
declaration scope Test_W6SAN02_Ocult_Base_One_Cent_Zero_Debt:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Base_One_Cent_Zero_Debt:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $0.00
  definition result.sanction_base equals $0.01
  assertion result.ocultation_exists = false

#[test]
declaration scope Test_W6SAN02_Ocult_Hidden_Debt_Equals_Base:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Hidden_Debt_Equals_Base:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $1,000.00
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = true

#[test]
declaration scope Test_W6SAN02_Ocult_Negative_Hidden_Debt:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_W6SAN02_Ocult_Negative_Hidden_Debt:
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals -$1,234.56
  definition result.sanction_base equals $1,000.00
  assertion result.ocultation_exists = false
```

## 3. `LgtFraudulentMeans`: art. 184.3

El apartado cierra con un cierre propio: «se consideran medios fraudulentos: a) las anomalías
sustanciales …, b) el empleo de facturas, justificantes u otros documentos falsos o falseados …, c)
la utilización de personas o entidades interpuestas …». La letra a) es una lista de tres subcasos y
las tres son anomalías sustanciales; solo la tercera —la llevanza incorrecta— lleva umbral, y lo dice
en su propio inciso: «La apreciación de esta circunstancia requerirá que la incidencia de la llevanza
incorrecta de los libros o registros represente un porcentaje **superior al 50 por ciento** del
importe de la base de la sanción». Las dos primeras —incumplimiento absoluto de la llevanza y
contabilidades distintas que no permiten conocer la verdadera situación— no llevan umbral, así que se
reconocen con el booleano a secas. La letra b) también lleva umbral, «**superior al 10 por ciento** de
la base de la sanción», y ese umbral condiciona la calificación del medio fraudulento, no la
existencia del documento falso.

`substantial_accounting_anomaly` publica la concurrencia de cualquiera de las tres de la letra a) y
`fraudulent_means_used` publica cualquiera de las tres letras. Las dos salidas se prueban por
separado para que un caso en el que solo concurre la letra b) distinga «hay medio fraudulento» de
«hay anomalía contable».

Frontera del 50 por ciento de la letra a) 3.º, con base de `$10,000.00`:

| Caso | `incorrect_bookkeeping_affected_amount` | Incidencia exacta | ¿«Superior al 50 %»? |
| :--- | ---: | ---: | :---: |
| `Books_4999` | `$4,999.00` | 4.999 ÷ 10.000 = 0,4999 = 49,99 % | no |
| `Books_5000` | `$5,000.00` | 5.000 ÷ 10.000 = 0,5 = 50 % | no: el texto dice «superior» |
| `Books_5001` | `$5,000.01` | 5.000,01 ÷ 10.000 = 0,500001 = 50,0001 % | sí |

Frontera del 10 por ciento de la letra b), con base de `$10,000.00`:

| Caso | `false_documents_affected_amount` | Incidencia exacta | ¿«Superior al 10 %»? |
| :--- | ---: | ---: | :---: |
| `Docs_999` | `$999.00` | 999 ÷ 10.000 = 0,0999 = 9,99 % | no |
| `Docs_1000` | `$1,000.00` | 1.000 ÷ 10.000 = 0,1 = 10 % | no: el texto dice «superior» |
| `Docs_1001` | `$1,000.01` | 1.000,01 ÷ 10.000 = 0,100001 = 10,0001 % | sí |

Resto de casos del scope:

| Caso | Subcaso de la letra a) | Letra b) | Letra c) | `sanction_base` | `substantial_accounting_anomaly` | `fraudulent_means_used` |
| :--- | :--- | :--- | :--- | ---: | :---: | :---: |
| `All_Absent` | ninguno | no | no | `$10,000.00` | `false` | `false` |
| `Absolute_Failure` | 1.º | no | no | `$10,000.00` | `true` | `true` |
| `Separate_Accountings` | 2.º | no | no | `$10,000.00` | `true` | `true` |
| `Books_4999` | 3.º al 49,99 % | no | no | `$10,000.00` | `false` | `false` |
| `Books_5000` | 3.º al 50 % | no | no | `$10,000.00` | `false` | `false` |
| `Books_5001` | 3.º al 50,0001 % | no | no | `$10,000.00` | `true` | `true` |
| `Books_6000` | 3.º al 60 % | no | no | `$10,000.00` | `true` | `true` |
| `Docs_999` | ninguno | sí, 9,99 % | no | `$10,000.00` | `false` | `false` |
| `Docs_1000` | ninguno | sí, 10 % | no | `$10,000.00` | `false` | `false` |
| `Docs_1001` | ninguno | sí, 10,0001 % | no | `$10,000.00` | `false` | `true` |
| `Docs_Above_Threshold_Not_Used` | ninguno | importe al 90 %, uso `false` | no | `$10,000.00` | `false` | `false` |
| `Interposed_Persons` | ninguno | no | sí | `$10,000.00` | `false` | `true` |
| `Books_And_Docs_Above_Threshold` | 3.º al 60 % | sí, 20 % | no | `$10,000.00` | `true` | `true` |
| `Base_Zero_Absolute_Failure` | 1.º | no | no | `$0.00` | `true` | `true` |
| `Base_Zero_Incorrect_Books` | 3.º, importe `$0.00` | no | no | `$0.00` | `false` | `false` |
| `Base_Zero_False_Documents` | ninguno | uso `true`, importe `$0.00` | no | `$0.00` | `false` | `false` |
| `Base_One_Cent_Incorrect_Books` | 3.º al 100 % (0,01 ÷ 0,01) | no | no | `$0.01` | `true` | `true` |
| `Base_One_Cent_False_Documents` | ninguno | sí, 100 % | no | `$0.01` | `false` | `true` |
| `Books_Negative_Amount` | 3.º, importe `-$1,234.56` | no | no | `$10,000.00` | `false` | `false` |
| `Docs_Negative_Amount` | ninguno | uso `true`, importe `-$1,234.56` | no | `$10,000.00` | `false` | `false` |

Tres precisiones que el cuadro fija y que se deducen del texto:

- `Base_Zero_Absolute_Failure` da `true` en las dos salidas aunque el cociente no exista: el
  incumplimiento absoluto de la llevanza es el subcaso 1.º de la letra a) y su definición no menciona
  la base de la sanción, así que no hay umbral que no se pueda calcular.
- `Base_Zero_Incorrect_Books` y `Base_Zero_False_Documents` son los dos divisores nulos del scope:
  con base `$0.00` la proporción es indefinida (`Absent`) y la salida booleana de esa rama es `false`
  (ADR 003 §3.e.4), nunca `0.0`, que afirmaría una incidencia nula donde no hay base. Los dos extremos
  del umbral `$0.00` de la base están en `$0.00` y `$0.01` (`Base_One_Cent_*`).
- `Docs_Above_Threshold_Not_Used` separa el uso del documento del importe afectado, que la spec
  recibe por dos campos distintos: con el uso en `false` el importe afectado no califica nada, y con
  el uso en `true` y la incidencia en el 10 % exacto tampoco.

`Books_Negative_Amount` y `Docs_Negative_Amount` son la clase `negative_money` en este scope: un
importe afectado negativo, dato fuera de dominio del llamador, no puede superar un umbral positivo, y
la conclusión es la misma tanto si el módulo acota la proporción en `[0, 1]` como si la arrastra con
su signo.

```catala
#[test]
declaration scope Test_W6SAN02_Fraud_All_Absent:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_All_Absent:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Absolute_Failure:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Absolute_Failure:
  definition result.absolute_failure_to_keep_accounting_or_books equals true
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Separate_Accountings:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Separate_Accountings:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals true
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Books_4999:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Books_4999:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $4,999.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Books_5000:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Books_5000:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $5,000.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Books_5001:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Books_5001:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $5,000.01
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Books_6000:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Books_6000:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $6,000.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Docs_999:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Docs_999:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $999.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Docs_1000:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Docs_1000:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $1,000.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Docs_1001:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Docs_1001:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $1,000.01
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Docs_Above_Threshold_Not_Used:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Docs_Above_Threshold_Not_Used:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $9,000.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Interposed_Persons:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Interposed_Persons:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals true
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Books_And_Docs_Above_Threshold:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Books_And_Docs_Above_Threshold:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $6,000.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $2,000.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Base_Zero_Absolute_Failure:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Base_Zero_Absolute_Failure:
  definition result.absolute_failure_to_keep_accounting_or_books equals true
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Base_Zero_Incorrect_Books:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Base_Zero_Incorrect_Books:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Base_Zero_False_Documents:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Base_Zero_False_Documents:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Base_One_Cent_Incorrect_Books:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Base_One_Cent_Incorrect_Books:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $0.01
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.01
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Base_One_Cent_False_Documents:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Base_One_Cent_False_Documents:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $0.01
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.01
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = true

#[test]
declaration scope Test_W6SAN02_Fraud_Books_Negative_Amount:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Books_Negative_Amount:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals -$1,234.56
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false

#[test]
declaration scope Test_W6SAN02_Fraud_Docs_Negative_Amount:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_W6SAN02_Fraud_Docs_Negative_Amount:
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals -$1,234.56
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false
```

## 4. Cobertura de umbrales y de clases de entrada

| Umbral del backlog | Artículo | Puntos probados | Casos |
| :--- | :--- | :--- | :--- |
| `$0.00` | 184.2 y 184.3.a) 3.º y b) | `$0.00` y `$0.01` de la base; `-$0.01` y `-$1,234.56` por el lado negativo | `Ocult_Base_Zero_*`, `Fraud_Base_Zero_*`, `Base_Zero_*`, `Base_One_Cent_*`, `Base_Minus_One_Cent`, `Base_Negative_Thousand`, `Fraud_*_Negative_Amount`, `Ocult_Negative_Hidden_Debt` |
| `10 %` | 184.2 y 184.3.b) | 9,999 % (`$99.99`/`$1,000.00`), 10 % exacto (`$100.00`), 10,001 % (`$100.01`); y 9,99 % (`$999.00`/`$10,000.00`), 10 % (`$1,000.00`), 10,0001 % (`$1,000.01`) | `Ocult_Threshold_*`, `Fraud_Docs_999`, `Fraud_Docs_1000`, `Fraud_Docs_1001` |
| `50 %` | 184.3.a) 3.º | 49,99 % (`$4,999.00`/`$10,000.00`), 50 % exacto (`$5,000.00`), 50,0001 % (`$5,000.01`) | `Fraud_Books_4999`, `Fraud_Books_5000`, `Fraud_Books_5001` |

Las dos clases de entrada que el ticket declara quedan cubiertas así:

- `zero_divisor`: `definition result.sanction_base equals $0.00` en `Ocult_Base_Zero_Fact_Declared`,
  `Ocult_Base_Zero_No_Fact`, `Fraud_Base_Zero_Absolute_Failure`, `Fraud_Base_Zero_Incorrect_Books` y
  `Fraud_Base_Zero_False_Documents`, que son el denominador de los tres cocientes del artículo.
- `negative_money`: `-$0.01` y `-$1,234.56` como importes literales, en
  `Base_Minus_One_Cent`, `Base_Negative_Thousand`, `Ocult_Negative_Hidden_Debt`,
  `Fraud_Books_Negative_Amount` y `Fraud_Docs_Negative_Amount`.

El contrato de los tres scopes no declara listas ni fechas, así que las clases
`empty_and_singleton_list` y `boundary_dates` no tienen aquí ningún campo sobre el que ejercerse y el
ticket no las exige.

## 5. Lo que este fichero no puede probar

`LgtInfringementClass` (arts. 183.2 y 184.1) se declara en este módulo pero ningún scope del contrato
congelado lo publica ni lo consume: el constructor de las tres clases lo usan los módulos de los arts.
191 a 206 bis y 187, que lo importan cualificados (ADR 019 §2). Este fichero lo cubre solo con el
`typecheck` de las declaraciones; su contenido —`Minor`, `Serious`, `VerySerious` frente a «leves,
graves y muy graves» del art. 183.2— no se puede ejercer sin un scope que lo devuelva.
