> Using Iva_deduction_requirements

# Tests (Coder) — W4-IVA-07 Requisitos formales de la deducción y nacimiento del derecho (LIVA 97 y 98)

Cubre los dos `scope` del módulo: el derecho y su techo de los cuatro apartados del art. 97
(`IvaDeductionFormalRequirements`) y la fecha de nacimiento de los apartados uno y tres a cinco del
art. 98 (`IvaDeductionAccrual`).

El umbral del backlog es `$0` —la cuota tributaria expresa y separadamente consignada de importe cero
del art. 97.tres y la cuota cero del adquirente en común del art. 97.cuatro— y se prueba en `$0.00` y
en `$0.01`, como manda `AGENTS.md` §3:

| Umbral | Inferior | Umbral | Superior |
| :--- | :--- | :--- | :--- |
| `$0` de los arts. 97.tres y 97.cuatro | no existe: un importe negativo se acota en la deducción en cuota (apartado 8) | cuota `$0.00` y `$1,000.00` reclamados → `$0.00` | cuota `$0.01` y `$1,000.00` reclamados → `$0.01` |

Las dos clases de entrada del ticket se cubren así: `negative_money` con un importe reclamado de
`-$100.00` y una cuota consignada de `-$1,234.56`, que dan `$0.00` por el suelo de la deducción en
cuota; `boundary_dates` con las fechas de fin de mes `|2026-12-31|` y `|2026-07-31|` y con el
`|2024-02-29|` del año bisiesto, que son las que rompen los cómputos de plazos.

Los casos límite del derecho son los del ADR 026 §4.1: un documento que cumple todos los requisitos
y además es rectificativo con el período cerrado deduce, y un documento defectuoso rectificado con el
período cerrado no deduce. El techo se asevera en los dos, porque el art. 97.tres limita la cuantía y
no el ejercicio (ADR 026 §4.2).

Los importes esperados están calculados a mano desde los arts. 97 y 98 y el redondeo único de `money`
de `src/core/fiscal_types.catala_en.md` §4 (mitad hacia arriba en valor absoluto), sin ejecutar el
módulo.

## 1. Art. 97.dos — composición del derecho

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Dos_Conforme_Y_Rectificado_Con_Periodo_Cerrado:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Dos_Conforme_Y_Rectificado_Con_Periodo_Cerrado:
  # Art. 97.dos: el plazo del segundo inciso alcanza solo a «las cuotas cuyo ejercicio se justifique
  # mediante un documento rectificativo». Un documento que ya cumple «todos y cada uno de los
  # requisitos» no se justifica mediante rectificación, así que deduce aunque el período esté
  # cerrado (nota 1 del módulo y ADR 026 §4.1).
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals true
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $1,500.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,500.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Dos_Defectuoso_Rectificado_Periodo_Abierto:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Dos_Defectuoso_Rectificado_Periodo_Abierto:
  # Art. 97.dos, primera frase: el documento defectuoso «no justificarán el derecho a la deducción,
  # salvo que se produzca la correspondiente rectificación de los mismos»; segunda frase: cabe en el
  # período en que se recibe el documento rectificativo o en los siguientes.
  definition result.supporting_document_class equals
    InvoiceOfIntraCommunityAcquisitionRecordedInTheReturn
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals true
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Dos_Defectuoso_Rectificado_Periodo_Cerrado:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Dos_Defectuoso_Rectificado_Periodo_Cerrado:
  # Art. 97.dos: la rectificación no basta si el período está cerrado; el techo del art. 97.tres se
  # publica igualmente, porque el precepto limita la cuantía y no el ejercicio (ADR 026 §4.2).
  definition result.supporting_document_class equals
    ImportationSettlementOrSelfAssessmentDocument
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals true
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = false
  assertion result.deductible_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Dos_Defectuoso_Sin_Rectificar:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Dos_Defectuoso_Sin_Rectificar:
  # Art. 97.dos: sin rectificación el documento defectuoso no justifica el derecho, y el período
  # abierto no lo rescata: `deduction_period_is_open` solo se lee con rectificación.
  definition result.supporting_document_class equals
    OriginalInvoiceOrAccountingReceiptUnderArticle84
  definition result.document_meets_legal_and_regulatory_requirements equals false
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $500.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = false
  assertion result.deductible_amount = $500.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Dos_Conforme_Sin_Rectificar:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Dos_Conforme_Sin_Rectificar:
  # Art. 97.dos: el supuesto ordinario del primer inciso, el documento que cumple todos los
  # requisitos, deduce sin rectificación y sin leer el plazo.
  definition result.supporting_document_class equals
    OriginalReceiptOfAgriculturalForestryLivestockOrFishingExploitation
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $800.00
  definition result.requested_deduction_amount equals $800.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals false
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $800.00
```

## 2. Art. 97.tres — el techo de la cuantía

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Tres_Reclamado_Superior_A_La_Cuota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Tres_Reclamado_Superior_A_La_Cuota:
  # Art. 97.tres: «En ningún caso será admisible el derecho a deducir en cuantía superior a la cuota
  # tributaria expresa y separadamente consignada».
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,234.56
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Tres_Reclamado_Inferior_A_La_Cuota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Tres_Reclamado_Inferior_A_La_Cuota:
  # Art. 97.tres: el techo no eleva lo reclamado; con $999.99 frente a una cuota de $1,000.00 se
  # deduce lo reclamado.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $999.99
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $999.99
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Tres_Reclamado_Igual_A_La_Cuota:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Tres_Reclamado_Igual_A_La_Cuota:
  # Art. 97.tres: en el punto exacto el mínimo de los dos importes es la cuota y no hay exceso.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $1,000.00
```

