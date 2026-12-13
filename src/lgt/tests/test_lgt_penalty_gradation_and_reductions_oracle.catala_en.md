> Using Lgt_penalty_gradation_and_reductions
> Using Lgt_penalty_common_rules

# Tests (Oracle) — W6-SAN-07 Graduación de las sanciones y reducciones (arts. 187 y 188 LGT)

**Oracle ciego.** Ningún valor esperado de este fichero sale de una ejecución del módulo ni de su
lectura: todos están deducidos a mano del texto legal fijado, con la aritmética escrita al lado de
cada caso (`AGENTS.md` §2, fila 4, y §5.2). La puerta de este fichero es `clerk typecheck` contra la
`catala-metadata` congelada por el Planner; el `clerk test` del módulo se corre después, en el cruce
ciego de `scripts/cross_check_wave2.py`, y se anota en el cierre JSON del ticket. Si un caso falla,
el hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala
con el cierre JSON sin tocar la cifra del caso.

## 0. Texto fijado y contrato

Norma fijada: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 187 en las líneas 3698-3748 y artículo 188 en
las líneas 3750-3782. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave6_backlog/lgt_sanciones.json`, huella
`3a266077acc00553112c5f3fa5e422bb0cba8c0558e97881f515b99632a0a38d`, con los *scopes*
`LgtPenaltyGradation` y `LgtPenaltyReduction` del módulo `Lgt_penalty_gradation_and_reductions`.
Todos los escenarios se declaran con el prefijo `Test_Oracle_Lgt_W6SAN07_`.

### 0.1. Artículo 187

```text
###### Artículo 187. Criterios de graduación de las sanciones tributarias.

1\. Las sanciones tributarias se graduarán exclusivamente conforme a los siguientes criterios, en la medida en que resulten aplicables:

a) Comisión repetida de infracciones tributarias.

Se entenderá producida esta circunstancia cuando el sujeto infractor hubiera sido sancionado por una infracción de la misma naturaleza, ya sea leve, grave o muy grave, en virtud de resolución firme en vía administrativa dentro de los cuatro años anteriores a la comisión de la infracción.

A estos efectos se considerarán de la misma naturaleza las infracciones previstas en un mismo artículo del capítulo III de este título. No obstante, las infracciones previstas en los artículos 191, 192 y 193 de esta ley se considerarán todas ellas de la misma naturaleza.

Cuando concurra esta circunstancia, la sanción mínima se incrementará en los siguientes porcentajes, salvo que se establezca expresamente otra cosa:

Cuando el sujeto infractor hubiera sido sancionado por una infracción leve, el incremento será de cinco puntos porcentuales.

Cuando el sujeto infractor hubiera sido sancionado por una infracción grave, el incremento será de 15 puntos porcentuales.

Cuando el sujeto infractor hubiera sido sancionado por una infracción muy grave, el incremento será de 25 puntos porcentuales.

b) Perjuicio económico para la Hacienda Pública.

El perjuicio económico se determinará por el porcentaje resultante de la relación existente entre:

1.º La base de la sanción; y

2.º La cuantía total que hubiera debido ingresarse en la autoliquidación o por la adecuada declaración del tributo o el importe de la devolución inicialmente obtenida.

Cuando concurra esta circunstancia, la sanción mínima se incrementará en los siguientes porcentajes:

Cuando el perjuicio económico sea superior al 10 por ciento e inferior o igual al 25 por ciento, el incremento será de 10 puntos porcentuales.

Cuando el perjuicio económico sea superior al 25 por ciento e inferior o igual al 50 por ciento, el incremento será de 15 puntos porcentuales.

Cuando el perjuicio económico sea superior al 50 por ciento e inferior o igual al 75 por ciento, el incremento será de 20 puntos porcentuales.

Cuando el perjuicio económico sea superior al 75 por ciento, el incremento será de 25 puntos porcentuales.

c) Incumplimiento sustancial de la obligación de facturación o documentación.

Se entenderá producida esta circunstancia cuando dicho incumplimiento afecte a más del 20 por ciento del importe de las operaciones sujetas al deber de facturación en relación con el tributo u obligación tributaria y período objeto de la comprobación o investigación o cuando, como consecuencia de dicho incumplimiento, la Administración tributaria no pueda conocer el importe de las operaciones sujetas al deber de facturación.

En el supuesto previsto en el apartado 4 del artículo 201 de esta ley, se entenderá producida esta circunstancia cuando el incumplimiento afecte a más del 20 por ciento de los documentos de circulación expedidos o utilizados en el período objeto de comprobación o investigación.

d) Acuerdo o conformidad del interesado.

En los procedimientos de verificación de datos y comprobación limitada, salvo que se requiera la conformidad expresa, se entenderá producida la conformidad siempre que la liquidación resultante no sea objeto de recurso o reclamación económico-administrativa.

En el procedimiento de inspección se aplicará este criterio de graduación cuando el obligado tributario suscriba un acta con acuerdo o un acta de conformidad.

Cuando concurra esta circunstancia, la sanción que resulte de la aplicación de los criterios previstos en los párrafos anteriores de este apartado se reducirá de acuerdo con lo dispuesto en el artículo siguiente.

2\. Los criterios de graduación son aplicables simultáneamente.
```

### 0.2. Artículo 188

```text
###### Artículo 188. Reducción de las sanciones.

1\. La cuantía de las sanciones pecuniarias impuestas según los artículos 191 a 197 de esta Ley se reducirá en los siguientes porcentajes:

a) Un 65 por ciento en los supuestos de actas con acuerdo previstos en el artículo 155 de esta Ley.

b) Un 30 por ciento en los supuestos de conformidad.

3\. El importe de la sanción que deba ingresarse por la comisión de cualquier infracción, una vez aplicada, en su caso, la reducción por conformidad a la que se refiere la letra b) del apartado 1 de este artículo, se reducirá en el 40 por ciento si concurren las siguientes circunstancias:

a) Que se realice el ingreso total del importe restante de dicha sanción en el plazo del apartado 2 del artículo 62 de esta Ley o en el plazo o plazos fijados en el acuerdo de aplazamiento o fraccionamiento que la Administración Tributaria hubiera concedido con garantía de aval o certificado de seguro de caución y que el obligado al pago hubiera solicitado con anterioridad a la finalización del plazo del apartado 2 del artículo 62 de esta Ley.

b) Que no se interponga recurso o reclamación contra la liquidación o sanción.

