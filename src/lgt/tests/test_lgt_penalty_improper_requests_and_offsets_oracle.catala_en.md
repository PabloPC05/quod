> Using Lgt_penalty_improper_requests_and_offsets
> Using Lgt_penalty_common_rules

# Tests (Oracle) — W6-SAN-05 Solicitud indebida de devoluciones y beneficios y partidas improcedentes (arts. 194 y 195)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 194 en las líneas 3934-3946 y artículo 195 en
las líneas 3948-3960.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`f3d2be2a3061c0588d945c084f85bfdbeff10af0fffca01e6ec2845c04b79897`. Los tres *scopes* del ticket
son `LgtPenaltyImproperRefundRequest`, `LgtPenaltyImproperBenefitRequest` y `LgtPenaltyImproperItems`,
y todos los escenarios de este fichero se declaran con el prefijo `Test_W6SAN05_`.

## 0. Texto fijado que se aplica

```text
###### Artículo 194. Infracción tributaria por solicitar indebidamente devoluciones, beneficios o incentivos fiscales.

1\. Constituye infracción tributaria solicitar indebidamente devoluciones derivadas de la normativa de cada tributo mediante la omisión de datos relevantes o la inclusión de datos falsos en autoliquidaciones, comunicaciones de datos o solicitudes, sin que las devoluciones se hayan obtenido.

La infracción tributaria prevista en este apartado será grave.

La base de la sanción será la cantidad indebidamente solicitada.

La sanción consistirá en multa pecuniaria proporcional del 15 por ciento.

2\. Asimismo, constituye infracción tributaria solicitar indebidamente beneficios o incentivos fiscales mediante la omisión de datos relevantes o la inclusión de datos falsos siempre que, como consecuencia de dicha conducta, no proceda imponer al mismo sujeto sanción por alguna de las infracciones previstas en los artículos 191, 192 ó 195 de esta ley, o en el primer apartado de este artículo.

La infracción tributaria prevista en este apartado será grave y se sancionará con multa pecuniaria fija de 300 euros.
```

```text
###### Artículo 195. Infracción tributaria por determinar o acreditar improcedentemente partidas positivas o negativas o créditos tributarios aparentes.

1\. Constituye infracción tributaria determinar o acreditar improcedentemente partidas positivas o negativas o créditos tributarios a compensar o deducir en la base o en la cuota de declaraciones futuras, propias o de terceros.

También se incurre en esta infracción cuando se declare incorrectamente la renta neta, las cuotas repercutidas, las cantidades o cuotas a deducir o los incentivos fiscales de un período impositivo sin que se produzca falta de ingreso u obtención indebida de devoluciones por haberse compensado en un procedimiento de comprobación o investigación cantidades pendientes de compensación, deducción o aplicación.

La infracción tributaria prevista en este artículo será grave.

La base de la sanción será el importe de las cantidades indebidamente determinadas o acreditadas. En el supuesto previsto en el segundo párrafo de este apartado, se entenderá que la cantidad indebidamente determinada o acreditada es el incremento de la renta neta o de las cuotas repercutidas, o la minoración de las cantidades o cuotas a deducir o de los incentivos fiscales, del período impositivo.

2\. La sanción consistirá en multa pecuniaria proporcional del 15 por ciento si se trata de partidas a compensar o deducir en la base imponible, o del 50 por ciento si se trata de partidas a deducir en la cuota o de créditos tributarios aparentes.

3\. Las sanciones impuestas conforme a lo previsto en este artículo serán deducibles en la parte proporcional correspondiente de las que pudieran proceder por las infracciones cometidas ulteriormente por el mismo sujeto infractor como consecuencia de la compensación o deducción de los conceptos aludidos, sin que el importe a deducir pueda exceder de la sanción correspondiente a dichas infracciones.
```

Las tres clases del art. 183.2 («leves, graves y muy graves») llegan a este fichero por la
enumeración `LgtInfringementClass` de `Lgt_penalty_common_rules` (`Minor` / `Serious` /
`VerySerious`), que el módulo importa cualificado (ADR 019 §2). Los tres artículos de este ticket
califican su infracción como **grave**, y solo grave: ni el art. 194 ni el art. 195 admiten la
calificación leve ni la muy grave, de modo que `infringement_class` vale `Serious` en todos los
casos en que el precepto califica una infracción.