## 3. Frontera del umbral `$0` de los arts. 97.tres y 97.cuatro

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cero_Cuota_Consignada_Cero:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cero_Cuota_Consignada_Cero:
  # Umbral `$0` en el punto exacto: con una cuota consignada de $0.00 el techo del art. 97.tres no
  # permite deducir nada, aunque se reclamen $1,000.00 y el derecho se ejerza.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $0.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deduction_exercisable = true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cero_Cuota_Consignada_Un_Centimo:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cero_Cuota_Consignada_Un_Centimo:
  # Umbral `$0` en el punto superior: un céntimo de cuota consignada ya deja deducir ese céntimo.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $0.01
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $0.01
```

## 4. Art. 97.cuatro — adquisición en común y porción consignada

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cuatro_Porcion_Mitad:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cuatro_Porcion_Mitad:
  # Art. 97.cuatro: con una cuota de $2,000.00, una reclamación de $1,000.00 y una porción del 50
  # por 100, el límite es $1,000.00 porque la porción se aplica sobre la cuota repercutida y no
  # sobre el importe reclamado (ADR 022 §3.1).
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.5
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cuatro_Porcion_Recorta_La_Reclamacion:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cuatro_Porcion_Recorta_La_Reclamacion:
  # Art. 97.cuatro con el art. 97.tres: la porción de un cuarto sobre una cuota de $3,000.00 da un
  # límite de $750.00, que recorta una reclamación de $2,000.00.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $3,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.25
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $750.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cuatro_Porcion_Unica_Conversion:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cuatro_Porcion_Unica_Conversion:
  # Art. 97.cuatro: la cadena se compone en `decimal` y se convierte a `money` una sola vez
  # (ADR 003 §3.d). $1,234.57 por 0,3333 es 411,482181 euros, que redondeado al céntimo es
  # $411.48.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,234.57
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.3333
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $411.48
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cuatro_Porcion_Acotada_Por_Exceso:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cuatro_Porcion_Acotada_Por_Exceso:
  # Art. 97.cuatro: la porción es una fracción que prorratea la cuota y se acota en [0, 1]
  # (ADR 003 §3.e.2). Una porción de 1,5 se lee como la unidad y el límite es la cuota consignada.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals 1.5
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cuatro_Porcion_Acotada_Por_Defecto:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cuatro_Porcion_Acotada_Por_Defecto:
  # Art. 97.cuatro: una porción negativa se acota en 0 y no hay porción que aplicar, así que el
  # límite es $0.00 con suelo del resultado (ADR 003 §3.e.2 y §4.1).
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals true
  definition result.share_of_base_and_quota_stated_in_invoice equals -0.5
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Cuatro_Sin_Adquisicion_En_Comun:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Cuatro_Sin_Adquisicion_En_Comun:
  # Art. 97.cuatro: sin adquisición en común la porción consignada no se aplica —«Tratándose de
  # bienes o servicios adquiridos en común por varias personas»—, así que el límite es la cuota
  # del art. 97.tres aunque el llamador traiga una porción del 50 por 100.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $2,000.00
  definition result.requested_deduction_amount equals $2,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.5
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $2,000.00
```

## 5. Suelo `$0` de la deducción en cuota con importes negativos

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Suelo_Reclamado_Negativo:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Suelo_Reclamado_Negativo:
  # Art. 97.tres con el suelo de la deducción en cuota (ADR 003 §4.1, ADR 023 §2 y ADR 026 Parte 7):
  # un importe reclamado de -$100.00 es un dato fuera del dominio del llamador y la deducción no
  # puede ser negativa, así que vale $0.00.
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals $1,000.00
  definition result.requested_deduction_amount equals -$100.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Suelo_Cuota_Negativa:
  output result scope Iva_deduction_requirements.IvaDeductionFormalRequirements

