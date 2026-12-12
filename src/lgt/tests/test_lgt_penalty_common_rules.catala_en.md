> Using Lgt_penalty_common_rules

# Tests (Coder) — W6-SAN-02 Calificación de las infracciones: clases, ocultación, medios fraudulentos y base de la sanción (art. 184)

Cubre los tres `scope` del módulo: la unidad de calificación y la aplicación sobre la base de la
sanción del art. 184.1, párrafo segundo (`LgtPenaltyBaseApplication`), la ocultación de datos del
art. 184.2 (`LgtOcultation`) y los medios fraudulentos del art. 184.3 (`LgtFraudulentMeans`).

Umbrales del backlog, con sus literales:

- **$0.** El cociente que el art. 184.2 y el art. 184.3.a) 3.º y b) hacen sobre la base de la
  sanción no está definido con base cero: se prueba en `$0.00` y en `$0.01`. El punto inferior de
  la escala no es un importe negativo, que no es una base de la sanción.
- **10 %.** «La incidencia de la deuda derivada de la ocultación … sea superior al 10 por ciento»
  (art. 184.2) y «un porcentaje superior al 10 por ciento de la base de la sanción»
  (art. 184.3.b). Se prueba con los tres literales de la incidencia sobre una base de
  `$10,000.00`: `$999.00` (9,99 %), `$1,000.00` (10,00 %) y `$1,001.00` (10,01 %), porque
  «superior a» es `>` y el valor exacto del umbral no cumple (ADR 003 §1.1).
- **50 %.** «La incidencia de la llevanza incorrecta de los libros o registros represente un
  porcentaje superior al 50 por ciento del importe de la base de la sanción» (art. 184.3.a) 3.º),
  con los mismos tres literales: `$4,999.00` (49,99 %), `$5,000.00` (50,00 %) y `$5,001.00`
  (50,01 %).

Clases de entrada del ticket:

- `zero_divisor`: base de la sanción de `$0.00` en los tres `scope`; el cociente sale `Absent` y
  la salida booleana correspondiente es `false` (ADR 003 §3.e.4).
- `negative_money`: un importe de la deuda ocultada y otro de la llevanza incorrecta negativos, que
  dejan la incidencia por debajo de cualquier umbral sin acotarla.

```catala
#[test]
declaration scope Test_Art184_1_Base_General:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_Art184_1_Base_General:
  # Art. 184.1, párrafo segundo: fuera del supuesto del art. 191.6, la sanción se aplica sobre la
  # totalidad de la base de la sanción y la calificación es unitaria.
  definition result.sanction_base_amount equals $10,000.00
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = $10,000.00
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true
```

```catala
#[test]
declaration scope Test_Art184_1_Base_Sancion_Cero:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_Art184_1_Base_Sancion_Cero:
  # Art. 184.1, párrafo segundo, en el punto inferior: base de la sanción de $0.00. El precepto no
  # acota ni corrige la base del precepto tipificador.
  definition result.sanction_base_amount equals $0.00
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = $0.00
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true
```

```catala
#[test]
declaration scope Test_Art184_1_Base_Sancion_Un_Centimo:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_Art184_1_Base_Sancion_Un_Centimo:
  # Art. 184.1, párrafo segundo: un céntimo por encima del punto inferior.
  definition result.sanction_base_amount equals $0.01
  definition result.falls_under_article_191_six equals false
  assertion result.sanction_base = $0.01
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = true
```

```catala
#[test]
declaration scope Test_Art184_1_Supuesto_Art_191_Seis:
  output result scope Lgt_penalty_common_rules.LgtPenaltyBaseApplication

scope Test_Art184_1_Supuesto_Art_191_Seis:
  # Art. 184.1, párrafo segundo: «salvo en el supuesto del apartado 6 del artículo 191». La base de
  # la sanción no cambia y la calificación sigue siendo unitaria; lo que no se cumple es la
  # aplicación sobre la totalidad de la base.
  definition result.sanction_base_amount equals $10,000.00
  definition result.falls_under_article_191_six equals true
  assertion result.sanction_base = $10,000.00
  assertion result.unitary_classification = true
  assertion result.penalty_applies_over_whole_sanction_base = false
```

```catala
#[test]
declaration scope Test_Art184_2_Sin_Hecho_Objetivo:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Sin_Hecho_Objetivo:
  # Art. 184.2: sin ninguna de las dos ramas del hecho objetivo no hay ocultación, aunque la
  # incidencia de la deuda sobre la base sea del 50 por ciento.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals false
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $5,000.00
  definition result.sanction_base equals $10,000.00
  assertion result.ocultation_exists = false
```

```catala
#[test]
declaration scope Test_Art184_2_Incidencia_Nueve_Noventa_Y_Nueve_Por_Ciento:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Incidencia_Nueve_Noventa_Y_Nueve_Por_Ciento:
  # Art. 184.2, umbral del 10 por ciento por debajo: 999,00 / 10.000,00 = 9,99 %.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $999.00
  definition result.sanction_base equals $10,000.00
  assertion result.ocultation_exists = false
```

