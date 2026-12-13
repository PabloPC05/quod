> Using Lgt_penalty_gradation_and_reductions
> Using Lgt_penalty_common_rules

# Tests (Coder) — W6-SAN-07 Graduación de las sanciones y reducciones (arts. 187 y 188)

Cubre los dos `scope` del módulo: los criterios de graduación del art. 187 (`LgtPenaltyGradation`) y
las reducciones del art. 188 (`LgtPenaltyReduction`).

Umbrales del backlog, con sus literales:

- **$0.** El punto inferior de los importes de la sanción y de los dos denominadores del art. 187 se
  prueba en `$0.00` y en `$0.01`: sin denominador no hay cociente que comparar y la sanción de un
  céntimo conserva su céntimo tras una reducción del 30 por ciento.
- **10 %.** «Cuando el perjuicio económico sea superior al 10 por ciento e inferior o igual al 25 por
  ciento» (art. 187.1.b). Sobre un denominador de `$10,000.00` se prueban `$999.00` (9,99 %),
  `$1,000.00` (10,00 %) y `$1,001.00` (10,01 %): «superior a» es `>`, así que el 10 por ciento exacto
  no incrementa la sanción.
- **25 %.** Tercer punto de la misma escala, con `$2,499.00`, `$2,500.00` y `$2,501.00`: el 25 por
  ciento exacto cierra el primer tramo por su «inferior o igual» y el 25,01 % abre el segundo.
- **50 %.** Cuarto punto, con `$4,999.00`, `$5,000.00` y `$5,001.00`, con el mismo cierre `<=`.
- **75 %.** Quinto punto, con `$7,499.00`, `$7,500.00` y `$7,501.00`, más el 100 por ciento
  (`$10,000.00`) del último tramo.
- **20 %.** «dicho incumplimiento afecte a más del 20 por ciento del importe de las operaciones
  sujetas al deber de facturación» (art. 187.1.c), con `$1,999.00`, `$2,000.00` y `$2,001.00` sobre
  las mismas operaciones de `$10,000.00`.
- **5, 15 y 25 puntos porcentuales.** Los tres incrementos de la comisión repetida (art. 187.1.a),
  uno por cada clase de la sanción anterior: leve, grave y muy grave.
- **65, 30 y 40 por ciento.** Las tres reducciones del art. 188: actas con acuerdo, conformidad y
  pronto pago.

Clases de entrada del ticket:

- `zero_divisor`: los dos denominadores del art. 187 (`total_amount_that_should_have_been_paid` y
  `operations_subject_to_invoicing_duty_amount`) en `$0.00` y en `$0.01`. Con `$0.00` el cociente sale
  `Absent` y el incremento es cero, nunca un `0.0` que afirmaría un perjuicio nulo (ADR 003 §3.e.4).
- `negative_money`: una base de la sanción negativa y un importe afectado negativo, que dejan los dos
  cocientes por debajo de cualquier umbral sin acotarlos a cero.

```catala
#[test]
declaration scope Test_Art187_1_a_Repeticion_Leve:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_a_Repeticion_Leve:
  # Art. 187.1.a): sanción anterior firme dentro de los cuatro años, de la misma naturaleza y leve.
  # «el incremento será de cinco puntos porcentuales», es decir, 0.05 sobre el mínimo de la clase.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 55%
```

```catala
#[test]
declaration scope Test_Art187_1_a_Repeticion_Grave:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_a_Repeticion_Grave:
  # Art. 187.1.a): «Cuando el sujeto infractor hubiera sido sancionado por una infracción grave, el
  # incremento será de 15 puntos porcentuales».
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals Serious
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 65%
```

```catala
#[test]
declaration scope Test_Art187_1_a_Repeticion_Muy_Grave:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_a_Repeticion_Muy_Grave:
  # Art. 187.1.a): «Cuando el sujeto infractor hubiera sido sancionado por una infracción muy grave,
  # el incremento será de 25 puntos porcentuales». Es el punto superior de los tres incrementos.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 75%
```

