> Using Lgt_penalty_norm_conflict
> Using Lgt_penalty_common_rules

# Tests de frontera (Coder) — W6-SAN-06 Infracción en supuestos de conflicto en la aplicación de la norma tributaria (art. 206 bis)

Cubre el único `scope` del módulo (`LgtPenaltyNormConflict`): la conjunción del tipo de los
apartados 1 y 2, la clase del apartado 3, la base y el porcentaje del apartado 4 y las dos
remisiones de los apartados 5 y 6.

Los dos umbrales del ticket son **porcentajes fijados por la letra del precepto**, no importes que
se comparen con una entrada: el 50 por ciento de las letras a) y b) del apartado 4, el 15 por ciento
de la letra c) y, en la letra d), el 15 por ciento de las partidas de base imponible y el 50 por
ciento de las de cuota y créditos tributarios aparentes. La frontera se prueba, por tanto, en la
magnitud en la que el texto la fija (`Lgt_late_filing_surcharge`, mismo criterio):

- **15 %.** La fracción se fija exacta en `0.15` (`15%`) para la letra c) y para la letra d) de
  partidas de base; el vecino inferior (14,99 %) y el superior (15,01 %) no son alcanzables, porque
  la letra fija la fracción y no la deduce de ningún dato. El efecto de la frontera se prueba en el
  importe de la multa, que es donde el consumidor hace el único producto `money * decimal`:
  `$14.99` (`u-0.01`), `$15.00` (`u`) y `$15.01` (`u+0.01`).
- **50 %.** La fracción se fija exacta en `0.5` (`50%`) para las letras a) y b) y para la letra d) de
  partidas de cuota y créditos tributarios aparentes, con el mismo criterio; el importe de la multa
  se prueba en `$14.99`, `$15.00` y `$15.01`.
- **$0.** El importe de la letra concurrente se prueba en `$0.00` y en `$0.01`: el punto inferior de
  una cuantía no ingresada, devuelta, solicitada o determinada, que no admite signo negativo.

Clase de entrada del ticket:

- `negative_money`: una cuantía de `-$5,000.00` con el tipo acreditado. No es una deducción en cuota
  ni un sumando de una base: es la magnitud que nombra el precepto y su signo se conserva (ADR 003
  §4.1 y ADR 023 §2), de modo que la base de la sanción y el importe de la multa salen negativos.

## 1. El tipo de los apartados 1 y 2 y la clase del apartado 3

```catala
#[test]
declaration scope Test_Art206_bis_1_a_Falta_De_Ingreso:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_1_a_Falta_De_Ingreso:
  # Art. 206 bis.1.a) con las tres piezas del tipo acreditadas: la base es la cuantía no ingresada y
  # el porcentaje es el 50 por ciento de la letra a) del apartado 4. Art. 206 bis.3: la infracción es
  # grave. Art. 206 bis.5: no se acumula con las de los arts. 191, 193, 194 y 195. Art. 206 bis.6:
  # procede la reducción del art. 188.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $10,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 50%
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_Art206_bis_1_b_Devolucion_Obtenida:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_1_b_Devolucion_Obtenida:
  # Art. 206 bis.1.b) y 4.b): la base es la cantidad devuelta indebidamente y el porcentaje es el 50
  # por ciento. El `improper_items_relate_to_taxable_base` no se lee con este constructor.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $4,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.sanction_base = $4,000.00
  assertion result.penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art206_bis_1_c_Solicitud_Indebida:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_1_c_Solicitud_Indebida:
  # Art. 206 bis.1.c) y 4.c): la base es la cantidad indebidamente solicitada y el porcentaje es el 15
  # por ciento, la fracción exacta `0.15`.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = $2,000.00
  assertion result.penalty_percentage = 15%
  assertion (result.sanction_base * result.penalty_percentage) = $300.00
```

