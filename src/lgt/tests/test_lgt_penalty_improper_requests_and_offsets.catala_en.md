> Using Lgt_penalty_improper_requests_and_offsets
> Using Lgt_penalty_common_rules

# Tests (Coder) — W6-SAN-05 Solicitud indebida de devoluciones y beneficios fiscales y partidas improcedentes (arts. 194 y 195)

Cubre los tres `scope` del módulo: la solicitud indebida de devoluciones del art. 194.1
(`LgtPenaltyImproperRefundRequest`), la de beneficios o incentivos fiscales del art. 194.2
(`LgtPenaltyImproperBenefitRequest`) y las partidas improcedentes y créditos aparentes de los
arts. 195.1 a 195.3 (`LgtPenaltyImproperItems`).

Umbrales del backlog, con sus literales:

- **$300.00.** Es la multa pecuniaria fija del art. 194.2: un importe cerrado, sin ningún dato del
  llamador del que dependa, de modo que la frontera no puede moverlo. Se prueba con los tres
  literales sobre la base del art. 194.1 de la misma norma —`$299.99`, `$300.00` y `$300.01`—, que
  confirman las dos cosas que el texto exige: el tipo del 15 por ciento del art. 194.1 no tiene
  mínimo y la base pasa tal cual, porque los 300 euros son la multa fija del apartado 2 y no un
  suelo de la base del apartado 1. El importe fijo se afirma además, literal, en los tres casos del
  art. 194.2.
- **15 %.** «multa pecuniaria proporcional del 15 por ciento» del art. 194.1 y «del 15 por ciento si
  se trata de partidas a compensar o deducir en la base imponible» del art. 195.2. No es un umbral
  con dos lados —el texto fija un tipo, no una frontera—, así que se afirma en cada rama: el art.
  194.1 con cualquier base y el art. 195.2 con la partida de la base.
- **50 %.** «o del 50 por ciento si se trata de partidas a deducir en la cuota o de créditos
  tributarios aparentes» del art. 195.2, afirmado en las dos ramas que lo activan.

Clases de entrada del ticket:

- `negative_money`: una cantidad solicitada negativa y un importe improcedente negativo. Los dos son
  datos del llamador fuera de dominio: el precepto no los acota y conservan su signo (ADR 023 §2).

```catala
#[test]
declaration scope Test_Art194_1_Infraccion_Grave_Por_Solicitud_Indebida:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Infraccion_Grave_Por_Solicitud_Indebida:
  # Art. 194.1: solicitud indebida de una devolución que no se ha obtenido. La infracción concurre,
  # es grave, la base es la cantidad indebidamente solicitada y el tipo es el 15 por ciento.
  definition result.improperly_requested_refund_amount equals $5,000.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $5,000.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Devolucion_Si_Obtenida:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Devolucion_Si_Obtenida:
  # Art. 194.1: la infracción exige que la devolución no se haya obtenido. Con la devolución
  # obtenida la conducta es la del art. 193 y este precepto no se aplica (`infringement_exists` es
  # `false`); la clase, la base y el tipo siguen siendo los que el apartado fija para su tipo, y la
  # sanción no se liquida si la primera salida no concurre.
  definition result.improperly_requested_refund_amount equals $5,000.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals true
  assertion result.infringement_exists = false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $5,000.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Sin_Omision_Ni_Datos_Falsos:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Sin_Omision_Ni_Datos_Falsos:
  # Art. 194.1: sin la omisión de datos relevantes ni la inclusión de datos falsos no hay conducta
  # típica, aunque la devolución no se haya obtenido.
  definition result.improperly_requested_refund_amount equals $5,000.00
  definition result.relevant_data_omitted_or_false_data_included equals false
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $5,000.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Solicitud_Cero:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Solicitud_Cero:
  # Art. 194.1 en el punto inferior de la base: la cantidad indebidamente solicitada es `$0.00`. El
  # precepto no pone mínimo a la base —el mínimo de 300 euros es la multa fija del otro apartado—,
  # así que la base es cero y el tipo no cambia.
  definition result.improperly_requested_refund_amount equals $0.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Solicitud_Un_Centimo:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Solicitud_Un_Centimo:
  # Art. 194.1: un céntimo de cantidad indebidamente solicitada, el primer importe positivo de la
  # base.
  definition result.improperly_requested_refund_amount equals $0.01
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Solicitud_Negativa:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Solicitud_Negativa:
  # Clase de entrada `negative_money`: una cantidad solicitada negativa es un dato del llamador
  # fuera de dominio. El art. 194.1 no acota la base en `$0` y el importe conserva su signo
  # (ADR 023 §2).
  definition result.improperly_requested_refund_amount equals -$1,000.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = -$1,000.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Base_Nueve_Nueve_Nueve_Centimos_Bajo_Trescientos:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Base_Nueve_Nueve_Nueve_Centimos_Bajo_Trescientos:
  # Art. 194.1, frontera de los 300 euros por debajo: la base es `$299.99`. Los 300 euros del art.
  # 194.2 son una multa fija del otro apartado, no un suelo de esta base ni un mínimo de este tipo,
  # así que la base es la cantidad solicitada y el porcentaje sigue siendo el 15 por ciento.
  definition result.improperly_requested_refund_amount equals $299.99
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $299.99
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Base_Exactamente_Trescientos:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Base_Exactamente_Trescientos:
  # Art. 194.1, frontera de los 300 euros en el límite exacto: la base es `$300.00` y la salida no
  # cambia respecto de los dos céntimos vecinos, que es lo que fija que el importe sea una multa fija
  # del art. 194.2 y no una frontera de este apartado.
  definition result.improperly_requested_refund_amount equals $300.00
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $300.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_1_Base_Nueve_Nueve_Nueve_Centimos_Sobre_Trescientos:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperRefundRequest

scope Test_Art194_1_Base_Nueve_Nueve_Nueve_Centimos_Sobre_Trescientos:
  # Art. 194.1, frontera de los 300 euros por encima: la base es `$300.01`, sin cambio de tipo ni de
  # clase.
  definition result.improperly_requested_refund_amount equals $300.01
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.refund_actually_obtained equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $300.01
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art194_2_Multa_Fija_Trescientos_Euros:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_Art194_2_Multa_Fija_Trescientos_Euros:
  # Art. 194.2: solicitud indebida de un beneficio fiscal sin que proceda sanción de los arts. 191,
  # 192, 195 ni 194.1. La infracción es grave y la sanción es la multa pecuniaria fija de 300 euros,
  # sin base ni porcentaje.
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals false
  assertion result.infringement_exists = true
  assertion result.infringement_class = Serious
  assertion result.fixed_penalty_amount = $300.00
```

