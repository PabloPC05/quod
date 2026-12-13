> Using Lgt_penalty_failure_to_pay
> Using Lgt_penalty_common_rules

# Tests (Coder) — W6-SAN-03 Dejar de ingresar la deuda tributaria de una autoliquidación (art. 191)

Cubre el `scope` del módulo: la base de la sanción de los arts. 191.1 y 191.5, la escala de
calificación de los arts. 191.2 a 191.4 con sus umbrales, los porcentajes de multa de cada clase y
la regla del art. 191.6.

Umbrales del backlog, con sus literales:

- **3.000 euros.** «La base de la sanción sea inferior o igual a 3.000 euros» (art. 191.2, párrafo
  primero) y «superior a 3.000 euros» (art. 191.3, párrafo primero): se prueba con `$2,999.99`,
  `$3,000.00` y `$3,000.01`. El valor exacto es leve, porque el art. 191.2 lo incluye con «inferior
  o igual» y el art. 191.3 lo excluye con «superior a» (ADR 003 §1.1 y §1.2). La misma frontera se
  prueba sobre la base del art. 191.5, que es la suma de la devolución y la cuantía total que
  hubiera debido ingresarse.
- **$0.** La base de la sanción en el punto inferior se prueba en `$0.00` y en `$0.01`; con base
  `$0.00` no hay incidencia de retenciones que comparar y no concurre el supuesto de las letras c)
  del art. 191.3 ni del art. 191.4, párrafo segundo (ADR 003 §3.e.4 y §4.4).
- **10 %.** «La incidencia de la llevanza incorrecta de los libros o registros represente un
  porcentaje superior al 10 por ciento» (art. 191.2.b) y «superior al 10 por ciento e inferior o
  igual al 50 por ciento» (art. 191.3.b): se prueba con `0.0999` (9,99 %), `0.1` (10,00 %) y
  `0.1001` (10,01 %). El 10 por ciento exacto no alcanza la grave, porque «superior a» es `>`.
- **50 %.** El mismo precepto en su límite superior: `0.4999` (49,99 %), `0.5` (50,00 %) y `0.5001`
  (50,01 %), calculados sobre una base de `$10,000.00`. El 50 por ciento exacto sigue siendo grave
  —«inferior o igual»— y por encima de él la letra b) deja de aplicarse.
- **Retenciones, 50 % y 100 %.** «Inferior o igual al 50 por ciento» (art. 191.3.c) y «superior al
  50 por ciento» (art. 191.4, párrafo segundo) se prueban con `$4,999.00` (49,99 %), `$5,000.00`
  (50,00 %) y `$5,001.00` (50,01 %) sobre `$10,000.00`, y el 100 por ciento del art. 191.5 y del
  umbral saturado con `$9,999.00` (99,99 %), `$10,000.00` (100,00 %) y `$10,001.00` (100,01 %).

Clases de entrada del ticket:

- `zero_divisor`: base de la sanción de `$0.00` (art. 191.2, punto inferior) y `$0.01`; y la cuantía
  total que hubiera debido ingresarse en `$0.00` dentro del supuesto del art. 191.5.
- `negative_money`: una cuantía no ingresada negativa y unas retenciones negativas, que conservan su
  signo y dejan la infracción en la clase leve sin acotarlas (ADR 003 §4.1 y ADR 023 §2).