Los porcentajes se publican como fracciones `decimal` (`0.15` y `0.50`), no como importes: el
producto sobre la base lo hace el consumidor con **un único** producto (ADR 003 §3.d y §3.e.2), y
por eso este fichero comprueba la fracción y la base por separado, y en el comentario de cada caso
deja el producto hecho a mano. La multa fija del art. 194.2 es el literal `$300.00` del texto —«300
euros»—, sin prorrateo y sin escalado.

## 1. `LgtPenaltyImproperRefundRequest`: art. 194.1

El apartado tipifica la conducta con dos hechos y una ausencia, y los tres son condición:

1. «solicitar indebidamente devoluciones … mediante la **omisión de datos relevantes o la inclusión
   de datos falsos**»: es el booleano `relevant_data_omitted_or_false_data_included`.
2. «**sin que las devoluciones se hayan obtenido**»: es la negación del booleano
   `refund_actually_obtained`. Si la devolución se obtuvo, el terreno es el del art. 193 y no el de
   este apartado, así que la conjunción de los dos hechos y la ausencia es la única lectura posible
   de `infringement_exists`.

De ahí las cuatro combinaciones de los dos booleanos, con tres resultados negativos y uno positivo:

| Caso | Datos omitidos o falsos | Devolución obtenida | `infringement_exists` |
| :--- | :---: | :---: | :---: |
| `Refund_Truthful_Not_Obtained` | `false` | `false` | `false` |
| `Refund_Truthful_Obtained` | `false` | `true` | `false` |
| `Refund_False_Obtained` | `true` | `true` | `false` |
| `Refund_False_Not_Obtained` | `true` | `false` | `true` |

Las tres salidas restantes solo se afirman en la rama en que la infracción existe, porque el
apartado no dice qué contienen cuando no existe: «La base de la sanción será la cantidad
indebidamente solicitada» y «multa pecuniaria proporcional del 15 por ciento» describen la sanción
de la infracción tipificada, no el resultado de un expediente sin infracción. Afirmar aquí `$0.00`
o el importe solicitado en las ramas negativas sería inventar el contrato, y por eso queda como duda
abierta en el cierre del ticket.

Frontera del importe de `$300.00` y del suelo de la base, con `refund_actually_obtained` en `false`
y datos omitidos o falsos en `true`. El art. 194.1 **no fija mínimo** —su base es «la cantidad
indebidamente solicitada», sea cual sea—, de modo que el vecindario de los 300 euros del art. 194.2
se prueba aquí para dejar escrito que la multa fija del apartado 2 no se filtra como suelo al
apartado 1:

| Caso | `improperly_requested_refund_amount` | `sanction_base` | 15 % a mano |
| :--- | ---: | ---: | ---: |
| `Refund_Amount_Zero` | `$0.00` | `$0.00` | `$0.00` |
| `Refund_Amount_One_Cent` | `$0.01` | `$0.01` | `$0.0015` |
| `Refund_Amount_299_99` | `$299.99` | `$299.99` | `$44.9985` |
| `Refund_Amount_300` | `$300.00` | `$300.00` | `$45.00` |
| `Refund_Amount_300_01` | `$300.01` | `$300.01` | `$45.0015` |
| `Refund_Amount_Minus_One_Cent` | `-$0.01` | `-$0.01` | `-$0.0015` |
| `Refund_Amount_Negative_Thousand` | `-$1,234.56` | `-$1,234.56` | `-$185.184` |

Los dos últimos son la clase `negative_money` de este fichero: un importe solicitado negativo es un
dato fuera de dominio que el llamador no debería entregar, y la base lo conserva con su signo en
lugar de recortarlo a `$0.00`, porque el texto no autoriza ningún recorte y un importe negativo no
es una deducción en cuota (ADR 023 §2). El tren de la frontera de `$0.00` está en `$0.00` y `$0.01`.