```catala
#[test]
declaration scope Test_Art187_1_a_Sin_Resolucion_Firme:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_a_Sin_Resolucion_Firme:
  # Art. 187.1.a), párrafo primero: sin resolución firme en vía administrativa dentro de los cuatro
  # años anteriores no hay comisión repetida, aunque la infracción sea de la misma naturaleza y muy
  # grave. El incremento no se aplica.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_a_Distinta_Naturaleza:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_a_Distinta_Naturaleza:
  # Art. 187.1.a), párrafo segundo: la comisión repetida exige que la infracción sancionada sea de la
  # misma naturaleza —mismo artículo del capítulo III, salvo los arts. 191, 192 y 193 entre sí—.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_a_Minimo_De_La_Clase_Cero:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_a_Minimo_De_La_Clase_Cero:
  # Art. 187.1.a): el incremento se suma sobre el mínimo que entrega el llamador, sea cual sea. Con
  # un mínimo de cero el incremento de cinco puntos porcentuales es todo el porcentaje graduado.
  definition result.minimum_penalty_percentage equals 0%
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 5%
```

```catala
#[test]
declaration scope Test_Art187_2_Simultaneidad_De_Los_Criterios:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_2_Simultaneidad_De_Los_Criterios:
  # Art. 187.2: «Los criterios de graduación son aplicables simultáneamente». Concurren la comisión
  # repetida —muy grave, 25 puntos—, el perjuicio económico del 10,01 por ciento —10 puntos— y el
  # incumplimiento sustancial de la facturación, que no añade puntos: 50 + 25 + 10 = 85 por ciento.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.sanction_base equals $1,001.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $2,001.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = true
  assertion result.invoicing_breach_is_substantial = true
  assertion result.reduction_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 85%
```

```catala
#[test]
declaration scope Test_Art187_2_Suma_Sin_Tope:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_2_Suma_Sin_Tope:
  # Art. 187.2: el precepto no fija ningún tope a la suma. Un mínimo del 90 por ciento más 25 puntos
  # de repetición muy grave y 25 puntos de perjuicio del 75,01 por ciento dan 140 por ciento; el
  # módulo no lo recorta ni lo reparte.
  definition result.minimum_penalty_percentage equals 90%
  definition result.prior_sanction_within_four_years equals true
  definition result.prior_infringement_same_nature equals true
  definition result.prior_sanction_class equals VerySerious
  definition result.sanction_base equals $7,501.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 140%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_9_99:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_9_99:
  # Art. 187.1.b): perjuicio económico de 9,99 por ciento sobre una cuantía de $10,000.00. Está por
  # debajo del primer umbral, así que no hay incremento.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $999.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_10_00:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_10_00:
  # Art. 187.1.b): perjuicio económico del 10,00 por ciento exacto. El tramo exige «superior al 10
  # por ciento», así que el valor exacto no incrementa la sanción (ADR 003 §1.1).
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_10_01:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_10_01:
  # Art. 187.1.b): perjuicio económico del 10,01 por ciento. Abre el primer tramo «superior al 10 por
  # ciento e inferior o igual al 25 por ciento», de 10 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $1,001.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 60%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_24_99:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_24_99:
  # Art. 187.1.b): perjuicio económico del 24,99 por ciento, justo por debajo del cierre del primer
  # tramo. Sigue en los 10 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $2,499.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 60%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_25_00:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_25_00:
  # Art. 187.1.b): perjuicio económico del 25,00 por ciento exacto. «inferior o igual al 25 por
  # ciento» cierra el primer tramo con `<=`, así que sigue en 10 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $2,500.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 60%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_25_01:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_25_01:
  # Art. 187.1.b): perjuicio económico del 25,01 por ciento. Abre el segundo tramo «superior al 25
  # por ciento e inferior o igual al 50 por ciento», de 15 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $2,501.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 65%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_49_99:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_49_99:
  # Art. 187.1.b): perjuicio económico del 49,99 por ciento, justo por debajo del cierre del segundo
  # tramo. Sigue en los 15 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $4,999.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 65%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_50_00:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_50_00:
  # Art. 187.1.b): perjuicio económico del 50,00 por ciento exacto. «inferior o igual al 50 por
  # ciento» cierra el segundo tramo con `<=`, así que sigue en 15 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $5,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 65%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_50_01:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_50_01:
  # Art. 187.1.b): perjuicio económico del 50,01 por ciento. Abre el tercer tramo «superior al 50 por
  # ciento e inferior o igual al 75 por ciento», de 20 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $5,001.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 70%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_74_99:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_74_99:
  # Art. 187.1.b): perjuicio económico del 74,99 por ciento, justo por debajo del cierre del tercer
  # tramo. Sigue en los 20 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $7,499.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 70%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_75_00:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_75_00:
  # Art. 187.1.b): perjuicio económico del 75,00 por ciento exacto. «inferior o igual al 75 por
  # ciento» cierra el tercer tramo con `<=`, así que sigue en 20 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $7,500.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 70%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_75_01:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_75_01:
  # Art. 187.1.b): perjuicio económico del 75,01 por ciento. Abre el último tramo, «superior al 75
  # por ciento», de 25 puntos porcentuales.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $7,501.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 75%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Perjuicio_100_00:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Perjuicio_100_00:
  # Art. 187.1.b): una base de la sanción igual a la cuantía que hubiera debido ingresarse es un
  # perjuicio económico del 100 por ciento, el punto superior del último tramo.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $10,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 75%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Denominador_Cero:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Denominador_Cero:
  # Art. 187.1.b): la cuantía que hubiera debido ingresarse es $0.00, así que la relación no está
  # definida. El cociente sale `Absent`, no un 0,0 que afirmaría un perjuicio nulo, y el incremento
  # es cero (ADR 003 §3.e.4).
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Denominador_Un_Centimo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Denominador_Un_Centimo:
  # Art. 187.1.b): el punto inferior del denominador, un céntimo. La relación existe y desborda
  # cualquier umbral del precepto, que admite porcentajes superiores al 100 por ciento.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $0.01
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 75%
```