El importe de la reducción practicada conforme a lo dispuesto en este apartado se exigirá sin más requisito que la notificación al interesado, cuando se haya interpuesto recurso o reclamación en plazo contra la liquidación o la sanción.

La reducción prevista en este apartado no será aplicable a las sanciones que procedan en los supuestos de actas con acuerdo.

<small>Se modifican los apartados 1 y 3 por el art. 13.18 de la Ley 11/2021, de 9 de julio. [Ref. BOE-A-2021-11473#ad-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-11473)</small>

<small>Téngase en cuenta, para su aplicación, la disposición transitoria primera.2 de la citada Ley.</small>

<small>Se modifican los apartados 2 a) y 3 a) por los arts. 5.13 y 5.14 de la Ley 36/2006, de 29 de noviembre. [Ref. BOE-A-2006-20843#aquinto](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-20843)</small>
```

El apartado 2 del art. 188 y el apartado 4 regulan la exigencia de la reducción practicada cuando se
recurre y la innecesariedad de un recurso independiente: son consecuencias de procedimiento, no
importes, y no tienen salida en el contrato congelado.

### 0.3. Las cinco reglas de lectura que fijan todos los valores esperados

1. **Comparaciones con porcentajes, siempre en `decimal`** (ADR 003 §3.a): el perjuicio económico y
   la incidencia del incumplimiento de facturación son cocientes de dos importes y se comparan con
   `>` y `<=` sobre la proporción exacta, nunca multiplicando un `money` por un porcentaje, que
   redondearía a céntimos antes de comparar. El denominador de todos los casos es `$10,000.00`, de
   modo que cada proporción es un decimal exacto y no hay error de división que mueva una frontera.
2. **Un porcentaje es una fracción en `[0, 1]`** (ADR 003 §3.e.2 y divergencia D-4): los campos se
   llaman `…_percentage` y no `…_percent`, así que el 50 por ciento del mínimo es `0.50`, los cinco
   puntos del art. 187.1.a) son `0.05`, los 65 puntos del art. 188.1.a) son `0.65` y un perjuicio
   del 25 por ciento se publica como `0.25`. Un módulo que devolviera la escala 0-100 tendría que
   decirlo en el nombre del campo, y estos nombres no lo dicen.
3. **Cociente con denominador cero: `Absent`, nunca `0.0`** (ADR 003 §3.e.4). «La cuantía total que
   hubiera debido ingresarse» y «el importe de las operaciones sujetas al deber de facturación» son
   los dos divisores del ticket (`zero_divisor_fields`) y con valor `$0.00` la proporción no está
   definida: la salida opcional es `Absent` y la regla que la consume no suma nada. Un `0.0`
   afirmaría un perjuicio nulo sobre una magnitud que la ley no permite calcular.
4. **Los cierres de los tramos son los del texto, y el límite pertenece al tramo inferior**
   (ADR 003 §1.2). El art. 187.1.b) es una escala de cuatro tramos con los cierres escritos
   («superior al 25 … e inferior o igual al 50», «inferior o igual al 75», «superior al 75»): el
   valor exacto del cierre cae en el tramo **inferior**, y el 10 por ciento exacto no incrementa
   porque el primer tramo empieza en «superior al 10». La letra c) usa «más del 20 por ciento», que
   es el mismo cierre estricto. Esta escala no tiene columna de «cuota íntegra» que contrastar: el
   art. 187 no es un cuadro de tipos, gradúa el mínimo del precepto tipificador, así que la
   comprobación de ADR 003 §1.2 se agota en los cuatro cierres, que este fichero prueba uno a uno.
5. **Un solo redondeo por resultado legal** (ADR 003 §3.c y §3.d). El art. 188.1 y 188.3 reducen
   *importes de la sanción*, que son importes legales (el «importe de la sanción que deba
   ingresarse»), así que la cadena `sanción → tras la primera reducción → tras el pronto pago` es de
   dos importes legales y cada uno se redondea a céntimos. Todos los casos de este fichero están
   elegidos para que los dos productos sean exactos en céntimos y la aserción no dependa de si el
   módulo redondea en cada paso o arrastra la cadena: la duda queda registrada en el cierre JSON,
   pero ningún caso la necesita para dar un valor.

## 1. Art. 187.1.a) — comisión repetida de infracciones tributarias

El supuesto exige **dos** hechos del llamador —sanción firme en vía administrativa «dentro de los
cuatro años anteriores a la comisión de la infracción» y «de la misma naturaleza»— y una magnitud
más, la clase de la sanción anterior, que fija el incremento: cinco, 15 o 25 puntos porcentuales.
«Ya sea leve, grave o muy grave» confirma que la clase anterior puede ser cualquiera de las tres y
que el incremento se aplica igualmente. El criterio se publica en `repetition_criterion_applies` y
el incremento se suma al mínimo en `graded_minimum_penalty_percentage`.

Los cuatro años son un booleano del contrato (`prior_sanction_within_four_years`): el cómputo del
plazo es del llamador y aquí se prueban sus dos valores, con la sanción anterior dentro del plazo
como `true`, que es el valor que el art. 187.1.a) manda cuando la resolución firme está «dentro» de
los cuatro años.

| Caso | Dentro de 4 años | Misma naturaleza | Clase previa | Mínimo | Cálculo | `graded_minimum_penalty_percentage` |
| :--- | :---: | :---: | :--- | ---: | :--- | ---: |
| `Repetition_Minor_Five_Points` | sí | sí | `Minor` | 0,50 | 0,50 + 0,05 | 0,55 |
| `Repetition_Serious_Fifteen_Points` | sí | sí | `Serious` | 0,50 | 0,50 + 0,15 | 0,65 |
| `Repetition_VerySerious_TwentyFive_Points` | sí | sí | `VerySerious` | 0,50 | 0,50 + 0,25 | 0,75 |
| `Repetition_Outside_Four_Years` | no | sí | `Serious` | 0,50 | solo 0,50 | 0,50 |
| `Repetition_Not_Same_Nature` | sí | no | `VerySerious` | 0,50 | solo 0,50 | 0,50 |
| `Repetition_Very_Serious_Class_Minimum` | sí | sí | `VerySerious` | 1,00 | 1,00 + 0,25 | 1,25 |
| `Repetition_Over_Fifteen_Percent_Minimum` | sí | sí | `Serious` | 0,15 | 0,15 + 0,15 | 0,30 |

En los siete casos la base de la sanción vale `$0.00` y el incumplimiento de facturación es nulo, de
modo que el mínimo graduado solo puede moverse por la letra a): el perjuicio económico es `0,00 %`
(`Present content 0.0`, porque el divisor `$10,000.00` no es cero) y no incrementa.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_Minor_Five_Points:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_Minor_Five_Points:
  # 0,50 + 0,05 = 0,55. Sanción anterior leve: «el incremento será de cinco puntos porcentuales».
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.economic_damage_percentage = Present content 0.0
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.55
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_Serious_Fifteen_Points:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_Serious_Fifteen_Points:
  # 0,50 + 0,15 = 0,65. Sanción anterior grave: «el incremento será de 15 puntos porcentuales».
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals Serious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 0.65
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_VerySerious_TwentyFive_Points:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_VerySerious_TwentyFive_Points:
  # 0,50 + 0,25 = 0,75. Sanción anterior muy grave: «el incremento será de 25 puntos porcentuales».
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 0.75
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_Outside_Four_Years:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_Outside_Four_Years:
  # Sanción firme FUERA de los cuatro años: el supuesto no se entiende producido y la clase previa
  # no se usa. 0,50 sin incremento.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Serious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_Not_Same_Nature:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_Not_Same_Nature:
  # Sanción firme dentro de los cuatro años pero de OTRA naturaleza (art. 187.1.a), párrafos 2 y 3):
  # la comisión repetida no concurre y no hay incremento.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_Very_Serious_Class_Minimum:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_Very_Serious_Class_Minimum:
  # Mínimo de la clase muy grave (art. 191.4: 100 a 150 por ciento) = 1,00; más 0,25 de la letra a)
  # = 1,25. El incremento se suma al mínimo que aporta el precepto tipificador, no al 0,50.
  definition result.minimum_penalty_percentage equals 1.00
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 1.25
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Repetition_Over_Fifteen_Percent_Minimum:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Repetition_Over_Fifteen_Percent_Minimum:
  # Mínimo del 15 por ciento (arts. 194.1 y 195.2, en la base) = 0,15; más 0,15 de la letra a) con
  # sanción previa grave = 0,30. El scope gradua el mínimo que recibe y no lo sustituye.
  definition result.minimum_penalty_percentage equals 0.15
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals Serious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 0.30
```

## 2. Art. 187.1.b) — perjuicio económico para la Hacienda Pública

El perjuicio es «el porcentaje resultante de la relación existente entre» la base de la sanción y la
cuantía total que hubiera debido ingresarse: un cociente entre dos importes, `base ÷ cuantía`. Los
cuatro tramos son los del texto y sus cierres pertenecen al tramo inferior (ADR 003 §1.2); por
debajo del 10 por ciento, y en el 10 por ciento exacto, no hay incremento, porque el primer tramo
empieza en «superior al 10 por ciento».

Con `total_amount_that_should_have_been_paid` en `$10,000.00`, cada punto de frontera es un importe
de la base:

| Tramo del texto | Cierre inferior | Cierre superior | Incremento |
| :--- | :--- | :--- | ---: |
| superior al 10 % e inferior o igual al 25 % | 10 % (excluido) | 25 % (incluido) | 0,10 |
| superior al 25 % e inferior o igual al 50 % | 25 % (excluido) | 50 % (incluido) | 0,15 |
| superior al 50 % e inferior o igual al 75 % | 50 % (excluido) | 75 % (incluido) | 0,20 |
| superior al 75 % | 75 % (excluido) | — | 0,25 |

Frontera del 10 por ciento, con la cuantía total en `$10,000.00`:

| Caso | `sanction_base` | Relación exacta | Perjuicio | Incremento | Mínimo graduado (mínimo 0,50) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Damage_Ten_Percent_Minus_One_Cent` | `$999.99` | 999,99 ÷ 10.000 = 0,099999 | 9,9999 % | 0 | 0,50 |
| `Damage_Ten_Percent` | `$1,000.00` | 1.000 ÷ 10.000 = 0,10 | 10 % | 0 (no es «superior») | 0,50 |
| `Damage_Ten_Percent_Plus_One_Cent` | `$1,000.01` | 1.000,01 ÷ 10.000 = 0,100001 | 10,0001 % | 0,10 | 0,60 |

Frontera del 25 por ciento:

| Caso | `sanction_base` | Relación exacta | Perjuicio | Incremento | Mínimo graduado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Damage_TwentyFive_Percent_Minus_One_Cent` | `$2,499.99` | 0,249999 | 24,9999 % | 0,10 | 0,60 |
| `Damage_TwentyFive_Percent` | `$2,500.00` | 0,25 | 25 % (cierre del tramo inferior) | 0,10 | 0,60 |
| `Damage_TwentyFive_Percent_Plus_One_Cent` | `$2,500.01` | 0,250001 | 25,0001 % | 0,15 | 0,65 |

Frontera del 50 por ciento:

| Caso | `sanction_base` | Relación exacta | Perjuicio | Incremento | Mínimo graduado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Damage_Fifty_Percent_Minus_One_Cent` | `$4,999.99` | 0,499999 | 49,9999 % | 0,15 | 0,65 |
| `Damage_Fifty_Percent` | `$5,000.00` | 0,50 | 50 % (cierre del tramo inferior) | 0,15 | 0,65 |
| `Damage_Fifty_Percent_Plus_One_Cent` | `$5,000.01` | 0,500001 | 50,0001 % | 0,20 | 0,70 |

Frontera del 75 por ciento:

| Caso | `sanction_base` | Relación exacta | Perjuicio | Incremento | Mínimo graduado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Damage_SeventyFive_Percent_Minus_One_Cent` | `$7,499.99` | 0,749999 | 74,9999 % | 0,20 | 0,70 |
| `Damage_SeventyFive_Percent` | `$7,500.00` | 0,75 | 75 % (cierre del tramo inferior) | 0,20 | 0,70 |
| `Damage_SeventyFive_Percent_Plus_One_Cent` | `$7,500.01` | 0,750001 | 75,0001 % | 0,25 | 0,75 |

Casos de los extremos y de los divisores del ticket:

| Caso | `sanction_base` | Cuantía total | Perjuicio | Incremento | Mínimo graduado |
| :--- | ---: | ---: | --- | ---: | ---: |
| `Damage_Base_Zero` | `$0.00` | `$10,000.00` | `Present 0.0` | 0 | 0,50 |
| `Damage_Base_One_Cent` | `$0.01` | `$10,000.00` | 0,000001 | 0 | 0,50 |
| `Damage_Base_Above_Total` | `$10,000.00` | `$5,000.00` | relación 2,0 (o 1,0 acotada) | 0,25 | 0,75 |
| `Damage_Zero_Divisor` | `$5,000.00` | `$0.00` | `Absent` | 0 | 0,50 |
| `Damage_Negative_Base` | `-$1,234.56` | `$10,000.00` | relación negativa | 0 | 0,50 |

Los dos últimos casos se prueban por lo que el texto manda y no por lo que el módulo decida en su
rama discutible:

- `Damage_Base_Above_Total`: una base mayor que la cuantía que hubiera debido ingresarse da una
  relación superior a 1. Tanto si el módulo la acota en `[0, 1]` (ADR 003 §3.e.2) como si la arrastra
  con su valor, cae en el último tramo («superior al 75 por ciento») y el incremento es el mismo
  `0,25`; por eso este caso no afirma nada sobre la salida porcentual y sí sobre el mínimo graduado.
- `Damage_Negative_Base`: un importe negativo es la clase de borde `negative_money`. La relación es
  negativa, de modo que no es «superior al 10 por ciento» en ninguna de las dos lecturas posibles y
  el incremento es `0`; el mínimo graduado tampoco se mueve.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Ten_Percent_Minus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Ten_Percent_Minus_One_Cent:
  # 999,99 ÷ 10.000 = 0,099999 = 9,9999 % ≤ 10 %: el primer tramo exige «superior al 10 por
  # ciento», así que no hay incremento y el mínimo se queda en 0,50.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $999.99
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Ten_Percent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Ten_Percent:
  # 1.000,00 ÷ 10.000,00 = 0,10 exacto = 10 %. El texto dice «superior al 10 por ciento»: el valor
  # exacto queda fuera del primer tramo y no incrementa (ADR 003 §1.1).
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.economic_damage_percentage = Present content 0.10
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Ten_Percent_Plus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Ten_Percent_Plus_One_Cent:
  # 1.000,01 ÷ 10.000,00 = 0,100001 = 10,0001 % > 10 % y ≤ 25 %: 0,50 + 0,10 = 0,60.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $1,000.01
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.60
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_TwentyFive_Percent_Minus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_TwentyFive_Percent_Minus_One_Cent:
  # 2.499,99 ÷ 10.000,00 = 0,249999 = 24,9999 %: primer tramo (> 10 % y ≤ 25 %), 0,50 + 0,10 = 0,60.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $2,499.99
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.60
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_TwentyFive_Percent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_TwentyFive_Percent:
  # 2.500,00 ÷ 10.000,00 = 0,25 exacto = 25 %. «Inferior o igual al 25 por ciento»: el cierre
  # pertenece al tramo inferior (ADR 003 §1.2), así que el incremento sigue siendo 0,10.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $2,500.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.economic_damage_percentage = Present content 0.25
  assertion result.graded_minimum_penalty_percentage = 0.60
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_TwentyFive_Percent_Plus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_TwentyFive_Percent_Plus_One_Cent:
  # 2.500,01 ÷ 10.000,00 = 0,250001 = 25,0001 % > 25 % y ≤ 50 %: 0,50 + 0,15 = 0,65.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $2,500.01
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.65
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Fifty_Percent_Minus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Fifty_Percent_Minus_One_Cent:
  # 4.999,99 ÷ 10.000,00 = 0,499999 = 49,9999 %: tramo (> 25 % y ≤ 50 %), 0,50 + 0,15 = 0,65.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $4,999.99
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.65
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Fifty_Percent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Fifty_Percent:
  # 5.000,00 ÷ 10.000,00 = 0,50 exacto = 50 %: «inferior o igual al 50 por ciento» cierra el segundo
  # tramo con el valor exacto dentro, 0,50 + 0,15 = 0,65.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $5,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.economic_damage_percentage = Present content 0.50
  assertion result.graded_minimum_penalty_percentage = 0.65
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Fifty_Percent_Plus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Fifty_Percent_Plus_One_Cent:
  # 5.000,01 ÷ 10.000,00 = 0,500001 = 50,0001 % > 50 % y ≤ 75 %: 0,50 + 0,20 = 0,70.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $5,000.01
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.70
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_SeventyFive_Percent_Minus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_SeventyFive_Percent_Minus_One_Cent:
  # 7.499,99 ÷ 10.000,00 = 0,749999 = 74,9999 %: tramo (> 50 % y ≤ 75 %), 0,50 + 0,20 = 0,70.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $7,499.99
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.70
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_SeventyFive_Percent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_SeventyFive_Percent:
  # 7.500,00 ÷ 10.000,00 = 0,75 exacto = 75 %: el cierre cae en el tercer tramo («inferior o igual
  # al 75 por ciento»), 0,50 + 0,20 = 0,70, y NO en el cuarto, que empieza en «superior al 75».
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $7,500.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.economic_damage_percentage = Present content 0.75
  assertion result.graded_minimum_penalty_percentage = 0.70
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_SeventyFive_Percent_Plus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_SeventyFive_Percent_Plus_One_Cent:
  # 7.500,01 ÷ 10.000,00 = 0,750001 = 75,0001 % > 75 %: último tramo, 0,50 + 0,25 = 0,75.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $7,500.01
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.75
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Base_Zero:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Base_Zero:
  # Base 0,00 sobre cuantía 10.000,00: la relación existe y vale 0,0 (el divisor no es cero), así que
  # la salida es Present content 0.0 y no Absent. No incrementa.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.economic_damage_percentage = Present content 0.0
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Base_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Base_One_Cent:
  # Extremo superior del umbral $0 de la base: 0,01 ÷ 10.000,00 = 0,000001 = 0,0001 %, muy por
  # debajo del 10 por ciento; el perjuicio existe pero no gradua. 0,50.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.01
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Base_Above_Total:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Base_Above_Total:
  # 10.000,00 ÷ 5.000,00 = 2,0. El texto no acota la relación, pero cualquier lectura cae en el
  # último tramo («superior al 75 por ciento»): 0,50 + 0,25 = 0,75. No se afirma nada sobre la salida
  # porcentual, que es donde las dos lecturas (2,0 o 1,0 acotada) discreparían.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $10,000.00
  definition result.total_amount_that_should_have_been_paid equals $5,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.75
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Zero_Divisor:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Zero_Divisor:
  # Cuantía total $0,00: el perjuicio no está definido por el texto y la salida es Absent, no 0.0
  # (ADR 003 §3.e.4). Sin proporción no hay tramo y el mínimo se queda en 0,50.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $5,000.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.economic_damage_percentage = Absent
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Damage_Negative_Base:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Damage_Negative_Base:
  # Clase de borde negative_money: base -1.234,56 ÷ 10.000,00 da una relación negativa, que no es
  # «superior al 10 por ciento» ni acotada en [0, 1] ni arrastrada con su signo. Incremento 0 y
  # mínimo 0,50.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals -$1,234.56
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

## 3. Art. 187.1.c) — incumplimiento sustancial de la obligación de facturación

La letra c) define **cuándo** el incumplimiento es sustancial, con dos ramas alternativas: que afecte
a «más del 20 por ciento» del importe de las operaciones sujetas, o que la Administración «no pueda
conocer» ese importe. Esta última entra como hecho del llamador y basta por sí sola, aunque la
incidencia calculada sea nula.