```catala
#[test]
declaration scope Test_W6SAN05_Refund_Truthful_Not_Obtained:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Truthful_Not_Obtained:
  definition result.improperly_requested_refund_amount equals $10,000.00
  definition result.relevant_data_omitted_or_false_data_included equals false
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = false

#[test]
declaration scope Test_W6SAN05_Refund_Truthful_Obtained:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Truthful_Obtained:
  definition result.improperly_requested_refund_amount equals $10,000.00
  definition result.relevant_data_omitted_or_false_data_included equals false
  definition result.refund_actually_obtained equals true
  assertion result.infringement_exists = false

#[test]
declaration scope Test_W6SAN05_Refund_False_Obtained:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_False_Obtained:
  definition result.improperly_requested_refund_amount equals $10,000.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals true
  assertion result.infringement_exists = false

#[test]
declaration scope Test_W6SAN05_Refund_False_Not_Obtained:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_False_Not_Obtained:
  definition result.improperly_requested_refund_amount equals $10,000.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_Zero:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_Zero:
  definition result.improperly_requested_refund_amount equals $0.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_One_Cent:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_One_Cent:
  definition result.improperly_requested_refund_amount equals $0.01
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_299_99:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_299_99:
  definition result.improperly_requested_refund_amount equals $299.99
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $299.99
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_300:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_300:
  definition result.improperly_requested_refund_amount equals $300.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $300.00
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_300_01:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_300_01:
  definition result.improperly_requested_refund_amount equals $300.01
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $300.01
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_Minus_One_Cent:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_Minus_One_Cent:
  definition result.improperly_requested_refund_amount equals -$0.01
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = -$0.01
  assertion result.penalty_percentage = 0.15

#[test]
declaration scope Test_W6SAN05_Refund_Amount_Negative_Thousand:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_W6SAN05_Refund_Amount_Negative_Thousand:
  definition result.improperly_requested_refund_amount equals -$1,234.56
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = -$1,234.56
  assertion result.penalty_percentage = 0.15
```

## 2. `LgtPenaltyImproperBenefitRequest`: art. 194.2

El apartado tipifica la solicitud indebida de beneficios o incentivos fiscales con el mismo hecho
que el apartado 1 —«mediante la omisión de datos relevantes o la inclusión de datos falsos»— y le
añade una cláusula de subsidiariedad: «**siempre que**, como consecuencia de dicha conducta, **no
proceda imponer** al mismo sujeto sanción por alguna de las infracciones previstas en los artículos
191, 192 ó 195 de esta ley, **o en el primer apartado de este artículo**».

La cláusula cita cuatro preceptos concurrentes —los arts. 191, 192, 195 y el propio art. 194.1— y
los cuatro llegan por el mismo booleano `other_penalty_under_articles_191_192_195_or_194_one`, que
es el llamador quien resuelve: el módulo no puede ver las salidas de los otros artículos. Por eso la
tabla tiene cuatro filas y no ocho: el contrato no distingue qué artículo concurre, solo si concurre
alguno. Es una condición **positiva** en el llamador (`AGENTS.md` §1.2): no se modela con un `not`
sobre una condición de conflicto, sino con el booleano que el llamador entrega ya resuelto.

| Caso | Datos omitidos o falsos | Sanción concurrente (191/192/195/194.1) | `infringement_exists` | `fixed_penalty_amount` |
| :--- | :---: | :---: | :---: | ---: |
| `Benefit_Truthful_No_Concurrent_Penalty` | `false` | `false` | `false` | no se afirma |
| `Benefit_Truthful_Concurrent_Penalty` | `false` | `true` | `false` | no se afirma |
| `Benefit_False_Concurrent_Penalty` | `true` | `true` | `false` | no se afirma |
| `Benefit_False_No_Concurrent_Penalty` | `true` | `false` | `true` | `$300.00` |

Dos lecturas que la tabla fija:

- `Benefit_False_Concurrent_Penalty` es el corazón de la subsidiariedad: la conducta típica existe
  —datos omitidos o falsos— y aun así **no** hay infracción del art. 194.2, porque «no proceda
  imponer» sanción por los otros artículos es requisito y no eximente; el mismo hecho se sanciona
  por el otro precepto.