```catala
#[test]
declaration scope Test_Art187_1_b_Base_Negativa:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_b_Base_Negativa:
  # Art. 187.1.b) con una base de la sanción negativa, fuera de dominio: la relación queda en el
  # -10 por ciento y no alcanza ningún tramo. El importe conserva su signo, no se recorta a cero
  # (ADR 023 §2), y el resultado visible es un incremento nulo.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals -$1,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_c_Facturacion_19_99:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Facturacion_19_99:
  # Art. 187.1.c): el incumplimiento afecta al 19,99 por ciento de las operaciones sujetas al deber
  # de facturación. Está por debajo del umbral del 20 por ciento.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $1,999.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_c_Facturacion_20_00:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Facturacion_20_00:
  # Art. 187.1.c): el incumplimiento afecta al 20,00 por ciento exacto. El texto dice «más del 20 por
  # ciento», así que el valor exacto no alcanza el supuesto (ADR 003 §1.1).
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $2,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_c_Facturacion_20_01:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Facturacion_20_01:
  # Art. 187.1.c): el incumplimiento afecta al 20,01 por ciento de las operaciones y ya es
  # sustancial. El precepto no le asigna puntos de incremento, así que el mínimo no se mueve.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $2,001.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_c_Administracion_No_Conoce_Denominador_Cero:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Administracion_No_Conoce_Denominador_Cero:
  # Art. 187.1.c), segunda rama: «la Administración tributaria no pueda conocer el importe de las
  # operaciones sujetas al deber de facturación». Esa rama no depende de ningún cociente, así que
  # con un importe de operaciones de $0.00 el incumplimiento sigue siendo sustancial.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals true
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
```

```catala
#[test]
declaration scope Test_Art187_1_c_Administracion_No_Conoce_Con_Operaciones:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Administracion_No_Conoce_Con_Operaciones:
  # Art. 187.1.c), segunda rama, con un incumplimiento que no llega al 20 por ciento: la rama del
  # desconocimiento del importe basta por sí sola para que el incumplimiento sea sustancial.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $1,000.00
  definition result.administration_cannot_know_invoicing_amount equals true
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
```

```catala
#[test]
declaration scope Test_Art187_1_c_Denominador_Cero_Sin_La_Rama_De_Conocimiento:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Denominador_Cero_Sin_La_Rama_De_Conocimiento:
  # Art. 187.1.c): sin operaciones declaradas y sin la segunda rama, la incidencia del
  # incumplimiento no está definida y no puede superar el 20 por ciento (ADR 003 §3.e.4).
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.01
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
```

