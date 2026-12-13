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
  # Art. 93.uno y 93.dos: requisitos subjetivos del derecho a deducir. Son tres vías
  # autónomas y concurrentes, no una sola con matices (ADR 026 §2.1):
  #   93.uno, párrafo primero: ser empresario o profesional del art. 5 y haber iniciado la
  #     realización habitual de la actividad;
  #   93.uno, párrafo segundo: cuotas soportadas antes de ese inicio, por los arts. 111 a
  #     113;
  #   93.dos: «También podrán hacer uso del derecho a deducir los sujetos pasivos del
  #     Impuesto que realicen con carácter ocasional las entregas de los medios de
  #     transporte nuevos a que se refiere el artículo 25, apartados uno y dos». Basta por
  #     sí sola: no exige el inicio de la actividad habitual.
  input is_business_or_professional content boolean
  input has_started_habitual_activity content boolean
  input quotas_supported_before_start_of_activity content boolean
  # Si concurre la entrega ocasional, este booleano vale verdadero aunque el entregante no
  # actúe en el ejercicio de una actividad habitual: el art. 5.uno.e) reputa empresarios o
  # profesionales a «quienes realicen a título ocasional las entregas de medios de
  # transporte nuevos exentas [...] en virtud del artículo 25, apartados uno y dos», «sólo
  # [...] a los efectos de las entregas de los medios de transporte que en ella se
  # comprenden» (ADR 026 §2.1). La combinación contraria no es un supuesto de la Ley.
  input delivers_new_transport_means_occasionally content boolean
  output may_exercise_deduction_right content boolean
  # Art. 93.uno, párrafo segundo: la vía de los arts. 111 a 113 rige desde que existen
  # cuotas anteriores al inicio y no deja de regir cuando la actividad se inicia: el art.
  # 112 regulariza precisamente esas deducciones provisionales (ADR 026 §2.2).
  output deduction_under_articles_111_to_113_applies content boolean

declaration scope IvaActivityAllocationDeduction:
  # Art. 93.cuatro y 93.cinco: la exclusión absoluta de las cuotas soportadas sin intención
  # de afectación y la proporción del criterio razonable y homogéneo.
  # `quotas_without_intention_of_business_use` es la cuota a la que se aplica la proporción
  # del 93.cinco —la de los bienes y servicios utilizados conjuntamente en operaciones
  # sujetas y no sujetas—, no la del 93.cuatro: las cuotas de las adquisiciones efectuadas
  # «sin la intención de utilizarlos en la realización de actividades empresariales o
  # profesionales» no son deducibles en ninguna medida ni cuantía y el llamador no las
  # entrega en este scope (ADR 026 §2.3).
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