- La multa es «fija de 300 euros»: el literal `$300.00`, igual en la solicitud de un beneficio de un
  euro que de un millón, porque el apartado no da base ni porcentaje. En las tres ramas sin
  infracción no se afirma el importe, por la misma razón que en el art. 194.1: el texto solo dice
  con qué se sanciona la infracción que tipifica.

```catala
#[test]
declaration scope Test_W6SAN05_Benefit_Truthful_No_Concurrent_Penalty:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_W6SAN05_Benefit_Truthful_No_Concurrent_Penalty:
  definition result.relevant_data_omitted_or_false_data_included equals false
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals false
  assertion result.infringement_exists = false

#[test]
declaration scope Test_W6SAN05_Benefit_Truthful_Concurrent_Penalty:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_W6SAN05_Benefit_Truthful_Concurrent_Penalty:
  definition result.relevant_data_omitted_or_false_data_included equals false
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals true
  assertion result.infringement_exists = false

#[test]
declaration scope Test_W6SAN05_Benefit_False_Concurrent_Penalty:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_W6SAN05_Benefit_False_Concurrent_Penalty:
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals true
  assertion result.infringement_exists = false

#[test]
declaration scope Test_W6SAN05_Benefit_False_No_Concurrent_Penalty:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_W6SAN05_Benefit_False_No_Concurrent_Penalty:
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.fixed_penalty_amount = $300.00
```

## 3. `LgtPenaltyImproperItems`: arts. 195.1, 195.2 y 195.3

El art. 195 tipifica una conducta que no necesita base de la sanción obtenida de otro cálculo: se
determinan o acreditan «improcedentemente» unas partidas o unos créditos aparentes **para el
futuro**, y el importe lo aporta el llamador ya medido. El contrato no publica un booleano de
existencia —a diferencia de los dos scopes del art. 194—, así que la infracción se entiende
concurrente en todos los casos del scope y lo que se prueba es la calificación y el porcentaje.

La regla de la base es doble en el art. 195.1 y esa dualidad se ve en el párrafo cuarto:

1. Regla general: «la base de la sanción será **el importe de las cantidades indebidamente
   determinadas o acreditadas**».
2. Supuesto del párrafo segundo —declaración incorrecta de la renta neta, las cuotas repercutidas,
   las cantidades o cuotas a deducir o los incentivos fiscales, sin falta de ingreso ni devolución
   indebida porque se compensaron cantidades pendientes en un procedimiento de comprobación—: «se
   entenderá que la cantidad … es **el incremento** de la renta neta o de las cuotas repercutidas,
   o la minoración de las cantidades o cuotas a deducir o de los incentivos fiscales, del período
   impositivo».

Las dos reglas dan el mismo resultado en el contrato congelado: la base es la cantidad que el
llamador entrega en `improperly_determined_or_credited_amount`, y el módulo no puede distinguir cuál
de las dos lecturas aplicó porque no hay campo que separe el supuesto del párrafo segundo. Los
porcentajes del apartado 2 no dependen de esa distinción —«15 por ciento si se trata de partidas a
compensar o deducir en la base imponible, o del 50 por ciento si se trata de partidas a deducir en
la cuota o de créditos tributarios aparentes»—, de modo que la enumeración
`LgtImproperItemKind` es la única que decide el tipo: `TaxableBaseOffsetOrDeductionItem` al 15 %,
`TaxDueDeductionItem` y `ApparentTaxCredit` al 50 %.