```catala
#[test]
declaration scope Test_Art187_1_c_Denominador_Un_Centimo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Denominador_Un_Centimo:
  # Art. 187.1.c): el punto inferior del denominador, un céntimo de operaciones, con un importe
  # afectado del 100 por ciento de ellas.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.01
  definition result.invoicing_breach_affected_amount equals $0.01
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
```

```catala
#[test]
declaration scope Test_Art187_1_c_Importe_Afectado_Negativo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Importe_Afectado_Negativo:
  # Art. 187.1.c) con un importe afectado negativo, fuera de dominio: la incidencia queda en el
  # -5 por ciento y no alcanza el umbral del 20 por ciento. El importe conserva su signo (ADR 023
  # §2) y el resultado visible es un incumplimiento no sustancial.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals -$500.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = false
```

```catala
#[test]
declaration scope Test_Art187_1_c_Sin_Incremento_En_Puntos:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_c_Sin_Incremento_En_Puntos:
  # Art. 187.1.c): el precepto no fija puntos de incremento para el incumplimiento de la obligación
  # de facturación, a diferencia de las letras a) y b). Aun con un incumplimiento del 100 por ciento
  # el mínimo de la clase no se mueve.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $10,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.invoicing_breach_is_substantial = true
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_d_Acta_Con_Acuerdo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_d_Acta_Con_Acuerdo:
  # Art. 187.1.d): «el obligado tributario suscriba un acta con acuerdo». El acuerdo no incrementa el
  # mínimo: abre la reducción del art. 188.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  assertion result.reduction_criterion_applies = true
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art187_1_d_Conformidad:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_1_d_Conformidad:
  # Art. 187.1.d), párrafo segundo: la conformidad tácita de la verificación de datos y la
  # comprobación limitada cuando la liquidación no se recurre entra como hecho del llamador.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.operations_subject_to_invoicing_duty_amount equals $0.00
  definition result.invoicing_breach_affected_amount equals $0.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  assertion result.reduction_criterion_applies = true
```

```catala
#[test]
declaration scope Test_Art187_Sin_Criterios:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation

scope Test_Art187_Sin_Criterios:
  # Art. 187.1: sin ninguna de las cuatro circunstancias el mínimo de la clase no se gradua y las
  # tres salidas booleanas del módulo son falsas.
  definition result.minimum_penalty_percentage equals 0.5
  definition result.prior_sanction_within_four_years equals false
  definition result.prior_infringement_same_nature equals false
  definition result.prior_sanction_class equals Minor
  definition result.sanction_base equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals $10,000.00
  definition result.operations_subject_to_invoicing_duty_amount equals $10,000.00
  definition result.invoicing_breach_affected_amount equals $1,000.00
  definition result.administration_cannot_know_invoicing_amount equals false
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  assertion result.repetition_criterion_applies = false
  assertion result.invoicing_breach_is_substantial = false
  assertion result.reduction_criterion_applies = false
  assertion result.graded_minimum_penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art188_1_Actas_Con_Acuerdo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_1_Actas_Con_Acuerdo:
  # Art. 188.1.a): «Un 65 por ciento en los supuestos de actas con acuerdo previstos en el artículo
  # 155». El párrafo tercero del apartado 3 excluye en ellas la reducción por pronto pago, aunque el
  # ingreso se haga en plazo y sin recurso.
  definition result.sanction_amount equals $1,000.00
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 65%
  assertion result.amount_after_first_reduction = $350.00
  assertion result.prompt_payment_reduction_percentage = 0%
  assertion result.reduced_sanction_amount = $350.00
```

```catala
#[test]
declaration scope Test_Art188_1_Actas_Con_Acuerdo_Sin_Pronto_Pago:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_1_Actas_Con_Acuerdo_Sin_Pronto_Pago:
  # Art. 188.1.a) sin la reducción del apartado 3: el 65 por ciento es la única reducción.
  definition result.sanction_amount equals $1,000.00
  definition result.agreement_with_tax_administration equals true
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 65%
  assertion result.amount_after_first_reduction = $350.00
  assertion result.prompt_payment_reduction_percentage = 0%
  assertion result.reduced_sanction_amount = $350.00
```