```catala
#[test]
declaration scope Test_Art194_2_Sancion_Por_Otro_Articulo:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_Art194_2_Sancion_Por_Otro_Articulo:
  # Art. 194.2: «siempre que … no proceda imponer al mismo sujeto sanción por alguna de las
  # infracciones previstas en los artículos 191, 192 ó 195 de esta ley, o en el primer apartado de
  # este artículo». Con esa sanción concurrente la infracción de este apartado no concurre, y el
  # importe fijo sigue siendo el del texto.
  definition result.relevant_data_omitted_or_false_data_included equals true
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals true
  assertion result.infringement_exists = false
  assertion result.infringement_class = Serious
  assertion result.fixed_penalty_amount = $300.00
```

```catala
#[test]
declaration scope Test_Art194_2_Sin_Omision_Ni_Datos_Falsos:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperBenefitRequest

scope Test_Art194_2_Sin_Omision_Ni_Datos_Falsos:
  # Art. 194.2: sin la omisión de datos relevantes ni la inclusión de datos falsos no hay conducta
  # típica, aunque no proceda ninguna otra sanción.
  definition result.relevant_data_omitted_or_false_data_included equals false
  definition result.other_penalty_under_articles_191_192_195_or_194_one equals false
  assertion result.infringement_exists = false
  assertion result.infringement_class = Serious
  assertion result.fixed_penalty_amount = $300.00
```

```catala
#[test]
declaration scope Test_Art195_2_Partida_En_La_Base_Quince_Por_Ciento:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_Art195_2_Partida_En_La_Base_Quince_Por_Ciento:
  # Art. 195.2: una partida a compensar o deducir en la base imponible lleva el 15 por ciento. La
  # clase es grave (art. 195.1), la base es el importe de la cantidad indebidamente determinada y la
  # deducción del art. 195.3 concurre.
  definition result.improper_item_kind equals TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $10,000.00
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 15%
  assertion result.later_penalties_deduction_applies = true
```

```catala
#[test]
declaration scope Test_Art195_2_Partida_En_La_Cuota_Cincuenta_Por_Ciento:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_Art195_2_Partida_En_La_Cuota_Cincuenta_Por_Ciento:
  # Art. 195.2: una partida a deducir en la cuota lleva el 50 por ciento. La base y la clase no
  # cambian con la naturaleza de la partida.
  definition result.improper_item_kind equals TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals $10,000.00
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $10,000.00
  assertion result.penalty_percentage = 50%
  assertion result.later_penalties_deduction_applies = true
```

```catala
#[test]
declaration scope Test_Art195_2_Credito_Tributario_Aparente_Cincuenta_Por_Ciento:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_Art195_2_Credito_Tributario_Aparente_Cincuenta_Por_Ciento:
  # Art. 195.2: los créditos tributarios aparentes llevan el mismo 50 por ciento que las partidas a
  # deducir en la cuota, porque el precepto agrupa las dos cosas en la misma rama.
  definition result.improper_item_kind equals ApparentTaxCredit
  definition result.improperly_determined_or_credited_amount equals $4,500.00
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $4,500.00
  assertion result.penalty_percentage = 50%
  assertion result.later_penalties_deduction_applies = true
```

```catala
#[test]
declaration scope Test_Art195_1_Importe_Cero:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_Art195_1_Importe_Cero:
  # Art. 195.1 en el punto inferior de la base: ninguna cantidad indebidamente determinada. El
  # precepto no pone mínimo a la base ni la acota, y el tipo del apartado 2 no depende del importe.
  definition result.improper_item_kind equals TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $0.00
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art195_1_Importe_Un_Centimo:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_Art195_1_Importe_Un_Centimo:
  # Art. 195.1: un céntimo de cantidad indebidamente determinada, el primer importe positivo de la
  # base.
  definition result.improper_item_kind equals TaxableBaseOffsetOrDeductionItem
  definition result.improperly_determined_or_credited_amount equals $0.01
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 15%
```

```catala
#[test]
declaration scope Test_Art195_1_Importe_Negativo:
  output result scope Lgt_penalty_improper_requests_and_offsets.LgtPenaltyImproperItems

scope Test_Art195_1_Importe_Negativo:
  # Clase de entrada `negative_money`: un importe improcedente negativo es un dato del llamador
  # fuera de dominio. El art. 195.1 no acota la base en `$0` y la cantidad conserva su signo
  # (ADR 023 §2); el porcentaje del apartado 2 sigue siendo el de la naturaleza de la partida.
  definition result.improper_item_kind equals TaxDueDeductionItem
  definition result.improperly_determined_or_credited_amount equals -$2,500.00
  assertion result.sanction_base = -$2,500.00
  assertion result.penalty_percentage = 50%
```