| Caso | `improper_item_kind` | `improperly_determined_or_credited_amount` | `sanction_base` | `penalty_percentage` | Sanción a mano |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `Items_Base_Offset` | base | `$10,000.00` | `$10,000.00` | `0.15` | `$1,500.00` |
| `Items_TaxDue_Deduction` | cuota | `$10,000.00` | `$10,000.00` | `0.50` | `$5,000.00` |
| `Items_Apparent_Credit` | crédito aparente | `$10,000.00` | `$10,000.00` | `0.50` | `$5,000.00` |
| `Items_Second_Paragraph_Net_Income_Increment` | base | `$12,345.67` | `$12,345.67` | `0.15` | `$1,851.8505` |
| `Items_Second_Paragraph_TaxDue_Minoration` | cuota | `$8,000.00` | `$8,000.00` | `0.50` | `$4,000.00` |
| `Items_Base_299_99` | base | `$299.99` | `$299.99` | `0.15` | `$44.9985` |
| `Items_Base_300` | base | `$300.00` | `$300.00` | `0.15` | `$45.00` |
| `Items_Base_300_01` | base | `$300.01` | `$300.01` | `0.15` | `$45.0015` |
| `Items_Cuota_299_99` | cuota | `$299.99` | `$299.99` | `0.50` | `$149.995` |
| `Items_Cuota_300` | cuota | `$300.00` | `$300.00` | `0.50` | `$150.00` |
| `Items_Cuota_300_01` | cuota | `$300.01` | `$300.01` | `0.50` | `$150.005` |
| `Items_Base_Zero` | base | `$0.00` | `$0.00` | `0.15` | `$0.00` |
| `Items_Base_One_Cent` | base | `$0.01` | `$0.01` | `0.15` | `$0.0015` |
| `Items_Base_Minus_One_Cent` | base | `-$0.01` | `-$0.01` | `0.15` | `-$0.0015` |
| `Items_Cuota_Negative_Thousand` | cuota | `-$1,234.56` | `-$1,234.56` | `0.50` | `-$617.28` |

Notas del cuadro:

- El vecindario de `$300.00` se recorre en las dos ramas del apartado 2 —`Items_Base_*` al 15 % y
  `Items_Cuota_*` al 50 %— para dejar escrito que el porcentaje depende solo del tipo de partida y
  no del importe, y que los 300 euros del art. 194.2 no son un umbral de este artículo. En el 15 %
  el vecindario da `$44.9985`, `$45.00` y `$45.0015`; en el 50 %, `$149.995`, `$150.00` y
  `$150.005`. Los tres importes de cada rama se publican sin recortar porque el producto lo hace el
  consumidor una sola vez (ADR 003 §3.e.2).
- El tren del suelo de la base está en `Items_Base_Zero` (`$0.00`) y `Items_Base_One_Cent`
  (`$0.01`); no hay suelo positivo: el art. 195 no fija un mínimo, y una partida de cero euros sigue
  siendo una partida determinada al 15 %.
- `Items_Base_Minus_One_Cent` e `Items_Cuota_Negative_Thousand` son la clase `negative_money` en
  este scope: el importe conserva el signo (ADR 023 §2). El art. 195.1 habla de «partidas positivas
  o negativas», así que el propio texto admite el signo en la partida; el importe negativo no es un
  supuesto que el texto prohíba y la base no lo recorta.

Queda una salida, `later_penalties_deduction_applies`, que el apartado 3 resuelve sin ambigüedad
para todos los casos: «Las sanciones impuestas conforme a lo previsto en este artículo **serán
deducibles** en la parte proporcional correspondiente de las que pudieran proceder por las
infracciones cometidas ulteriormente … sin que el importe a deducir pueda exceder de la sanción
correspondiente a dichas infracciones». La deducción es un derecho sobre la sanción futura, no un
importe presente: no se resta aquí, se publica el booleano, y vale `true` en todos los casos porque
el alcance (la parte proporcional) y el tope (la sanción ulterior) los aplica el integrador cuando
exista esa sanción futura, que todavía no se ha impuesto.