La letra c) **no fija incremento en puntos**. Los dos únicos incrementos con porcentaje escrito en el
art. 187.1 son los de las letras a) y b) («Cuando concurra esta circunstancia, la sanción mínima se
incrementará en los siguientes porcentajes»); la letra c) cierra con la definición y pasa a la d),
que reduce y no incrementa. Leído con el encabezado del apartado 1 —«se graduarán **exclusivamente**
conforme a los siguientes criterios»—, un incumplimiento sustancial de facturación no puede mover el
mínimo por una cifra que el texto no escribe, así que todos los casos de esta sección afirman el
mínimo graduado en `0,50`. La discrepancia con el campo interno `invoicing_increase` del contrato
congelado queda registrada como duda del cierre JSON.

| Caso | `invoicing_breach_affected_amount` | Operaciones | Incidencia | ¿No puede conocerlo la AEAT? | `invoicing_breach_is_substantial` | Mínimo graduado |
| :--- | ---: | ---: | ---: | :---: | :---: | ---: |
| `Invoicing_Twenty_Percent_Minus_One_Cent` | `$1,999.99` | `$10,000.00` | 0,199999 | no | `false` | 0,50 |
| `Invoicing_Twenty_Percent` | `$2,000.00` | `$10,000.00` | 0,20 exacto | no | `false` («más del 20 %») | 0,50 |
| `Invoicing_Twenty_Percent_Plus_One_Cent` | `$2,000.01` | `$10,000.00` | 0,200001 | no | `true` | 0,50 |
| `Invoicing_Thirty_Percent` | `$3,000.00` | `$10,000.00` | 0,30 | no | `true` | 0,50 |
| `Invoicing_Administration_Cannot_Know` | `$0.00` | `$10,000.00` | 0,0 | sí | `true` | 0,50 |
| `Invoicing_Zero_Operations` | `$0.00` | `$0.00` | `Absent` | no | `false` | 0,50 |
| `Invoicing_Zero_Operations_With_Affected` | `$1,000.00` | `$0.00` | `Absent` | no | `false` | 0,50 |
| `Invoicing_Negative_Affected` | `-$1,234.56` | `$10,000.00` | negativa | no | `false` | 0,50 |

