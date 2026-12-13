> Module Lgt_prescription_computation

# W6-LGT-06 — Cómputo de los plazos de prescripción: el día inicial de cada derecho del art. 66

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-06`; artículos: LGT 67). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `292afb7367bf4d885f15be40f55f2851d0994852696fc646ee4e1248a37ec9c4`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtPrescriptionStartRule:
  # Arts. 67.1 y 67.2: regla de cómputo del día inicial según el derecho de que se trate.
  -- AssessmentFromFilingDeadline
  -- AssessmentFromAccrualForPeriodicReceiptTaxes
  -- EnforcementFromVoluntaryPeriodEnd
  -- RequestRefundFromRefundDeadline
  -- ObtainRefundFromRefundDeadline
  -- SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  -- SecondaryLiabilityFromResponsibilityFacts
  -- SecondaryLiabilityFromLatestCollectionAction

declaration scope LgtPrescriptionStartDate:
  # Arts. 67.1 y 67.2: el plazo empieza a contarse el día siguiente al hecho que el precepto señala
  # para cada derecho, salvo en los tributos de cobro periódico por recibo, que empieza «el día de
  # devengo del tributo» (art. 67.1, párrafo segundo). De las fechas de entrada, cada regla usa la
  # suya y las demás son irrelevantes; las cuatro que solo existen en algunos supuestos son
  # opcionales y su rama `Absent` no se usa.
  input start_rule content LgtPrescriptionStartRule
  input filing_deadline_date content date
  input voluntary_period_end_date content date
  input accrual_date content optional of date
  input refund_deadline_date content optional of date
  input latest_collection_action_notice_date content optional of date
  input responsibility_facts_date content optional of date
  output prescription_start_date content date
```