```catala
#[test]
declaration scope Test_Art191_2_Leve_Base_Exacta_Tres_Mil_Con_Ocultacion:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Base_Exacta_Tres_Mil_Con_Ocultacion:
  # Art. 191.2, párrafo primero: «inferior o igual a 3.000 euros». Con base de 3.000,00 euros exactos
  # y ocultación concurrente la infracción sigue siendo leve, porque el art. 191.3 exige una base
  # «superior a 3.000 euros».
  definition result.unpaid_amount equals $3,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Base_Dos_Mil_Novecientos_Noventa_Y_Nueve_Centimos:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Base_Dos_Mil_Novecientos_Noventa_Y_Nueve_Centimos:
  # Art. 191.2, párrafo primero, un céntimo por debajo del umbral: 2.999,99 euros es «inferior a
  # 3.000 euros» y la infracción es leve aunque exista ocultación.
  definition result.unpaid_amount equals $2,999.99
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Base_Tres_Mil_Un_Centimo_Con_Ocultacion:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Base_Tres_Mil_Un_Centimo_Con_Ocultacion:
  # Art. 191.3, párrafo primero: un céntimo por encima del umbral —3.000,01 euros— con ocultación
  # concurrente es grave, y su multa va del 50 al 100 por ciento.
  definition result.unpaid_amount equals $3,000.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 100%
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Base_Superior_Sin_Ocultacion:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Base_Superior_Sin_Ocultacion:
  # Art. 191.2, párrafo primero: «o, siendo superior [a 3.000 euros], no exista ocultación». Es la
  # segunda rama de la regla general de la clase leve.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Base_Cero:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Base_Cero:
  # Art. 191.2, párrafo primero, en el punto inferior de la base de la sanción: $0.00 es «inferior o
  # igual a 3.000 euros». Sin cantidades retenidas dejadas de ingresar no hay incidencia que
  # comparar, así que no concurre el supuesto de las letras c) del art. 191.3 ni del art. 191.4.
  definition result.unpaid_amount equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $0.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Base_Un_Centimo:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Base_Un_Centimo:
  # Art. 191.2, párrafo primero: el primer céntimo de base de la sanción, $0.01, sigue siendo leve.
  definition result.unpaid_amount equals $0.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Documentos_Falsos_Base_Cero:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Documentos_Falsos_Base_Cero:
  # Art. 191.2, párrafo segundo, y art. 191.3, párrafo segundo, letra a): los documentos falsos o
  # falseados excluyen la clase leve «cualquiera que sea la cuantía de la base de la sanción», aunque
  # no sean constitutivos de medio fraudulento.
  definition result.unpaid_amount equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 100%
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Documentos_Falsos_Con_Medio_Fraudulento:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Documentos_Falsos_Con_Medio_Fraudulento:
  # Art. 191.3, párrafo segundo, y art. 191.4, párrafo primero: si los documentos falsos superan el
  # 10 por ciento de la base, el art. 184.3.b) los convierte en medio fraudulento y el llamador
  # activa `fraudulent_means_used`; la muy grave prevalece sobre la grave por el encadenamiento.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 100%
  assertion result.maximum_penalty_percentage = 150%
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Llevanza_Incidencia_Nueve_Noventa_Y_Nueve:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Llevanza_Incidencia_Nueve_Noventa_Y_Nueve:
  # Art. 191.2.b), umbral del 10 por ciento por debajo: una incidencia de la llevanza incorrecta del
  # 9,99 por ciento no alcanza el supuesto de la infracción no leve.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0999
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Llevanza_Incidencia_Diez_Por_Ciento_Exacto:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Llevanza_Incidencia_Diez_Por_Ciento_Exacto:
  # Art. 191.2.b): la incidencia tiene que ser SUPERIOR al 10 por ciento, así que el 10,00 por ciento
  # exacto no alcanza el supuesto y la infracción sigue siendo leve (ADR 003 §1.1).
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Llevanza_Incidencia_Diez_Con_Cero_Uno:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Llevanza_Incidencia_Diez_Con_Cero_Uno:
  # Art. 191.3.b), umbral del 10 por ciento por encima: el 10,01 por ciento ya es grave, cualquiera
  # que sea la cuantía de la base de la sanción.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Llevanza_Incidencia_Cuarenta_Y_Nueve_Noventa_Y_Nueve:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Llevanza_Incidencia_Cuarenta_Y_Nueve_Noventa_Y_Nueve:
  # Art. 191.3.b), umbral del 50 por ciento por debajo: el 49,99 por ciento está dentro del tramo
  # «superior al 10 por ciento e inferior o igual al 50 por ciento».
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.4999
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Llevanza_Incidencia_Cincuenta_Por_Ciento_Exacto:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Llevanza_Incidencia_Cincuenta_Por_Ciento_Exacto:
  # Art. 191.3.b): el 50 por ciento exacto todavía es grave, porque el precepto dice «inferior o
  # igual al 50 por ciento» (ADR 003 §1.1).
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Llevanza_Incidencia_Cincuenta_Con_Cero_Uno_Sin_Medio_Fraudulento:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Llevanza_Incidencia_Cincuenta_Con_Cero_Uno_Sin_Medio_Fraudulento:
  # Art. 191.3.b), umbral del 50 por ciento por encima: la letra b) deja de aplicarse. Sin medios
  # fraudulentos la llevanza incorrecta no lleva la infracción a la muy grave —esa calificación es
  # del art. 184.3.a) 3.º, que el llamador publica en `fraudulent_means_used`—, así que la clase es
  # la leve del art. 191.2.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Llevanza_Incidencia_Cincuenta_Con_Cero_Uno_Con_Medio_Fraudulento:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Llevanza_Incidencia_Cincuenta_Con_Cero_Uno_Con_Medio_Fraudulento:
  # Art. 184.3.a) 3.º y art. 191.4, párrafo primero: con una incidencia de la llevanza incorrecta
  # superior al 50 por ciento concurre un medio fraudulento y la infracción es muy grave.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = VerySerious
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Retenciones_Cuarenta_Y_Nueve_Noventa_Y_Nueve:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Retenciones_Cuarenta_Y_Nueve_Noventa_Y_Nueve:
  # Art. 191.3.c): con cantidades retenidas no ingresadas del 49,99 por ciento de la base de la
  # sanción (4.999,00 sobre 10.000,00) la infracción es grave.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $4,999.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art191_3_Grave_Retenciones_Cincuenta_Por_Ciento_Exacto:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_3_Grave_Retenciones_Cincuenta_Por_Ciento_Exacto:
  # Art. 191.3.c): «un porcentaje inferior o igual al 50 por ciento» —5.000,00 sobre 10.000,00— es
  # grave, y el art. 191.4, párrafo segundo, empieza a aplicarse solo por encima (ADR 003 §1.1).
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $5,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Retenciones_Cincuenta_Con_Cero_Uno:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Retenciones_Cincuenta_Con_Cero_Uno:
  # Art. 191.4, párrafo segundo: «un porcentaje superior al 50 por ciento» —5.001,00 sobre
  # 10.000,00— hace la infracción muy grave aunque no concurran medios fraudulentos.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $5,001.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 100%
  assertion result.maximum_penalty_percentage = 150%
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Retenciones_Noventa_Y_Nueve_Noventa_Y_Nueve:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Retenciones_Noventa_Y_Nueve_Noventa_Y_Nueve:
  # Art. 191.4, párrafo segundo, en el 99,99 por ciento (9.999,00 sobre 10.000,00): sigue siendo muy
  # grave y el perjuicio económico del 100 por ciento del art. 191.5 no concurre, porque no hay
  # devolución obtenida indebidamente.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $9,999.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = VerySerious
  assertion result.economic_damage_is_one_hundred_percent = false
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Retenciones_Cien_Por_Ciento_Exacto:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Retenciones_Cien_Por_Ciento_Exacto:
  # Art. 191.4, párrafo segundo, en el 100,00 por ciento exacto (10.000,00 sobre 10.000,00). El
  # perjuicio económico del 100 por ciento es el del art. 191.5 y no se deduce de este porcentaje,
  # así que la salida sigue siendo `false`.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $10,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = VerySerious
  assertion result.economic_damage_is_one_hundred_percent = false
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Retenciones_Cien_Con_Cero_Uno:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Retenciones_Cien_Con_Cero_Uno:
  # Art. 191.4, párrafo segundo, por encima del 100 por ciento (10.001,00 sobre 10.000,00): la
  # incidencia no se acota en el 100 por cien y la clase no cambia.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $10,001.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = VerySerious
```

