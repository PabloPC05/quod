> Module Lgt_penalty_failure_to_pay
> Using Fiscal_types
> Using Lgt_penalty_common_rules

# W6-SAN-03 — Dejar de ingresar la deuda tributaria que debiera resultar de una autoliquidación (art. 191)

Infracción tributaria por dejar de ingresar la totalidad o parte de la deuda tributaria que debiera
resultar de la correcta autoliquidación del tributo (art. 191 LGT): la base de la sanción, la escala
de calificación de los apartados 2 a 4 con sus umbrales del 10 y del 50 por ciento, el supuesto de la
devolución obtenida indebidamente del apartado 5 y la regla del apartado 6 que califica siempre como
leve la falta de ingreso regularizada después sin los requisitos del art. 27.4.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), líneas 3816 a 3864.

## Alcance del módulo

- `LgtPenaltyFailureToPay` — arts. 191.1 a 191.6: la base de la sanción, la calificación en leve,
  grave o muy grave con los porcentajes de multa de cada clase, el supuesto de la devolución
  obtenida indebidamente y la regla del apartado 6.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 191.1, párrafo segundo: la falta de ingreso de la deuda de los socios, herederos, comuneros o
  partícipes derivada de las cantidades no atribuidas o atribuidas incorrectamente por las entidades
  en atribución de rentas no añade una magnitud distinta de la del párrafo primero —la cuantía no
  ingresada—, así que se transcribe y no recibe `scope` propio.
- Art. 191.2 y 191.3, último párrafo, y art. 191.4, último párrafo: la graduación del porcentaje
  mínimo de la multa por los criterios de comisión repetida y de perjuicio económico del art. 187.1
  la aplica `Lgt_penalty_gradation_and_reductions` (W6-SAN-07); aquí se publican el mínimo y el
  máximo de la clase.
- Art. 193: la infracción por obtener indebidamente una devolución es de `Lgt_penalty_assessment_and_refunds`
  (W6-SAN-04); este módulo solo publica que no es sancionable en el supuesto del art. 191.5.
- Arts. 27.1 y 27.4 y art. 161.1.b), a los que el artículo remite: el primero y el tercero son de
  `Lgt_late_filing_surcharge` (W6-LGT-02) y el art. 27.4 no tiene cuantía que modelar. Entran como
  hechos del llamador.

## Decisiones de modelado que la letra de la ley no cierra

1. **Base de la sanción (art. 191.1, párrafo cuarto).** «La base de la sanción será la cuantía no
   ingresada en la autoliquidación». La entrega el llamador ya cuantificada por el tributo de que se
   trate y el módulo no la vuelve a calcular ni la acota: un importe negativo es un dato fuera de
   dominio del llamador y conserva su signo (ADR 003 §4.1 y ADR 023 §2).
2. **Devolución obtenida indebidamente (art. 191.5).** Concurre cuando la devolución obtenida
   indebidamente es positiva (`refund_improperly_obtained > $0`); en ese caso la cuantía no
   ingresada es «el resultado de adicionar al importe de la devolución obtenida indebidamente la
   cuantía total que hubiera debido ingresarse en la autoliquidación», el perjuicio económico es del
   100 por ciento y la infracción del art. 193 no es sancionable. Las dos consecuencias se publican.
   El precepto presupone que «como consecuencia de la regularización practicada procediera la
   imposición de una sanción de las reguladas en este artículo»: es una precondición del llamador y
   no una magnitud del `scope`.
3. **Escala de clases (arts. 191.2, 191.3, 191.4 y 191.6).** La regla general es la leve del art.
   191.2 —«inferior o igual a 3.000 euros o, siendo superior, no exista ocultación»— y las clases
   superiores se encadenan como `label` y `exception` en el orden de prelación del texto: grave
   (art. 191.3), muy grave (art. 191.4) y, por encima de las tres, la leve del art. 191.6, que es
   «no obstante lo dispuesto en los apartados anteriores». Ninguna clase se excluye con una
   condición negativa sobre las demás (`AGENTS.md` §1.2 y ADR 003 §4.3). Escribir la leve como regla
   general y no como conjunción de dos negaciones es lo mismo en el resultado y deja el precepto
   legible: si no concurre ninguna de las condiciones de la grave ni de la muy grave, la infracción
   es leve por el art. 191.2.