Las tres fronteras del 20 por ciento están en las tres primeras filas; el 20 por ciento exacto queda
fuera porque el texto dice «más del 20 por ciento» (ADR 003 §1.1). `Invoicing_Zero_Operations` y
`Invoicing_Zero_Operations_With_Affected` son los dos valores del divisor
`operations_subject_to_invoicing_duty_amount` a `$0.00` (`zero_divisor_fields` del fragmento): sin
denominador la incidencia es `Absent` y la salida booleana es `false`, nunca `0.0` afirmando una
incidencia nula (ADR 003 §3.e.4). `Invoicing_Negative_Affected` es la clase `negative_money` en este
otro divisor: un importe afectado negativo no supera un umbral positivo.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Twenty_Percent_Minus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Twenty_Percent_Minus_One_Cent:
  # 1.999,99 ÷ 10.000,00 = 0,199999 = 19,9999 %: no supera el 20 por ciento.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $1,999.99
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Twenty_Percent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Twenty_Percent:
  # 2.000,00 ÷ 10.000,00 = 0,20 exacto = 20 %. El texto dice «más del 20 por ciento», así que el
  # valor exacto NO es incumplimiento sustancial (ADR 003 §1.1).
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $2,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Twenty_Percent_Plus_One_Cent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Twenty_Percent_Plus_One_Cent:
  # 2.000,01 ÷ 10.000,00 = 0,200001 = 20,0001 % > 20 %: el incumplimiento es sustancial. La letra
  # c) no fija puntos de incremento, así que el mínimo graduado sigue en 0,50.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $2,000.01
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Thirty_Percent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Thirty_Percent:
  # 3.000,00 ÷ 10.000,00 = 0,30: incumplimiento sustancial y, sin la letra a) ni la b), el mínimo
  # sigue siendo el del precepto tipificador. El art. 187.1 «gradúa exclusivamente» con los
  # porcentajes que escribe, y la letra c) no escribe ninguno.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $3,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Administration_Cannot_Know:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Administration_Cannot_Know:
  # Segunda rama de la letra c): aunque la incidencia calculada sea 0,0 (afectado $0,00), la
  # Administración no puede conocer el importe de las operaciones y el incumplimiento YA es
  # sustancial. Las dos ramas son alternativas.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals true
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Zero_Operations:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Zero_Operations:
  # Divisor a $0,00 (operations_subject_to_invoicing_duty_amount): incidencia Absent. Sin la rama
  # del conocimiento de la Administración, el incumplimiento no es sustancial y el mínimo no se
  # mueve (ADR 003 §3.e.4: no se inventa una incidencia 0,0).
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Zero_Operations_With_Affected:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Zero_Operations_With_Affected:
  # Divisor a $0,00 con importe afectado positivo: la incidencia sigue sin estar definida (no es
  # infinita ni 1,0) y, sin la rama del conocimiento, el incumplimiento no es sustancial.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $1,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Invoicing_Negative_Affected:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Invoicing_Negative_Affected:
  # Clase de borde negative_money: importe afectado -1.234,56 sobre operaciones 10.000,00 da una
  # incidencia negativa, que no es «más del 20 por ciento» en ninguna lectura.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals -$1,234.56
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