```catala
#[test]
declaration scope Test_Art184_2_Incidencia_Diez_Por_Ciento_Exacto:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Incidencia_Diez_Por_Ciento_Exacto:
  # Art. 184.2: la incidencia tiene que ser SUPERIOR al 10 por ciento; con 1.000,00 / 10.000,00 =
  # 10,00 % exacto no hay ocultación.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $1,000.00
  definition result.sanction_base equals $10,000.00
  assertion result.ocultation_exists = false
```

```catala
#[test]
declaration scope Test_Art184_2_Incidencia_Diez_Con_Cero_Uno_Por_Ciento:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Incidencia_Diez_Con_Cero_Uno_Por_Ciento:
  # Art. 184.2, umbral del 10 por ciento por encima: 1.001,00 / 10.000,00 = 10,01 %.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $1,001.00
  definition result.sanction_base equals $10,000.00
  assertion result.ocultation_exists = true
```

```catala
#[test]
declaration scope Test_Art184_2_Hecho_Objetivo_Por_Omision:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Hecho_Objetivo_Por_Omision:
  # Art. 184.2, segunda rama del hecho objetivo: «se omitan total o parcialmente operaciones,
  # ingresos, rentas, productos, bienes o cualquier otro dato», con incidencia del 10,01 por
  # ciento. Basta una de las dos ramas.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals false
  definition result.operations_income_or_other_data_partially_omitted equals true
  definition result.debt_derived_from_ocultation equals $1,001.00
  definition result.sanction_base equals $10,000.00
  assertion result.ocultation_exists = true
```

```catala
#[test]
declaration scope Test_Art184_2_Base_Sancion_Cero:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Base_Sancion_Cero:
  # Art. 184.2 con base de la sanción de $0.00: el cociente no está definido, se publica `Absent`
  # y no hay ocultación que afirmar (ADR 003 §3.e.4).
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals true
  definition result.debt_derived_from_ocultation equals $5,000.00
  definition result.sanction_base equals $0.00
  assertion result.ocultation_exists = false
```

```catala
#[test]
declaration scope Test_Art184_2_Base_Sancion_Un_Centimo_Con_Deuda:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Base_Sancion_Un_Centimo_Con_Deuda:
  # Art. 184.2 con base de la sanción de $0.01 y una deuda ocultada igual a la base: la incidencia
  # es del 100 por ciento, muy por encima del umbral del 10 por ciento.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $0.01
  definition result.sanction_base equals $0.01
  assertion result.ocultation_exists = true
```

```catala
#[test]
declaration scope Test_Art184_2_Base_Sancion_Un_Centimo_Sin_Deuda:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Base_Sancion_Un_Centimo_Sin_Deuda:
  # Art. 184.2 con base de la sanción de $0.01 y deuda ocultada de $0.00: la incidencia es del
  # 0 por ciento y no supera el umbral.
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals $0.00
  definition result.sanction_base equals $0.01
  assertion result.ocultation_exists = false
```

```catala
#[test]
declaration scope Test_Art184_2_Deuda_Negativa:
  output result scope Lgt_penalty_common_rules.LgtOcultation

scope Test_Art184_2_Deuda_Negativa:
  # Una deuda derivada de la ocultación negativa es un dato del llamador fuera de dominio: el
  # precepto no acota la deuda en $0 y la incidencia resultante queda por debajo del umbral
  # (ADR 003 §4.1 y §4.4).
  definition result.declaration_not_filed_or_with_inexistent_or_false_data equals true
  definition result.operations_income_or_other_data_partially_omitted equals false
  definition result.debt_derived_from_ocultation equals -$1,000.00
  definition result.sanction_base equals $10,000.00
  assertion result.ocultation_exists = false
```

```catala
#[test]
declaration scope Test_Art184_3_a_1_Incumplimiento_Absoluto:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_a_1_Incumplimiento_Absoluto:
  # Art. 184.3.a) 1.º: el incumplimiento absoluto de la obligación de llevanza es anomalía
  # sustancial sin ningún umbral de incidencia.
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
```

```catala
#[test]
declaration scope Test_Art184_3_a_2_Contabilidades_Distintas:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_a_2_Contabilidades_Distintas:
  # Art. 184.3.a) 2.º: la llevanza de contabilidades distintas que no permitan conocer la
  # verdadera situación de la empresa es anomalía sustancial, también sin umbral.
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
```

```catala
#[test]
declaration scope Test_Art184_3_a_3_Incidencia_Cuarenta_Y_Nueve_Noventa_Y_Nueve:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_a_3_Incidencia_Cuarenta_Y_Nueve_Noventa_Y_Nueve:
  # Art. 184.3.a) 3.º, umbral del 50 por ciento por debajo: 4.999,00 / 10.000,00 = 49,99 %.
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
```