```catala
#[test]
declaration scope Test_W6SAN05_Items_Base_Offset:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_Offset:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $10,000.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_TaxDue_Deduction:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_TaxDue_Deduction:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals $10,000.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Apparent_Credit:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Apparent_Credit:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.ApparentTaxCredit
  definition result.improperly_determined_or_credited_amount equals $10,000.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Second_Paragraph_Net_Income_Increment:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Second_Paragraph_Net_Income_Increment:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $12,345.67
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $12,345.67
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Second_Paragraph_TaxDue_Minoration:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Second_Paragraph_TaxDue_Minoration:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals $8,000.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $8,000.00
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Base_299_99:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_299_99:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $299.99
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $299.99
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Base_300:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_300:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $300.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $300.00
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Base_300_01:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_300_01:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $300.01
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $300.01
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Cuota_299_99:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Cuota_299_99:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals $299.99
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $299.99
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Cuota_300:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Cuota_300:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals $300.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $300.00
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Cuota_300_01:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Cuota_300_01:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals $300.01
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $300.01
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Base_Zero:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_Zero:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $0.00
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Base_One_Cent:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_One_Cent:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $0.01
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Base_Minus_One_Cent:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Base_Minus_One_Cent:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals -$0.01
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = -$0.01
  assertion result.penalty_percentage = 0.15
  assertion result.later_penalties_deduction_applies = true

#[test]
declaration scope Test_W6SAN05_Items_Cuota_Negative_Thousand:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_W6SAN05_Items_Cuota_Negative_Thousand:
  definition result.improper_item_kind equals Lgt_penalty_improper_requests_and_offsets.LgtImproperItemKind.TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals -$1,234.56
  assertion result.infringement_class = Lgt_penalty_common_rules.LgtInfringementClass.Serious
  assertion result.sanction_base = -$1,234.56
  assertion result.penalty_percentage = 0.50
  assertion result.later_penalties_deduction_applies = true
```

## 4. Cobertura de umbrales y de clases de entrada

| Umbral del backlog | Artículo | Puntos probados | Casos |
| :--- | :--- | :--- | :--- |
| `$300.00` | 194.2 (multa fija) y base de los arts. 194.1 y 195 | `$299.99`, `$300.00` y `$300.01` en el importe solicitado del art. 194.1 y en la base del art. 195, en sus dos ramas; el literal `$300.00` como multa fija en la rama de infracción del art. 194.2 | `Refund_Amount_299_99`, `Refund_Amount_300`, `Refund_Amount_300_01`, `Items_Base_299_99`, `Items_Base_300`, `Items_Base_300_01`, `Items_Cuota_299_99`, `Items_Cuota_300`, `Items_Cuota_300_01`, `Benefit_False_No_Concurrent_Penalty` |
| `15 %` | 194.1 y 195.2 | valor exacto `0.15` en las cuatro ramas del 15 % (194.1 con importes de `$0.00` a `$10,000.00`, 195.2 con partida en la base) | `Refund_*`, `Items_Base_*` |
| `50 %` | 195.2 | valor exacto `0.50` en las dos ramas del 50 % (partida a deducir en la cuota y crédito tributario aparente) | `Items_TaxDue_Deduction`, `Items_Apparent_Credit`, `Items_Cuota_*`, `Items_Second_Paragraph_TaxDue_Minoration` |

La única clase de entrada que el ticket declara queda cubierta así:

- `negative_money`: los importes literales `-$0.01` y `-$1,234.56`, en
  `Refund_Amount_Minus_One_Cent`, `Refund_Amount_Negative_Thousand`,
  `Items_Base_Minus_One_Cent` e `Items_Cuota_Negative_Thousand`.

El contrato de los tres scopes no declara listas, fechas ni divisores, así que las clases
`empty_and_singleton_list`, `boundary_dates` y `zero_divisor` no tienen aquí ningún campo sobre el
que ejercerse y el ticket no las declara: no hay división que blindar en los arts. 194 y 195, cuyos
porcentajes son constantes del texto y cuya base es un importe que llega ya medido.

## 5. Lo que este fichero no puede probar

1. El art. 195.1, párrafo segundo, entra por el mismo campo que la regla general
   (`improperly_determined_or_credited_amount`) y no hay entrada que declare que se trata de una
   declaración incorrecta de la renta neta compensada en un procedimiento de comprobación. Los casos
   `Items_Second_Paragraph_*` prueban la magnitud y el porcentaje, no la subsunción.
2. La subsidiariedad del art. 194.2 frente a los arts. 191, 192 y 195 la resuelve el llamador: el
   módulo ve un booleano y no puede distinguir qué precepto concurre, ni comprobar que la sanción
   concurrente sea «al mismo sujeto».
3. La deducción del art. 195.3 se publica como booleano y no como importe: la parte proporcional y
   el tope dependen de una sanción ulterior que aún no existe cuando este módulo se evalúa.