## 4. Art. 187.1.d) — acuerdo o conformidad del interesado

La letra d) no incrementa: su último párrafo remite al artículo siguiente, que reduce. Lo que este
*scope* publica es la concurrencia del criterio en `reduction_criterion_applies`, que es la
disyunción de los dos hechos que el texto nombra —«suscriba un acta con acuerdo o un acta de
conformidad»—. La conformidad tácita de los procedimientos de verificación de datos y comprobación
limitada entra ya calificada por el llamador en `conformity_of_the_interested_party`.

| Caso | Acta con acuerdo | Conformidad | `reduction_criterion_applies` | Mínimo graduado |
| :--- | :---: | :---: | :---: | ---: |
| `Reduction_Criterion_Agreement` | sí | no | `true` | 0,50 |
| `Reduction_Criterion_Conformity` | no | sí | `true` | 0,50 |
| `Reduction_Criterion_Absent` | no | no | `false` | 0,50 |
| `Reduction_Criterion_Both` | sí | sí | `true` | 0,50 |

`Reduction_Criterion_Both` afirma solo la concurrencia del criterio, que es una disyunción en el
texto y no cambia de valor con las dos ramas ciertas; qué porcentaje del art. 188.1 se aplica cuando
concurren las dos es una duda abierta del cierre, porque el apartado 1 enumera dos letras sin regla
de prelación.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Agreement:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Agreement:
  # Art. 187.1.d) y 188.1.a): acta con acuerdo. El criterio concurre y el mínimo no se mueve (la
  # letra d) remite al art. 188, que reduce).
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  assertion result.reduction_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Conformity:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Conformity:
  # Art. 187.1.d) y 188.1.b): acta de conformidad (o conformidad tácita ya calificada por el
  # llamador). Criterio concurrente, mínimo intacto.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  assertion result.reduction_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Absent:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Absent:
  # Sin acta con acuerdo ni conformidad: el criterio de la letra d) no concurre y el art. 188.1 no
  # tiene por qué reducir.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.reduction_criterion_applies = false
  assertion result.graded_minimum_penalty_percentage = 0.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Both:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Reduction_Criterion_Both:
  # Las dos ramas de la letra d) a la vez: el criterio concurre igualmente («acta con acuerdo o un
  # acta de conformidad»), y el mínimo no se mueve en ningún caso.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals true
  assertion result.reduction_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 0.50
