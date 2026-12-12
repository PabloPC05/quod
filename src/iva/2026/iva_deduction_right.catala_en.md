> Module Iva_deduction_right
> Using Fiscal_types

# W4-IVA-05 — Derecho a la deducción: cuotas deducibles, requisitos subjetivos y operaciones que lo originan

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-05`; artículos: LIVA 92, LIVA 93, LIVA 94). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0a3a801955a310735893cc0ed3f3a80be80137cded23580c4187fadad6ce8116`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaDeductibleQuotaOrigin:
  # Art. 92.uno, números 1.º a 4.º
  -- DomesticOperationByAnotherTaxpayer
  -- ImportationOfGoods
  -- OperationUnderArticle9OneCOrD84One2And4Or140Quinquies
  -- IntraCommunityAcquisition

declaration enumeration IvaDestinationOperationClass:
  # Art. 94.uno, números 1.º a 3.º
  -- TaxableAndNotExemptOperationInTheTerritory
  -- OperationOutsideTheTerritoryThatWouldGrantTheRight
  -- ExemptInsuranceOrFinancialOperationRelatedToExports

declaration scope IvaDeductionRight:
  # Art. 92.uno y 92.dos: cuotas deducibles y su afectación a las operaciones del
  # art. 94.uno.
  input quota_origin content IvaDeductibleQuotaOrigin
  input quota_amount content money
  input quota_repercutied_directly content boolean
  input goods_used_in_operations_under_article_94_one content boolean
  output deduction_right_arises content boolean
  output deductible_quota_amount content money

declaration scope IvaDeductionTaxpayerRequirement:
  # Art. 93.uno y 93.dos: requisitos subjetivos del derecho a deducir.
  input is_business_or_professional content boolean
  input has_started_habitual_activity content boolean
  input quotas_supported_before_start_of_activity content boolean
  input delivers_new_transport_means_occasionally content boolean
  output may_exercise_deduction_right content boolean
  output deduction_under_articles_111_to_113_applies content boolean

declaration scope IvaActivityAllocationDeduction:
  # Art. 93.cuatro y 93.cinco: bienes sin intención de afectación y criterio
  # razonable y homogéneo de imputación entre operaciones sujetas y no sujetas.
  input quotas_without_intention_of_business_use content money
  input subject_operations_amount content money
  input total_income_amount content money
  input goods_destined_exclusively_to_non_subject_operations content boolean
  internal subject_operations_share content decimal
  output deductible_percentage content decimal
  output deductible_amount content money

declaration scope IvaDestinationOperationDeduction:
  # Art. 94.uno: operaciones en cuya realización se utilizan los bienes o
  # servicios adquiridos.
  input destination_operation_class content IvaDestinationOperationClass
  input recipient_established_outside_the_community content boolean
  input operation_directly_related_to_exports content boolean
  output operation_originates_deduction_right content boolean

declaration scope IvaOccasionalTransportDeduction:
  # Art. 94.dos: límite de la deducción de los medios de transporte nuevos
  # entregados ocasionalmente.
  input supported_quota_amount content money
  input quota_that_would_be_charged_if_not_exempt content money
  output deductible_amount content money

declaration scope IvaDeductionCap:
  # Art. 94.tres: no cabe deducir más de lo que legalmente corresponda ni antes
  # del devengo.
  input requested_deduction_amount content money
  input legally_applicable_amount content money
  input quota_has_accrued content boolean
  output admissible_amount content money
  output deduction_is_admitted content boolean
```