```catala
#[test]
declaration scope Test_Art206_bis_1_d_Partidas_De_Base_Imponible:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_1_d_Partidas_De_Base_Imponible:
  # Art. 206 bis.4.d), primera rama: «si se trata de partidas a compensar o deducir en la base
  # imponible» el porcentaje es el 15 por ciento.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $8,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.sanction_base = $8,000.00
  assertion result.penalty_percentage = 15%
  assertion (result.sanction_base * result.penalty_percentage) = $1,200.00
```

```catala
#[test]
declaration scope Test_Art206_bis_1_d_Partidas_De_Cuota:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_1_d_Partidas_De_Cuota:
  # Art. 206 bis.4.d), segunda rama: «o del 50 % si se trata de partidas a deducir en la cuota o de
  # créditos tributarios aparentes». Misma cuantía que el caso anterior y otro porcentaje.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $8,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = $8,000.00
  assertion result.penalty_percentage = 50%
  assertion (result.sanction_base * result.penalty_percentage) = $4,000.00
```

```catala
#[test]
declaration scope Test_Art206_bis_2_Sin_Regularizacion_Del_Art_15:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_2_Sin_Regularizacion_Del_Art_15:
  # Art. 206 bis.1: sin regularización por la vía del art. 15 no hay tipo, aunque concurra la
  # situación del apartado 1.a) y los dos requisitos del apartado 2: no hay cuantía que sancionar y
  # la base de la sanción es `$0`. El porcentaje es el que la letra del apartado 4 fija para la
  # situación, no un dato del caso.
  definition result.regularisation_under_article_15 equals false
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $10,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = $0
  assertion result.penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art206_bis_2_Sin_Igualdad_Sustancial:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_2_Sin_Igualdad_Sustancial:
  # Art. 206 bis.2: el incumplimiento constituye infracción «exclusivamente cuando se acredite la
  # existencia de igualdad sustancial» con un criterio administrativo. Sin ese hecho no hay tipo.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals false
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = $0
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art206_bis_2_Criterio_Publicado_Despues_Del_Plazo:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_2_Criterio_Publicado_Despues_Del_Plazo:
  # Art. 206 bis.2: el criterio administrativo tiene que ser «hecho público para general conocimiento
  # antes del inicio del plazo para la presentación». Publicado después, el tipo no se acredita.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals false
  definition result.amount equals $8,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.sanction_base = $0
  assertion result.penalty_percentage = 15%
```

## 2. La base de la sanción en sus puntos inferiores

```catala
#[test]
declaration scope Test_Art206_bis_4_Cuantia_Cero:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_Cuantia_Cero:
  # Art. 206 bis.4, punto inferior: una cuantía de `$0.00` con el tipo acreditado. La base es la
  # cuantía tal cual —el precepto no fija otra— y el porcentaje sigue siendo el de la letra.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 50%
```

```catala
#[test]
declaration scope Test_Art206_bis_4_Cuantia_Un_Centimo:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_Cuantia_Un_Centimo:
  # Art. 206 bis.4, un céntimo por encima del punto inferior de la cuantía.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.01
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 15%
```

## 3. Frontera de los porcentajes del apartado 4 en el importe de la multa

```catala
#[test]
declaration scope Test_Art206_bis_4_c_Quince_Por_Ciento_Multa_Antes_Del_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_c_Quince_Por_Ciento_Multa_Antes_Del_Umbral:
  # Art. 206 bis.4.c): frontera del 15 por ciento por debajo, `$14.99` de multa sobre una base de
  # `$99.93` (99,93 × 15 % = 14,9895, que redondea a 14,99 en el único producto).
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $99.93
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 15%
  assertion (result.sanction_base * result.penalty_percentage) = $14.99
```

```catala
#[test]
declaration scope Test_Art206_bis_4_c_Quince_Por_Ciento_Multa_En_El_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_c_Quince_Por_Ciento_Multa_En_El_Umbral:
  # Art. 206 bis.4.c): el umbral exacto, `$15.00` de multa (15,00 × 15 % = 15,00).
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $100.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 15%
  assertion (result.sanction_base * result.penalty_percentage) = $15.00
```