```

## 5. Art. 187.2 — los criterios son aplicables simultáneamente

El apartado 2 cierra el artículo con una sola frase y sin excepciones: «Los criterios de graduación
son aplicables simultáneamente». Los incrementos de las letras a) y b) se **suman** al mínimo del
precepto tipificador, en `decimal`, sin orden ni tope, y la letra c) no aporta puntos (sección 3).

| Caso | Mínimo | Letra a) | Perjuicio | Letra c) | Cálculo | `graded_minimum_penalty_percentage` |
| :--- | ---: | ---: | ---: | :---: | :--- | ---: |
| `Simultaneous_Repetition_And_Damage` | 0,50 | 0,15 (`Serious`) | 50 % → 0,15 | no | 0,50 + 0,15 + 0,15 | 0,80 |
| `Simultaneous_All_Criteria` | 0,50 | 0,05 (`Minor`) | 80 % → 0,25 | sí (0,00) | 0,50 + 0,05 + 0,25 + 0,00 | 0,80 |
| `Simultaneous_Very_Serious_Maximum` | 1,00 | 0,25 (`VerySerious`) | 75,0001 % → 0,25 | no | 1,00 + 0,25 + 0,25 | 1,50 |
| `Simultaneous_No_Criterion` | 0,15 | 0,00 | 0 % | no | 0,15 | 0,15 |

En `Simultaneous_All_Criteria` la base es `$8,000.00` sobre `$10,000.00` (0,80 → último tramo, 0,25)
y el incumplimiento de facturación afecta a `$3,000.00` de `$10,000.00` (0,30, sustancial), de modo
que las tres letras concurren y solo dos suman. `Simultaneous_Very_Serious_Maximum` cae justo en el
1,50 del máximo de la clase muy grave: si el módulo acotara el mínimo graduado al máximo de la clase,
el resultado no cambiaría, así que el caso no depende de esa decisión.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Simultaneous_Repetition_And_Damage:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Simultaneous_Repetition_And_Damage:
  # 0,50 + 0,15 (comisión repetida, sanción previa grave) + 0,15 (perjuicio 5.000,00 ÷ 10.000,00 =
  # 0,50, tramo «superior al 25 e inferior o igual al 50») = 0,80. Art. 187.2: se aplican a la vez.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals Serious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $5,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.economic_damage_percentage = Present content 0.50
  assertion result.graded_minimum_penalty_percentage = 0.80
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Simultaneous_All_Criteria:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Simultaneous_All_Criteria:
  # 0,50 + 0,05 (repetida, previa leve) + 0,25 (8.000,00 ÷ 10.000,00 = 0,80 > 0,75) + 0,00 (la
  # letra c) no fija puntos, aunque el 3.000,00 ÷ 10.000,00 = 0,30 sea sustancial) = 0,80.
  definition result.minimum_penalty_percentage equals 0.50
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $8,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $3,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.invoicing_breach_is_substantial = true
  assertion result.graded_minimum_penalty_percentage = 0.80
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Simultaneous_Very_Serious_Maximum:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Simultaneous_Very_Serious_Maximum:
  # 1,00 (mínimo de la clase muy grave) + 0,25 (repetida, previa muy grave) + 0,25 (7.500,01 ÷
  # 10.000,00 = 0,750001 > 0,75) = 1,50.
  definition result.minimum_penalty_percentage equals 1.00
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.prior_infringement_same_nature equals true
  definition result.sanction_base equals $7,500.01
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 1.50
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Simultaneous_No_Criterion:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation
scope Test_Oracle_Lgt_W6SAN07_Simultaneous_No_Criterion:
  # Ningún criterio concurrente: el mínimo graduado es exactamente el que entrega el llamador
  # (0,15, arts. 194.1 y 195.2). El módulo no añade ni quita nada.
  definition result.minimum_penalty_percentage equals 0.15
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_sanction_class equals Minor
  definition result.prior_infringement_same_nature equals false
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = false
  assertion result.reduction_criterion_applies = false
  assertion result.economic_damage_percentage = Present content 0.0
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 0.15
```

## 6. Art. 188.1 — reducción por actas con acuerdo (65 %) y por conformidad (30 %)