scope Test_W4IVA07_Coder_Suelo_Cuota_Negativa:
  # Art. 97.tres con el suelo de la deducción en cuota: una cuota consignada de -$1,234.56 conserva
  # su signo en el límite y el resultado se acota en $0.00, porque una minoración no puede aumentar
  # la cuota a ingresar (ADR 003 §4.1 y ADR 026 Parte 7).
  definition result.supporting_document_class equals
    OriginalInvoice
  definition result.document_meets_legal_and_regulatory_requirements equals true
  definition result.document_is_rectified equals false
  definition result.quota_expressly_and_separately_stated equals -$1,234.56
  definition result.requested_deduction_amount equals $1,000.00
  definition result.goods_acquired_in_common_by_several_persons equals false
  definition result.share_of_base_and_quota_stated_in_invoice equals 0.0
  definition result.deduction_period_is_open equals true
  assertion result.deductible_amount = $0.00
```

## 6. Art. 98 — nacimiento del derecho

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Uno_Devengo_General:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Uno_Devengo_General:
  # Art. 98.uno: «El derecho a la deducción nace en el momento en que se devengan las cuotas
  # deducibles, salvo en los casos previstos en los apartados siguientes».
  definition result.accrual_rule equals GeneralRule
  definition result.operation_accrual_date equals |2026-03-15|
  definition result.delivery_date equals |2026-04-30|
  definition result.art_objects_delivery_accrual_date equals |2026-05-20|
  definition result.travel_agency_operation_accrual_date equals |2026-09-30|
  assertion result.deduction_right_accrual_date = |2026-03-15|
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Tres_Entrega_Ocasional:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Tres_Entrega_Ocasional:
  # Art. 98.tres: en las entregas de medios de transporte nuevos realizadas ocasionalmente el
  # derecho «nace en el momento de efectuar la correspondiente entrega». La fecha de fin de mes
  # fija la frontera de los cómputos de plazo.
  definition result.accrual_rule equals
    OccasionalDeliveryOfNewTransportMeans
  definition result.operation_accrual_date equals |2026-03-15|
  definition result.delivery_date equals |2026-07-31|
  definition result.art_objects_delivery_accrual_date equals |2026-05-20|
  definition result.travel_agency_operation_accrual_date equals |2026-09-30|
  assertion result.deduction_right_accrual_date = |2026-07-31|
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Cuatro_Objetos_De_Arte:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Cuatro_Objetos_De_Arte:
  # Art. 98.cuatro: el derecho nace «en el momento en que se devengue el impuesto correspondiente a
  # las entregas de dichos bienes», que es un devengo de operación distinto del general del 98.uno
  # (ADR 022 §3.2).
  definition result.accrual_rule equals
    ArtObjectsAntiquesAndCollectibles
  definition result.operation_accrual_date equals |2026-03-15|
  definition result.delivery_date equals |2026-07-31|
  definition result.art_objects_delivery_accrual_date equals |2026-12-31|
  definition result.travel_agency_operation_accrual_date equals |2026-09-30|
  assertion result.deduction_right_accrual_date = |2026-12-31|
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Cinco_Agencias_De_Viajes:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Cinco_Agencias_De_Viajes:
  # Art. 98.cinco: el derecho «nacerá en el momento en el que se devengue el Impuesto
  # correspondiente a dicha operación», que es el devengo de la operación de la agencia.
  definition result.accrual_rule equals
    TravelAgencyServicesNotUnderTheSpecialRegime
  definition result.operation_accrual_date equals |2026-03-15|
  definition result.delivery_date equals |2026-07-31|
  definition result.art_objects_delivery_accrual_date equals |2026-12-31|
  definition result.travel_agency_operation_accrual_date equals |2026-09-30|
  assertion result.deduction_right_accrual_date = |2026-09-30|
```

```catala
#[test]
declaration scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Uno_Veintinueve_De_Febrero:
  output result scope Iva_deduction_requirements.IvaDeductionAccrual

scope Test_W4IVA07_Coder_Noventa_Y_Ocho_Uno_Veintinueve_De_Febrero:
  # Art. 98.uno con el 29 de febrero de un año bisiesto: la fecha del devengo es un dato del
  # llamador y el módulo la publica sin reconstruirla, también en el día que no existe en los años
  # no bisiestos.
  definition result.accrual_rule equals GeneralRule
  definition result.operation_accrual_date equals |2024-02-29|
  definition result.delivery_date equals |2026-07-31|
  definition result.art_objects_delivery_accrual_date equals |2026-12-31|
  definition result.travel_agency_operation_accrual_date equals |2026-09-30|
  assertion result.deduction_right_accrual_date = |2024-02-29|
```
