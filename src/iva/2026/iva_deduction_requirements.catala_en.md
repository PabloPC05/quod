> Module Iva_deduction_requirements
> Using Fiscal_types

# W4-IVA-07 — Requisitos formales de la deducción y nacimiento del derecho

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-07`; artículos: LIVA 97, LIVA 98). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4cc2de1c11a18a577bdd535b7b69955ae3575bb9045be48ad35dd693708053c8`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaDeductionSupportingDocumentClass:
  # Art. 97.uno, números 1.º a 5.º
  -- OriginalInvoice
  -- InvoiceOfIntraCommunityAcquisitionRecordedInTheReturn
  -- ImportationSettlementOrSelfAssessmentDocument
  -- OriginalInvoiceOrAccountingReceiptUnderArticle84
  -- OriginalReceiptOfAgriculturalForestryLivestockOrFishingExploitation

declaration scope IvaDeductionFormalRequirements:
  # Art. 97.uno a 97.cuatro: requisitos formales de la deducción.
  # Art. 97.cuatro: la porción que consigna la factura es la de la base imponible
  # y la cuota repercutida a cada destinatario, así que se aplica sobre
  # `quota_expressly_and_separately_stated` y no sobre el importe reclamado;
  # `limit_of_the_deductible_quota` es esa parte y `deductible_amount` su
  # `Money.min` con `requested_deduction_amount` (ADR 022 §3).
  input supporting_document_class content IvaDeductionSupportingDocumentClass
  # Cubre los requisitos legales y reglamentarios de los números 1.º a 5.º del
  # 97.uno —Reglamento de facturación y art. 226 de la Directiva 2006/112/CE en
  # el número 4.º— y también la constancia de la operación en la
  # declaración-liquidación del art. 164.uno.6.º que exigen los números 2.º y 4.º
  # (ADR 022 §3).
  input document_meets_legal_and_regulatory_requirements content boolean
  input document_is_rectified content boolean
  input quota_expressly_and_separately_stated content money
  input requested_deduction_amount content money
  input goods_acquired_in_common_by_several_persons content boolean
  input share_of_base_and_quota_stated_in_invoice content decimal
  # `deduction_period_is_open` solo se lee cuando `document_is_rectified`: el
  # plazo del 97.dos se predica de la cuota justificada con documento
  # rectificativo, y la caducidad del art. 100 en los demás supuestos es del
  # ticket W4-IVA-08 (ADR 022 §3).
  input deduction_period_is_open content boolean
  # Art. 97.dos: el derecho se ejerce si el documento cumple «todos y cada uno de los
  # requisitos establecidos legal y reglamentariamente» o si, siendo defectuoso, se rectifica
  # y el período está abierto:
  #   deduction_exercisable = document_meets_legal_and_regulatory_requirements
  #                           or (document_is_rectified and deduction_period_is_open)
  # El plazo del segundo inciso solo alcanza a la cuota «cuyo ejercicio se justifique
  # mediante un documento rectificativo»: un documento conforme no necesita rectificación y
  # deduce sin leer `deduction_period_is_open` (ADR 022 §3.3 y ADR 026 §4.1).
  # `deductible_amount` es el techo del art. 97.tres sobre lo reclamado y no se condiciona al
  # derecho: el precepto limita la cuantía, y el llamador que compone las dos salidas no
  # deduce nada cuando el derecho no se ejerce (ADR 022 §3.1 y ADR 026 §4.2).
  internal limit_of_the_deductible_quota content money
  output deduction_exercisable content boolean
  output deductible_amount content money

declaration enumeration IvaDeductionAccrualRule:
  # Art. 98, apartados uno y tres a cinco
  -- GeneralRule
  -- OccasionalDeliveryOfNewTransportMeans
  -- ArtObjectsAntiquesAndCollectibles
  -- TravelAgencyServicesNotUnderTheSpecialRegime

declaration scope IvaDeductionAccrual:
  # Art. 98.uno y 98.tres a 98.cinco: fecha de nacimiento del derecho a deducir.
  input accrual_rule content IvaDeductionAccrualRule
  input operation_accrual_date content date
  input delivery_date content date
  # Art. 98.cuatro: devengo del impuesto correspondiente a las entregas de los
  # objetos de arte, antigüedades y objetos de colección adquiridos, que es un
  # devengo de operación distinto del general del 98.uno (ADR 022 §3).
  input art_objects_delivery_accrual_date content date
  input travel_agency_operation_accrual_date content date
  output deduction_right_accrual_date content date
```