El apartado 1 fija dos porcentajes sobre «la cuantía de las sanciones pecuniarias impuestas según
los artículos 191 a 197»: un 65 por ciento en los supuestos de actas con acuerdo y un 30 por ciento
en los de conformidad. El *scope* publica el porcentaje aplicable en `first_reduction_percentage` y
el importe resultante en `amount_after_first_reduction`; sin acta con acuerdo ni conformidad no hay
reducción y el porcentaje es `0.0`.

| Caso | Sanción | Acta con acuerdo | Conformidad | `first_reduction_percentage` | Cálculo | `amount_after_first_reduction` |
| :--- | ---: | :---: | :---: | ---: | :--- | ---: |
| `First_Reduction_Agreement_SixtyFive` | `$10,000.00` | sí | no | 0,65 | 10.000 × (1 − 0,65) = 3.500 | `$3,500.00` |
| `First_Reduction_Conformity_Thirty` | `$10,000.00` | no | sí | 0,30 | 10.000 × (1 − 0,30) = 7.000 | `$7,000.00` |
| `First_Reduction_None` | `$10,000.00` | no | no | 0,00 | 10.000 × 1 = 10.000 | `$10,000.00` |
| `First_Reduction_Conformity_With_Cents` | `$1,234.50` | no | sí | 0,30 | 1.234,50 × 0,70 = 864,15 | `$864.15` |
| `First_Reduction_Zero_Amount` | `$0.00` | no | sí | 0,30 | 0,00 × 0,70 = 0,00 | `$0.00` |
| `First_Reduction_Negative_Amount` | `-$1,234.56` | no | sí | 0,30 | solo el porcentaje del texto | (no se afirma) |

`First_Reduction_Negative_Amount` es la clase `negative_money` del *scope* de reducciones: se afirma
solo el porcentaje, que el texto fija sin ambigüedad, y no el importe, porque un importe de sanción
negativo está fuera del dominio del llamador y el ADR 003 §4.1 (suelo `$0` en las deducciones en
cuota) y la conservación del signo del ADR 023 §2 darían valores distintos. La duda queda en el
cierre JSON en lugar de fijar una cifra que el texto no manda.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Agreement_SixtyFive:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Agreement_SixtyFive:
  # 65 % de actas con acuerdo (art. 188.1.a): 10.000,00 × (1 − 0,65) = 3.500,00. Sin pronto pago,
  # el importe final es el de la primera reducción.
  definition result.sanction_amount equals $10,000.00
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 0.65
  assertion result.amount_after_first_reduction = $3,500.00
  assertion result.prompt_payment_reduction_percentage = 0.0
  assertion result.reduced_sanction_amount = $3,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Conformity_Thirty:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Conformity_Thirty:
  # 30 % de conformidad (art. 188.1.b): 10.000,00 × (1 − 0,30) = 7.000,00.
  definition result.sanction_amount equals $10,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 0.30
  assertion result.amount_after_first_reduction = $7,000.00
  assertion result.prompt_payment_reduction_percentage = 0.0
  assertion result.reduced_sanction_amount = $7,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_First_Reduction_None:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_First_Reduction_None:
  # Ni acta con acuerdo ni conformidad: el apartado 1 no reduce y el porcentaje es 0,0. La sanción
  # queda intacta.
  definition result.sanction_amount equals $10,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 0.0
  assertion result.amount_after_first_reduction = $10,000.00
  assertion result.prompt_payment_reduction_percentage = 0.0
  assertion result.reduced_sanction_amount = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Conformity_With_Cents:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Conformity_With_Cents:
  # 1.234,50 × (1 − 0,30) = 864,15 exacto en céntimos: el producto no deja fracción y el caso no
  # depende de cómo se redondee.
  definition result.sanction_amount equals $1,234.50
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 0.30
  assertion result.amount_after_first_reduction = $864.15
  assertion result.reduced_sanction_amount = $864.15
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Zero_Amount:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Zero_Amount:
  # Sanción de $0,00 con conformidad: el porcentaje del texto se aplica igual (0,30) y los dos
  # importes son cero. $0,00 aquí no es divisor: no hay cociente en el art. 188.
  definition result.sanction_amount equals $0.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 0.30
  assertion result.amount_after_first_reduction = $0.00
  assertion result.prompt_payment_reduction_percentage = 0.40
  assertion result.reduced_sanction_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Negative_Amount:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_First_Reduction_Negative_Amount:
  # Clase de borde negative_money: sanción de -$1,234.56 con conformidad. Se afirma el porcentaje
  # (0,30, art. 188.1.b) y no el importe, porque el texto no regula una sanción negativa y las dos
  # lecturas posibles (conservar el signo o acotar en $0) discreparían.
  definition result.sanction_amount equals -$1,234.56
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 0.30
  assertion result.prompt_payment_reduction_percentage = 0.0