4. **El valor exacto de 3.000 euros es leve.** El art. 191.2 dice «inferior o igual a 3.000 euros» y
   el art. 191.3 «superior a 3.000 euros»: el límite pertenece al tramo inferior y se escribe
   `sanction_base > $3,000.00` para la grave (ADR 003 §1.1 y §1.2).
5. **Ocultación (arts. 191.2 y 191.3).** Es el hecho del art. 184.2, que calcula una sola vez
   `Lgt_penalty_common_rules.LgtOcultation` (W6-SAN-02) con su umbral del 10 por ciento; este módulo
   lo recibe ya calificado y no lo reinterpreta.
6. **Llevanza incorrecta de los libros o registros (arts. 191.2.b y 191.3.b).** La incidencia entra
   como fracción `decimal` ya calculada sobre la base de la sanción (la que describe el art.
   184.3.a) 3.º), y se compara en `decimal`, nunca en `money` (ADR 003 §3.a). El art. 191.2.b) dice
   «superior al 10 por ciento» y el art. 191.3.b) «superior al 10 por ciento e inferior o igual al 50
   por ciento», de modo que el 10 por ciento exacto no alcanza la grave y el 50 por ciento exacto sí.
   Por encima del 50 por ciento la letra b) deja de aplicarse; a partir de ahí es el art. 184.3.a)
   3.º el que convierte la llevanza incorrecta en medio fraudulento, y quien lo califica es el
   llamador en `fraudulent_means_used`, que lleva la infracción a muy grave por el art. 191.3,
   párrafo segundo, y el art. 191.4. No se acota en `[0, 1]`: no es una cuota de titularidad que
   prorratee un importe, sino la incidencia de un importe sobre la base (ADR 003 §3.e.2).
7. **Retenciones e ingresos a cuenta (arts. 191.2.c, 191.3.c y 191.4, párrafo segundo).** El supuesto
   exige que se hayan dejado de ingresar cantidades retenidas o que se hubieran debido retener o
   ingresos a cuenta —`withholdings_and_payments_on_account_not_paid > $0`— y un porcentaje sobre la
   base de la sanción «inferior o igual al 50 por ciento» para la grave y «superior al 50 por ciento»
   para la muy grave. El cociente se hace en `decimal` (ADR 003 §3.a); con base de la sanción de `$0`
   está indefinido y se publica `Absent` en lugar de un `0.0` (ADR 003 §3.e.4), de modo que el
   llamador no puede invocar el supuesto, y el denominador va blindado con `Money.max of …, ($0.01)`.
8. **Art. 191.6.** «Siempre constituirá infracción leve» la falta de ingreso regularizada en una
   autoliquidación posterior «sin cumplir los requisitos establecidos en el apartado 4 del artículo
   27». Su párrafo segundo —«no será aplicable cuando la autoliquidación presentada incluya ingresos
   correspondientes a conceptos y períodos impositivos respecto a los que se hubiera notificado
   previamente un requerimiento»— es la negación literal del hecho positivo del llamador, no una
   condición negativa puesta para silenciar un conflicto. La regla se encadena como `exception` de
   la muy grave para que prevalezca sobre las tres clases anteriores, que es lo que ordena «no
   obstante lo dispuesto en los apartados anteriores».
9. **Porcentajes de multa.** Se publican como fracciones `decimal` en `[0, 1]` (`0.5` la leve del 50
   por ciento, de `0.5` a `1` la grave del 50 al 100 por ciento y de `1` a `1.5` la muy grave del
   100 al 150 por ciento) y no se convierten a `money`: el importe de la multa lo obtiene el
   consumidor con un único producto, que es el único redondeo (ADR 003 §3.e.2 y notas de redondeo
   del ticket).
10. **Redondeo único (ADR 003 §3.d).** Este módulo no multiplica ni divide ningún `money`: la base
    del art. 191.5 es la suma de dos importes legales, exacta al céntimo (ADR 003 §3.b), y los
    cocientes que el texto pide se calculan y se comparan en `decimal`. El `internal` de importe es
    una suma, no un producto intermedio: no hay segundo redondeo que evitar.