```catala
#[test]
declaration scope Test_Art206_bis_4_c_Quince_Por_Ciento_Multa_Despues_Del_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_c_Quince_Por_Ciento_Multa_Despues_Del_Umbral:
  # Art. 206 bis.4.c): frontera del 15 por ciento por encima, `$15.01` de multa (100,07 × 15 % =
  # 15,0105, que redondea a 15,01).
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $100.07
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 15%
  assertion (result.sanction_base * result.penalty_percentage) = $15.01
```

```catala
#[test]
declaration scope Test_Art206_bis_4_a_Cincuenta_Por_Ciento_Multa_Antes_Del_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_a_Cincuenta_Por_Ciento_Multa_Antes_Del_Umbral:
  # Art. 206 bis.4.a): frontera del 50 por ciento por debajo, `$14.99` de multa (29,98 × 50 % =
  # 14,99).
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $29.98
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 50%
  assertion (result.sanction_base * result.penalty_percentage) = $14.99
```

```catala
#[test]
declaration scope Test_Art206_bis_4_a_Cincuenta_Por_Ciento_Multa_En_El_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_a_Cincuenta_Por_Ciento_Multa_En_El_Umbral:
  # Art. 206 bis.4.a): el umbral exacto, `$15.00` de multa (30,00 × 50 % = 15,00).
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $30.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 50%
  assertion (result.sanction_base * result.penalty_percentage) = $15.00
```

```catala
#[test]
declaration scope Test_Art206_bis_4_a_Cincuenta_Por_Ciento_Multa_Despues_Del_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_a_Cincuenta_Por_Ciento_Multa_Despues_Del_Umbral:
  # Art. 206 bis.4.a): frontera del 50 por ciento por encima, `$15.01` de multa (30,02 × 50 % =
  # 15,01).
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $30.02
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 50%
  assertion (result.sanction_base * result.penalty_percentage) = $15.01
```

```catala
#[test]
declaration scope Test_Art206_bis_4_d_Cincuenta_Por_Ciento_Multa_En_El_Umbral:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_d_Cincuenta_Por_Ciento_Multa_En_El_Umbral:
  # Art. 206 bis.4.d), segunda rama: el 50 por ciento de las partidas de cuota en el umbral exacto,
  # `$15.00` de multa sobre una base de `$30.00`.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $30.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.penalty_percentage = 50%
  assertion (result.sanction_base * result.penalty_percentage) = $15.00
```

## 4. Cuantías negativas (`negative_money`)

```catala
#[test]
declaration scope Test_Art206_bis_4_Cuantia_Negativa_Falta_De_Ingreso:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_Cuantia_Negativa_Falta_De_Ingreso:
  # Art. 206 bis.1.a) y 4.a): una cuantía no ingresada negativa no se acota en `$0`. No es una
  # deducción en cuota ni un sumando de una base, y el precepto no fija suelo para la cuantía: el
  # signo se conserva (ADR 003 §4.1 y ADR 023 §2), de modo que el dato imposible queda a la vista.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$5,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.sanction_base = -$5,000.00
  assertion result.penalty_percentage = 50%
  assertion (result.sanction_base * result.penalty_percentage) = -$2,500.00
```

```catala
#[test]
declaration scope Test_Art206_bis_4_Cuantia_Negativa_Partidas_De_Base:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_Art206_bis_4_Cuantia_Negativa_Partidas_De_Base:
  # Art. 206 bis.1.d) y 4.d), primera rama: partidas improcedentes de base imponible con importe
  # negativo. El 15 por ciento se aplica sobre la cuantía con su signo, sin segundo redondeo.
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$5,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.sanction_base = -$5,000.00
  assertion result.penalty_percentage = 15%
  assertion (result.sanction_base * result.penalty_percentage) = -$750.00
```
