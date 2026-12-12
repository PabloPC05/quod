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
  input supporting_document_class content IvaDeductionSupportingDocumentClass
  input document_meets_legal_and_regulatory_requirements content boolean
  input document_is_rectified content boolean
  input quota_expressly_and_separately_stated content money
  input requested_deduction_amount content money
  input goods_acquired_in_common_by_several_persons content boolean
  input share_of_base_and_quota_stated_in_invoice content decimal
  input deduction_period_is_open content boolean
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
  input travel_agency_operation_accrual_date content date
  output deduction_right_accrual_date content date
```