11. **Base cero (ADR 003 §4.4).** Con base de la sanción de `$0` no hay incidencia de retenciones que
    comparar. El llamador no puede invocar el supuesto del art. 191.3.c) ni el del art. 191.4,
    párrafo segundo, y el módulo lo resuelve con `Absent` en `withholdings_share` en lugar de un
    cociente inventado.

## 1. Artículo 191. Infracción tributaria por dejar de ingresar la deuda tributaria que debiera resultar de una autoliquidación.

###### Artículo 191. Infracción tributaria por dejar de ingresar la deuda tributaria que debiera resultar de una autoliquidación.

1\. Constituye infracción tributaria dejar de ingresar dentro del plazo establecido en la normativa de cada tributo la totalidad o parte de la deuda tributaria que debiera resultar de la correcta autoliquidación del tributo, salvo que se regularice con arreglo al artículo 27 o proceda la aplicación del párrafo b) del apartado 1 del artículo 161, ambos de esta ley.

También constituye infracción tributaria la falta de ingreso total o parcial de la deuda tributaria de los socios, herederos, comuneros o partícipes derivada de las cantidades no atribuidas o atribuidas incorrectamente por las entidades en atribución de rentas.

La infracción tributaria prevista en este artículo será leve, grave o muy grave de acuerdo con lo dispuesto en los apartados siguientes.

La base de la sanción será la cuantía no ingresada en la autoliquidación como consecuencia de la comisión de la infracción.

2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.

La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento de la base de la sanción.

c) Cuando se hayan dejado de ingresar cantidades retenidas o que se hubieran debido retener o ingresos a cuenta.

La sanción por infracción leve consistirá en multa pecuniaria proporcional del 50 por ciento.

3\. La infracción será grave cuando la base de la sanción sea superior a 3.000 euros y exista ocultación.

La infracción también será grave, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento e inferior o igual al 50 por ciento de la base de la sanción.

c) Cuando se hayan dejado de ingresar cantidades retenidas o que se hubieran debido retener o ingresos a cuenta, siempre que las retenciones practicadas y no ingresadas, y los ingresos a cuenta repercutidos y no ingresados, representen un porcentaje inferior o igual al 50 por ciento del importe de la base de la sanción.

La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.

La sanción por infracción grave consistirá en multa pecuniaria proporcional del 50 al 100 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.

La infracción también será muy grave, aunque no se hubieran utilizado medios fraudulentos, cuando se hubieran dejado de ingresar cantidades retenidas o que se hubieran debido retener o ingresos a cuenta, siempre que las retenciones practicadas y no ingresadas, y los ingresos a cuenta repercutidos y no ingresados, representen un porcentaje superior al 50 por ciento del importe de la base de la sanción.

La sanción por infracción muy grave consistirá en multa pecuniaria proporcional del 100 al 150 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

5\. Cuando el obligado tributario hubiera obtenido indebidamente una devolución y como consecuencia de la regularización practicada procediera la imposición de una sanción de las reguladas en este artículo, se entenderá que la cuantía no ingresada es el resultado de adicionar al importe de la devolución obtenida indebidamente la cuantía total que hubiera debido ingresarse en la autoliquidación y que el perjuicio económico es del 100 por ciento.

En estos supuestos, no será sancionable la infracción a la que se refiere el artículo 193 de esta ley, consistente en obtener indebidamente una devolución.

6\. No obstante lo dispuesto en los apartados anteriores, siempre constituirá infracción leve la falta de ingreso en plazo de tributos o pagos a cuenta que hubieran sido incluidos o regularizados por el mismo obligado tributario en una autoliquidación presentada con posterioridad sin cumplir los requisitos establecidos en el apartado 4 del artículo 27 de esta ley para la aplicación de los recargos por declaración extemporánea sin requerimiento previo.

Lo previsto en este apartado no será aplicable cuando la autoliquidación presentada incluya ingresos correspondientes a conceptos y períodos impositivos respecto a los que se hubiera notificado previamente un requerimiento de la Administración tributaria.