```catala
#[test]
declaration scope Test_Art191_2_Leve_Sin_Retenciones_Dejadas_De_Ingresar:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_2_Leve_Sin_Retenciones_Dejadas_De_Ingresar:
  # Arts. 191.3.c) y 191.4, párrafo segundo: el supuesto exige que se hayan dejado de ingresar
  # cantidades retenidas o ingresos a cuenta. Sin esa premisa —0,00 euros— no hay porcentaje que
  # comparar, aunque la base sea de 10.000,00 euros.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_4_Muy_Grave_Retenciones_Base_Un_Centimo:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_4_Muy_Grave_Retenciones_Base_Un_Centimo:
  # Art. 191.4, párrafo segundo, sobre la base de la sanción más pequeña posible, $0.01: un céntimo
  # de retenciones no ingresadas es el 100 por ciento de esa base y supera el 50 por ciento.
  definition result.unpaid_amount equals $0.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.01
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = VerySerious
```

```catala
#[test]
declaration scope Test_Art191_5_Base_Suma_Devolucion_Y_Cuantia_Total_Exacta_Tres_Mil:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_5_Base_Suma_Devolucion_Y_Cuantia_Total_Exacta_Tres_Mil:
  # Art. 191.5: la cuantía no ingresada es la devolución obtenida indebidamente (1.000,00 euros) más
  # la cuantía total que hubiera debido ingresarse (2.000,00 euros). La base resultante, 3.000,00
  # euros exactos, es la frontera del art. 191.2 y pertenece a la clase leve.
  definition result.unpaid_amount equals $0.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $2,000.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.economic_damage_is_one_hundred_percent = true
  assertion result.article_193_penalty_excluded = true
```