```catala
#[test]
declaration scope Test_Art188_1_Conformidad:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_1_Conformidad:
  # Art. 188.1.b): «Un 30 por ciento en los supuestos de conformidad», sin la reducción del
  # apartado 3.
  definition result.sanction_amount equals $1,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 30%
  assertion result.amount_after_first_reduction = $700.00
  assertion result.prompt_payment_reduction_percentage = 0%
  assertion result.reduced_sanction_amount = $700.00
```

```catala
#[test]
declaration scope Test_Art188_1_Conformidad_Y_Pronto_Pago:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_1_Conformidad_Y_Pronto_Pago:
  # Art. 188.3: el 40 por ciento se aplica «una vez aplicada, en su caso, la reducción por
  # conformidad», es decir, sobre el importe restante después del 30 por ciento: 700 · 0,60 = 420.
  definition result.sanction_amount equals $1,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 30%
  assertion result.amount_after_first_reduction = $700.00
  assertion result.prompt_payment_reduction_percentage = 40%
  assertion result.reduced_sanction_amount = $420.00
```

```catala
#[test]
declaration scope Test_Art188_3_Pronto_Pago_Sin_Conformidad:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_3_Pronto_Pago_Sin_Conformidad:
  # Art. 188.3: sin acuerdo ni conformidad, la única reducción es la del 40 por ciento por el ingreso
  # total en plazo sin recurso o reclamación.
  definition result.sanction_amount equals $1,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 0%
  assertion result.amount_after_first_reduction = $1,000.00
  assertion result.prompt_payment_reduction_percentage = 40%
  assertion result.reduced_sanction_amount = $600.00
```

```catala
#[test]
declaration scope Test_Art188_Sin_Reduccion:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_Sin_Reduccion:
  # Art. 188.1 y 188.3: sin actas con acuerdo, sin conformidad y sin pronto pago no hay reducción y
  # el importe de la sanción se mantiene íntegro.
  definition result.sanction_amount equals $1,000.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals false
  definition result.prompt_payment_without_appeal equals false
  assertion result.first_reduction_percentage = 0%
  assertion result.amount_after_first_reduction = $1,000.00
  assertion result.prompt_payment_reduction_percentage = 0%
  assertion result.reduced_sanction_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Art188_1_Redondeo_Unico_Por_Tramo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_1_Redondeo_Unico_Por_Tramo:
  # Art. 188.1.b) y 188.3 sobre un importe con céntimos: cada reducción es un solo producto sobre el
  # importe del tramo anterior y redondea una sola vez al céntimo (ADR 003 §3.d):
  # 234,56 · 0,70 = 164,192 → $164.19; y 164,19 · 0,60 = 98,514 → $98.51.
  definition result.sanction_amount equals $234.56
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 30%
  assertion result.amount_after_first_reduction = $164.19
  assertion result.prompt_payment_reduction_percentage = 40%
  assertion result.reduced_sanction_amount = $98.51
```

```catala
#[test]
declaration scope Test_Art188_Sancion_Cero:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_Sancion_Cero:
  # Art. 188.1 y 188.3 en el punto inferior: la sanción de $0.00 no se reduce, sigue siendo $0.00 en
  # las dos etapas.
  definition result.sanction_amount equals $0.00
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.amount_after_first_reduction = $0.00
  assertion result.reduced_sanction_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art188_Sancion_Un_Centimo:
  output result scope Lgt_penalty_gradation_and_reductions.LgtPenaltyReduction

scope Test_Art188_Sancion_Un_Centimo:
  # Art. 188.1.b) y 188.3 con la sanción de un céntimo: 0,01 · 0,70 = 0,007 → $0.01 y
  # 0,01 · 0,60 = 0,006 → $0.01. Cada tramo redondea una sola vez al céntimo (ADR 003 §3.d).
  definition result.sanction_amount equals $0.01
  definition result.agreement_with_tax_administration equals false
  definition result.conformity_of_the_interested_party equals true
  definition result.prompt_payment_without_appeal equals true
  assertion result.first_reduction_percentage = 30%
  assertion result.amount_after_first_reduction = $0.01
  assertion result.prompt_payment_reduction_percentage = 40%
  assertion result.reduced_sanction_amount = $0.01
```