## 2. Contrato de las entradas y de las salidas

Las diez entradas del `scope` se documentan en el comentario de contrato de su bloque `catala`,
campo a campo y con la cita del precepto. Las seis salidas son:

| Salida | Precepto | Significado |
| :--- | :--- | :--- |
| `infringement_class` | arts. 191.2 a 191.4 y 191.6 | clase de la infracción: leve, grave o muy grave |
| `sanction_base` | arts. 191.1, párrafo cuarto, y 191.5 | base sobre la que se aplica la multa proporcional |
| `minimum_penalty_percentage` | arts. 191.2, 191.3 y 191.4 | porcentaje mínimo de la multa de la clase, en `[0, 1]` |
| `maximum_penalty_percentage` | arts. 191.2, 191.3 y 191.4 | porcentaje máximo de la multa de la clase, en `[0, 1]` |
| `economic_damage_is_one_hundred_percent` | art. 191.5 | el perjuicio económico es del 100 por ciento |
| `article_193_penalty_excluded` | art. 191.5, párrafo segundo | la infracción del art. 193 no es sancionable |

```catala-metadata
declaration scope LgtPenaltyFailureToPay:
  # Art. 191 LGT: dejar de ingresar la deuda tributaria que debiera resultar de una autoliquidación.
  input unpaid_amount content money
  input ocultation_exists content boolean
  input fraudulent_means_used content boolean
  input false_or_falsified_documents_used content boolean
  input incorrect_bookkeeping_incidence_share content decimal
  input withholdings_and_payments_on_account_not_paid content money
  input refund_improperly_obtained content money
  input total_amount_that_should_have_been_paid content money
  input self_regularisation_without_article_27_four_requirements content boolean
  input prior_requirement_for_same_concepts_and_periods content boolean
  internal withholdings_share content optional of decimal
  internal improper_refund_case content boolean
  internal sanction_base_amount content money
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output minimum_penalty_percentage content decimal
  output maximum_penalty_percentage content decimal
  output economic_damage_is_one_hundred_percent content boolean
  output article_193_penalty_excluded content boolean
```