```

## 7. Art. 188.3 — reducción por pronto pago (40 %) y la prelación que cierra el artículo

El apartado 3 reduce «el importe de la sanción que deba ingresarse … **una vez aplicada, en su caso**,
la reducción por conformidad a la que se refiere la letra b) del apartado 1» en el 40 por ciento, con
dos condiciones del llamador (ingreso total en el plazo del art. 62.2 y ausencia de recurso o
reclamación). De ahí salen las tres consecuencias que este fichero prueba:

1. **La base del 40 por ciento es el importe tras la conformidad**, no la sanción original: con
   `$10,000.00` y conformidad, 10.000 × 0,70 = 7.000 y 7.000 × 0,60 = 4.200.
2. **El 40 por ciento se aplica aunque no haya conformidad** («en su caso»): con `$10,000.00` sin
   reducción previa, 10.000 × 0,60 = 6.000.
3. **«La reducción prevista en este apartado no será aplicable a las sanciones que procedan en los
   supuestos de actas con acuerdo»** (último párrafo del 188.3). Es la prelación expresa del
   artículo y se modela como excepción, no como una comparación escondida: con acta con acuerdo y
   pronto pago a la vez, el porcentaje del pronto pago es `0.0` y el importe se queda en el de la
   reducción del 65 por ciento.

| Caso | Sanción | Acta con acuerdo | Conformidad | Pronto pago | `first_reduction_percentage` | `amount_after_first_reduction` | `prompt_payment_reduction_percentage` | `reduced_sanction_amount` |
| :--- | ---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: |
| `Prompt_Payment_After_Conformity` | `$10,000.00` | no | sí | sí | 0,30 | `$7,000.00` | 0,40 | `$4,200.00` |
| `Prompt_Payment_Without_Conformity` | `$10,000.00` | no | no | sí | 0,00 | `$10,000.00` | 0,40 | `$6,000.00` |
| `Prompt_Payment_Excluded_By_Agreement` | `$10,000.00` | sí | no | sí | 0,65 | `$3,500.00` | 0,00 | `$3,500.00` |
| `Prompt_Payment_With_Cents` | `$1,234.50` | no | sí | sí | 0,30 | `$864.15` | 0,40 | `$518.49` |

`Prompt_Payment_With_Cents` se elige con producto exacto en los dos pasos: 1.234,50 × 0,70 = 864,15 y
864,15 × 0,60 = 518,49, de modo que redondear en cada paso o arrastrar la cadena da lo mismo
(1.234,50 × 0,42 = 518,49).

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_After_Conformity:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_After_Conformity:
  # 10.000,00 × (1 − 0,30) = 7.000,00 y 7.000,00 × (1 − 0,40) = 4.200,00. El 40 por ciento del
  # art. 188.3 se aplica «una vez aplicada … la reducción por conformidad».
  definition result.sanction_amount equals $10,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 0.30
  assertion result.amount_after_first_reduction = $7,000.00
  assertion result.prompt_payment_reduction_percentage = 0.40
  assertion result.reduced_sanction_amount = $4,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_Without_Conformity:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_Without_Conformity:
  # «una vez aplicada, en su caso, la reducción por conformidad»: sin conformidad no hay primera
  # reducción y el 40 por ciento se aplica sobre la sanción íntegra: 10.000,00 × 0,60 = 6.000,00.
  definition result.sanction_amount equals $10,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 0.0
  assertion result.amount_after_first_reduction = $10,000.00
  assertion result.prompt_payment_reduction_percentage = 0.40
  assertion result.reduced_sanction_amount = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_Excluded_By_Agreement:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_Excluded_By_Agreement:
  # Último párrafo del art. 188.3: «La reducción prevista en este apartado no será aplicable a las
  # sanciones que procedan en los supuestos de actas con acuerdo». Con las dos circunstancias, el
  # pronto pago no reduce y el importe se queda en 10.000,00 × (1 − 0,65) = 3.500,00.
  definition result.sanction_amount equals $10,000.00
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 0.65
  assertion result.amount_after_first_reduction = $3,500.00
  assertion result.prompt_payment_reduction_percentage = 0.0
  assertion result.reduced_sanction_amount = $3,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_With_Cents:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction
scope Test_Oracle_Lgt_W6SAN07_Prompt_Payment_With_Cents:
  # 1.234,50 × 0,70 = 864,15 y 864,15 × 0,60 = 518,49; la cadena exacta 1.234,50 × 0,42 = 518,49
  # da lo mismo, así que el caso no depende del punto de redondeo.
  definition result.sanction_amount equals $1,234.50
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 0.30
  assertion result.amount_after_first_reduction = $864.15
  assertion result.prompt_payment_reduction_percentage = 0.40
  assertion result.reduced_sanction_amount = $518.49
```

## 8. Cobertura de los umbrales y de las clases de borde del ticket

Los umbrales del fragmento son porcentajes, no importes: la frontera se construye con el importe que
la produce sobre un denominador fijo de `$10,000.00`, y cada umbral `u` lleva sus tres literales
`u - 0,01`, `u` y `u + 0,01`.

| Umbral del backlog | Artículo | Casos `u - 0,01` / `u` / `u + 0,01` |
| :--- | :--- | :--- |
| 10 % | 187.1.b) | `Damage_Ten_Percent_Minus_One_Cent` / `Damage_Ten_Percent` / `Damage_Ten_Percent_Plus_One_Cent` |
| 25 % | 187.1.b) | `Damage_TwentyFive_Percent_Minus_One_Cent` / `Damage_TwentyFive_Percent` / `Damage_TwentyFive_Percent_Plus_One_Cent` |
| 50 % | 187.1.b) | `Damage_Fifty_Percent_Minus_One_Cent` / `Damage_Fifty_Percent` / `Damage_Fifty_Percent_Plus_One_Cent` |
| 75 % | 187.1.b) | `Damage_SeventyFive_Percent_Minus_One_Cent` / `Damage_SeventyFive_Percent` / `Damage_SeventyFive_Percent_Plus_One_Cent` |
| 20 % | 187.1.c) | `Invoicing_Twenty_Percent_Minus_One_Cent` / `Invoicing_Twenty_Percent` / `Invoicing_Twenty_Percent_Plus_One_Cent` |
| 5 puntos porcentuales | 187.1.a) | `Repetition_Minor_Five_Points` (valor exacto del incremento) |
| 15 puntos porcentuales | 187.1.a) | `Repetition_Serious_Fifteen_Points` (valor exacto del incremento) |
| 25 puntos porcentuales | 187.1.a) | `Repetition_VerySerious_TwentyFive_Points` (valor exacto del incremento) |
| 65 % | 188.1.a) | `First_Reduction_Agreement_SixtyFive`, `Prompt_Payment_Excluded_By_Agreement` |
| 30 % | 188.1.b) | `First_Reduction_Conformity_Thirty`, `Prompt_Payment_After_Conformity` |
| 40 % | 188.3 | `Prompt_Payment_After_Conformity`, `Prompt_Payment_Without_Conformity` |

Clases de entrada declaradas por el ticket (`edge_classes_strict: true`):

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `Damage_Negative_Base` (`-$1,234.56`), `Invoicing_Negative_Affected` (`-$1,234.56`), `First_Reduction_Negative_Amount` (`-$1,234.56`) |
| `zero_divisor` | `Damage_Zero_Divisor` (`total_amount_that_should_have_been_paid` a `$0.00`), `Invoicing_Zero_Operations` y `Invoicing_Zero_Operations_With_Affected` (`operations_subject_to_invoicing_duty_amount` a `$0.00`), y la base de la sanción a `$0.00` en los casos de las letras a), c) y d) |

La clase `$0` del importe se prueba en sus dos extremos donde el texto la admite: base `$0.00` en
`Damage_Base_Zero` y `$0.01` en `Damage_Base_One_Cent`. El ticket no declara listas ni fechas, así
que `empty_and_singleton_list` y `boundary_dates` no tienen evidencia en este fichero porque el
contrato congelado no tiene entradas de esos dos tipos.