```catala
#[test]
declaration scope Test_Art191_5_Base_Suma_Tres_Mil_Un_Centimo_Con_Ocultacion:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_5_Base_Suma_Tres_Mil_Un_Centimo_Con_Ocultacion:
  # Art. 191.5, un céntimo por encima de la frontera: 1.000,00 + 2.000,01 = 3.000,01 euros, que con
  # ocultación es grave por el art. 191.3, párrafo primero.
  definition result.unpaid_amount equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $2,000.01
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
```

```catala
#[test]
declaration scope Test_Art191_5_Devolucion_Positiva_Cuantia_Total_Cero:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_5_Devolucion_Positiva_Cuantia_Total_Cero:
  # Art. 191.5 con la cuantía total que hubiera debido ingresarse en $0,00 —el otro divisor que
  # declara el ticket—: la base es la devolución obtenida indebidamente y las dos consecuencias del
  # apartado se publican igualmente.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.economic_damage_is_one_hundred_percent = true
  assertion result.article_193_penalty_excluded = true
```

```catala
#[test]
declaration scope Test_Art191_5_Sin_Devolucion_Indebida:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_5_Sin_Devolucion_Indebida:
  # Art. 191.5: el supuesto no concurre sin devolución obtenida indebidamente ($0,00), así que la
  # base es la cuantía no ingresada del art. 191.1 y las dos consecuencias del apartado son falsas.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $10,000.00
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

```catala
#[test]
declaration scope Test_Art191_6_Leve_Por_Regularizacion_Posterior:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_6_Leve_Por_Regularizacion_Posterior:
  # Art. 191.6: «No obstante lo dispuesto en los apartados anteriores, siempre constituirá
  # infracción leve» la falta de ingreso regularizada después sin los requisitos del art. 27.4, y
  # prevalece sobre las tres clases anteriores, aquí sobre una muy grave por medios fraudulentos.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $10,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals true
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 50%
  assertion result.maximum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art191_6_No_Aplicable_Con_Requerimiento_Previo:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_6_No_Aplicable_Con_Requerimiento_Previo:
  # Art. 191.6, párrafo segundo: «no será aplicable cuando la autoliquidación presentada incluya
  # ingresos correspondientes a conceptos y períodos impositivos respecto a los que se hubiera
  # notificado previamente un requerimiento». El mismo caso anterior vuelve a ser muy grave.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $10,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals true
  definition result.prior_requirement_for_same_concepts_and_periods equals true
  assertion result.infringement_class = VerySerious
```

```catala
#[test]
declaration scope Test_Art191_Negativo_Cuantia_No_Ingresada_Negativa:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_Negativo_Cuantia_No_Ingresada_Negativa:
  # Arts. 191.1, párrafo cuarto, y ADR 003 §4.1: el precepto no acota la base de la sanción en $0, y
  # una cuantía negativa —fuera de dominio del llamador— conserva su signo en lugar de esconderse
  # detrás de un cero.
  definition result.unpaid_amount equals -$1,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = -$1,000.00
  assertion result.infringement_class = Minor
```

```catala
#[test]
declaration scope Test_Art191_Negativo_Retenciones_Negativas:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_Art191_Negativo_Retenciones_Negativas:
  # Arts. 191.3.c) y 191.4, párrafo segundo: unas retenciones negativas no son «cantidades dejadas de
  # ingresar», así que el supuesto no concurre y la incidencia negativa no se acota en `[0, 1]`.
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals -$1,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.infringement_class = Minor
```