```catala
scope LgtPenaltyFailureToPay:
  # Contrato de entradas:
  #   -- unpaid_amount: cuantía no ingresada en la autoliquidación como consecuencia de la comisión
  #      de la infracción (art. 191.1, párrafo cuarto). La cuantifica el módulo del tributo de que
  #      se trate; el segundo párrafo del apartado 1 no añade otra magnitud.
  #   -- ocultation_exists: concurre ocultación de datos a la Administración tributaria en el
  #      sentido del art. 184.2, con su umbral del 10 por ciento, calculada en
  #      `Lgt_penalty_common_rules.LgtOcultation` (W6-SAN-02). Arts. 191.2 y 191.3.
  #   -- fraudulent_means_used: concurre alguno de los medios fraudulentos del art. 184.3,
  #      calculados en `Lgt_penalty_common_rules.LgtFraudulentMeans` (W6-SAN-02). Arts. 191.3,
  #      párrafo segundo, y 191.4, párrafo primero.
  #   -- false_or_falsified_documents_used: se han utilizado facturas, justificantes o documentos
  #      falsos o falseados «aunque ello no sea constitutivo de medio fraudulento» (arts. 191.2.a y
  #      191.3.a).
  #   -- incorrect_bookkeeping_incidence_share: incidencia de la llevanza incorrecta de los libros o
  #      registros sobre la base de la sanción, como fracción `decimal` (0.10 es el 10 por ciento),
  #      medida como describe el art. 184.3.a) 3.º (arts. 191.2.b y 191.3.b). Precondición: es la
  #      incidencia real del supuesto; con base de la sanción de $0 no está definida y el llamador
  #      no puede invocar la letra b) (ADR 003 §4.4).
  #   -- withholdings_and_payments_on_account_not_paid: cantidades retenidas o que se hubieran debido
  #      retener e ingresos a cuenta repercutidos y no ingresados (arts. 191.2.c, 191.3.c y 191.4,
  #      párrafo segundo).
  #   -- refund_improperly_obtained: importe de la devolución obtenida indebidamente (art. 191.5).
  #   -- total_amount_that_should_have_been_paid: cuantía total que hubiera debido ingresarse en la
  #      autoliquidación (art. 191.5).
  #   -- self_regularisation_without_article_27_four_requirements: la falta de ingreso se incluyó o
  #      regularizó por el mismo obligado en una autoliquidación presentada con posterioridad «sin
  #      cumplir los requisitos establecidos en el apartado 4 del artículo 27» (art. 191.6, párrafo
  #      primero).
  #   -- prior_requirement_for_same_concepts_and_periods: la autoliquidación presentada incluye
  #      ingresos de conceptos y períodos impositivos respecto de los que se hubiera notificado
  #      previamente un requerimiento de la Administración tributaria (art. 191.6, párrafo segundo).
  #
  # Precondición del llamador (ADR 003 §4.4): en el supuesto del art. 191.5, «como consecuencia de la
  # regularización practicada procediera la imposición de una sanción de las reguladas en este
  # artículo»; y fuera de ese supuesto, que el art. 191.1 no haya quedado desplazado por la
  # regularización del art. 27 ni por el art. 161.1.b). Ninguna de las dos es una magnitud del scope.

  # Art. 191.5: el supuesto de la devolución obtenida indebidamente concurre cuando esa devolución
  # es positiva. Arts. 193 y siguientes: el importe lo cuantifica el tributo de que se trate.
  definition improper_refund_case equals refund_improperly_obtained > $0

  # Art. 191.5: «se entenderá que la cuantía no ingresada es el resultado de adicionar al importe de
  # la devolución obtenida indebidamente la cuantía total que hubiera debido ingresarse en la
  # autoliquidación». Es la suma de dos importes legales en `money`, exacta al céntimo y sin
  # redondeo que arrastrar (ADR 003 §3.b y §3.d).
  definition sanction_base_amount equals
    if improper_refund_case then
      refund_improperly_obtained + total_amount_that_should_have_been_paid
    else unpaid_amount

  # Art. 191.1, párrafo cuarto: «La base de la sanción será la cuantía no ingresada en la
  # autoliquidación como consecuencia de la comisión de la infracción», que en el supuesto del
  # art. 191.5 es la suma anterior. El precepto no la acota en $0 y el módulo tampoco: un importe
  # negativo es un dato fuera de dominio del llamador y conserva su signo (ADR 003 §4.1 y ADR 023
  # §2), que es lo que deja ver el error en la clasificación.
  definition sanction_base equals sanction_base_amount

  # Arts. 191.3.c) y 191.4, párrafo segundo: «las retenciones practicadas y no ingresadas, y los
  # ingresos a cuenta repercutidos y no ingresados, representen un porcentaje … del importe de la
  # base de la sanción». El cociente se hace en `decimal` (ADR 003 §3.a). Con base de la sanción de
  # $0 no está definido y se publica `Absent`, no un `0.0` que afirmaría un porcentaje nulo habiendo
  # base (ADR 003 §3.e.4); el denominador va además blindado con `Money.max of …, ($0.01)`.
  definition withholdings_share equals
    if sanction_base > $0 then
      Present content
        ((decimal of withholdings_and_payments_on_account_not_paid)
          / (decimal of (Money.max of sanction_base, ($0.01))))
    else Absent

  # Art. 191.2: la infracción será leve «cuando la base de la sanción sea inferior o igual a 3.000
  # euros o, siendo superior, no exista ocultación». Es la regla general de la escala: las clases
  # superiores se encadenan como excepciones suyas, así que todo lo que no cae en la grave ni en la
  # muy grave es leve sin necesidad de escribir las dos negaciones (AGENTS.md §1.2).
  label art_191_2_leve
  definition infringement_class equals Minor

  # Art. 191.3, párrafos primero y segundo: es grave cuando la base es superior a 3.000 euros y
  # existe ocultación, y también, cualquiera que sea la cuantía de la base, con documentos falsos o
  # falseados (letra a), con una incidencia de la llevanza incorrecta superior al 10 por ciento e
  # inferior o igual al 50 por ciento (letra b) y con cantidades retenidas o ingresos a cuenta no
  # ingresados que no superen el 50 por ciento de la base (letra c). «Superior al 10 por ciento» es
  # `>` y «inferior o igual al 50 por ciento» es `<=` (ADR 003 §1.1).
  label art_191_3_grave
  exception art_191_2_leve
  definition infringement_class
  under condition
    (sanction_base > $3,000.00 and ocultation_exists)
      or false_or_falsified_documents_used
      or (incorrect_bookkeeping_incidence_share > 10%
        and incorrect_bookkeeping_incidence_share <= 50%)
      or (withholdings_and_payments_on_account_not_paid > $0
        and (match withholdings_share with pattern
             -- Absent: false
             -- Present content retainable_share: retainable_share <= 50%))
  consequence equals Serious

  # Art. 191.3, párrafo segundo, y art. 191.4: la utilización de medios fraudulentos determina en
  # todo caso la calificación como muy grave, y también lo es, aunque no concurran medios
  # fraudulentos, dejar de ingresar cantidades retenidas o ingresos a cuenta que superen el 50 por
  # ciento de la base de la sanción. Encadenada sobre la grave, la prelación del texto se cumple sin
  # ninguna condición negativa.
  label art_191_4_muy_grave
  exception art_191_3_grave
  definition infringement_class
  under condition
    fraudulent_means_used
      or (withholdings_and_payments_on_account_not_paid > $0
        and (match withholdings_share with pattern
             -- Absent: false
             -- Present content retainable_share: retainable_share > 50%))
  consequence equals VerySerious

  # Art. 191.6: «No obstante lo dispuesto en los apartados anteriores, siempre constituirá
  # infracción leve la falta de ingreso en plazo … que hubieran sido incluidos o regularizados por el
  # mismo obligado tributario en una autoliquidación presentada con posterioridad sin cumplir los
  # requisitos establecidos en el apartado 4 del artículo 27». Encadenada como excepción de la muy
  # grave para que prevalezca sobre las tres clases anteriores. El párrafo segundo del apartado —«no
  # será aplicable cuando … se hubiera notificado previamente un requerimiento»— es la negación
  # literal del hecho positivo del llamador, no una condición puesta para silenciar un conflicto.
  label art_191_6_leve_por_regularizacion_posterior
  exception art_191_4_muy_grave
  definition infringement_class
  under condition
    self_regularisation_without_article_27_four_requirements
      and not (prior_requirement_for_same_concepts_and_periods)
  consequence equals Minor

  # Art. 191.2, último párrafo: «La sanción por infracción leve consistirá en multa pecuniaria
  # proporcional del 50 por ciento». Se publica como fracción `decimal` (ADR 003 §3.e.2).
  definition minimum_penalty_percentage equals
    match infringement_class with pattern
    -- Minor: 50%
    -- Serious: 50%
    -- VerySerious: 100%

  # Art. 191.3, último párrafo: «del 50 al 100 por ciento»; art. 191.4, último párrafo: «del 100 al
  # 150 por ciento». El incremento del mínimo por los criterios del art. 187.1 lo aplica
  # `Lgt_penalty_gradation_and_reductions` (W6-SAN-07) sobre estas dos fracciones.
  definition maximum_penalty_percentage equals
    match infringement_class with pattern
    -- Minor: 50%
    -- Serious: 100%
    -- VerySerious: 150%

  # Art. 191.5: «se entenderá que … el perjuicio económico es del 100 por ciento» cuando la
  # regularización derive de una devolución obtenida indebidamente. Es una consecuencia fija del
  # precepto y no un umbral que se compare, así que el perjuicio del 100 por ciento no se deduce del
  # porcentaje de retenciones del art. 191.4.
  definition economic_damage_is_one_hundred_percent equals improper_refund_case

  # Art. 191.5, párrafo segundo: «En estos supuestos, no será sancionable la infracción a la que se
  # refiere el artículo 193 de esta ley, consistente en obtener indebidamente una devolución».
  definition article_193_penalty_excluded equals improper_refund_case
```