```catala
#[test]
declaration scope Test_Art184_3_a_3_Incidencia_Cincuenta_Por_Ciento_Exacto:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_a_3_Incidencia_Cincuenta_Por_Ciento_Exacto:
  # Art. 184.3.a) 3.º: la incidencia tiene que ser SUPERIOR al 50 por ciento; con 5.000,00 /
  # 10.000,00 = 50,00 % exacto no hay anomalía sustancial.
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
```

```catala
#[test]
declaration scope Test_Art184_3_a_3_Incidencia_Cincuenta_Con_Cero_Uno:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_a_3_Incidencia_Cincuenta_Con_Cero_Uno:
  # Art. 184.3.a) 3.º, umbral del 50 por ciento por encima: 5.001,00 / 10.000,00 = 50,01 %.
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $5,001.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true
```

```catala
#[test]
declaration scope Test_Art184_3_a_3_Sin_Llevanza_Incorrecta:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_a_3_Sin_Llevanza_Incorrecta:
  # Art. 184.3.a) 3.º: si no hay llevanza incorrecta, el importe afectado no puede calificar la
  # anomalía, por alto que sea.
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $9,000.00
  definition result.false_or_falsified_documents_used equals false
  definition result.false_documents_affected_amount equals $0.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false
```

```catala
#[test]
declaration scope Test_Art184_3_b_Documentos_Nueve_Noventa_Y_Nueve_Por_Ciento:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_b_Documentos_Nueve_Noventa_Y_Nueve_Por_Ciento:
  # Art. 184.3.b), umbral del 10 por ciento por debajo: 999,00 / 10.000,00 = 9,99 %. No es medio
  # fraudulento, aunque el empleo de documentos falsos se haya producido.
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
```

```catala
#[test]
declaration scope Test_Art184_3_b_Documentos_Diez_Por_Ciento_Exacto:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_b_Documentos_Diez_Por_Ciento_Exacto:
  # Art. 184.3.b): el precepto exige una incidencia SUPERIOR al 10 por ciento; con 1.000,00 /
  # 10.000,00 = 10,00 % exacto los documentos falsos no son medio fraudulento.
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
```

```catala
#[test]
declaration scope Test_Art184_3_b_Documentos_Diez_Con_Cero_Uno_Por_Ciento:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_b_Documentos_Diez_Con_Cero_Uno_Por_Ciento:
  # Art. 184.3.b), umbral del 10 por ciento por encima: 1.001,00 / 10.000,00 = 10,01 %.
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals false
  definition result.incorrect_bookkeeping_affected_amount equals $0.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $1,001.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = true
```

```catala
#[test]
declaration scope Test_Art184_3_b_Sin_Empleo_De_Documentos:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_b_Sin_Empleo_De_Documentos:
  # Art. 184.3.b): sin el empleo de los documentos falsos o falseados, su importe no basta para
  # calificar el medio fraudulento.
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
```

```catala
#[test]
declaration scope Test_Art184_3_c_Personas_Interpuestas:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_c_Personas_Interpuestas:
  # Art. 184.3.c): la utilización de personas o entidades interpuestas es medio fraudulento sin
  # ningún umbral de incidencia, y no es anomalía contable.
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
```

```catala
#[test]
declaration scope Test_Art184_3_Base_Sancion_Cero:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_Base_Sancion_Cero:
  # Art. 184.3 con base de la sanción de $0.00: los dos cocientes del precepto no están definidos,
  # se publican `Absent` y ninguno de los dos umbrales se puede superar (ADR 003 §3.e.4). Las
  # anomalías sin umbral de las letras a) 1.º y 2.º y el medio de la letra c) siguen valiendo.
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $5,000.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $5,000.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false
```

```catala
#[test]
declaration scope Test_Art184_3_Base_Sancion_Un_Centimo:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_Base_Sancion_Un_Centimo:
  # Art. 184.3 con base de la sanción de $0.01 y el importe afectado igual a la base: las dos
  # incidencias son del 100 por ciento y superan el umbral de su letra.
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals $0.01
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals $0.01
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $0.01
  assertion result.substantial_accounting_anomaly = true
  assertion result.fraudulent_means_used = true
```

```catala
#[test]
declaration scope Test_Art184_3_Importe_Afectado_Negativo:
  output result scope Lgt_penalty_common_rules.LgtFraudulentMeans

scope Test_Art184_3_Importe_Afectado_Negativo:
  # Un importe afectado negativo es un dato del llamador fuera de dominio: el precepto no acota en
  # $0 los importes que mide y la incidencia resultante queda por debajo de los dos umbrales
  # (ADR 003 §4.1 y §4.4).
  definition result.absolute_failure_to_keep_accounting_or_books equals false
  definition result.separate_accountings_not_disclosing_true_position equals false
  definition result.incorrect_keeping_of_books equals true
  definition result.incorrect_bookkeeping_affected_amount equals -$5,000.00
  definition result.false_or_falsified_documents_used equals true
  definition result.false_documents_affected_amount equals -$1,000.00
  definition result.interposed_persons_used_to_conceal_identity equals false
  definition result.sanction_base equals $10,000.00
  assertion result.substantial_accounting_anomaly = false
  assertion result.fraudulent_means_used = false
```
