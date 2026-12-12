> Module Lgt_late_payment_interest

# W6-LGT-01 — Interés de demora: supuestos de exigencia, período de cómputo con sus exclusiones, tipo del período y cálculo por días

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-01`; artículos: LGT 26). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4942accf66f583874ccd250fae96641c980b001cec9064798627a070945ff985`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtDefaultInterestTrigger:
  # Art. 26.2: supuestos en que se exige el interés de demora. Las salvedades de las letras b) y d)
  # son los regímenes de los arts. 27.2 y 28.5 y entran como hechos ya calificados por sus módulos.
  -- VoluntaryPeriodExpiredWithoutPayment
  -- SelfAssessmentLateOrIncorrect
  -- ActExecutionSuspended
  -- EnforcementPeriodStarted
  -- MutualAssistanceCollectionRequest
  -- ImproperRefundObtained
  -- NoStatutoryTrigger

declaration scope LgtDefaultInterestAccrual:
  # Arts. 26.1, 26.2 y 26.3: prestación accesoria, supuestos de exigencia y base de cálculo.
  input interest_trigger content LgtDefaultInterestTrigger
  input late_filing_surcharge_regime_applies content boolean
  input executive_or_reduced_enforcement_surcharge_chargeable content boolean
  input unpaid_in_time_amount content money
  input improperly_refunded_amount content money
  internal trigger_excludes_interest content boolean
  output default_interest_due content boolean
  output default_interest_base content money

declaration scope LgtDefaultInterestRate:
  # Art. 26.6, párrafos primero y segundo: interés legal incrementado en el 25 por ciento, salvo el
  # tipo que fije la Ley de Presupuestos Generales del Estado y salvo el interés legal de las deudas
  # garantizadas. Ni el interés legal del dinero ni el tipo de la Ley de Presupuestos están en
  # `sources/`: son entradas del llamador con su tipo declarado (ADR 018 §4).
  input legal_interest_rate content decimal
  input budget_act_sets_default_interest_rate content boolean
  input budget_act_default_interest_rate content decimal
  input debt_secured_by_guarantee_or_insurance_certificate content boolean
  internal statutory_increase content decimal
  internal increased_legal_interest_rate content decimal
  output applicable_default_interest_rate content decimal

declaration enumeration LgtAdministrationDelayKind:
  # Art. 26.4: plazos de resolución cuyo incumplimiento no devenga intereses de demora.
  -- GeneralResolutionDeadline
  -- CompensationResolutionDeadline
  -- AssessmentDeadline
  -- AdministrativeAppealResolutionDeadline
  -- DeferralOrInstalmentResolutionDeadline

declaration structure LgtAdministrationDelay:
  # Art. 26.4: tramo de retraso imputable a la Administración tributaria.
  data delay_start_date content date
  data delay_end_date content date
  data delay_days content integer
  data delay_kind content LgtAdministrationDelayKind

declaration scope LgtDefaultInterestPeriod:
  # Arts. 26.3, 26.4 y 26.5: días del período de devengo una vez descontadas las dilaciones
  # imputables a la Administración, con la salvedad del párrafo segundo del apartado 4.
  input delay_start_date content date
  input delay_end_date content date
  input delay_days content integer
  input administration_delays content list of LgtAdministrationDelay
  output interest_accrual_days content integer
  output interest_excluded_days content integer

declaration scope LgtDefaultInterestNewLiquidation:
  # Art. 26.5: nueva liquidación tras la anulación de otra, con la fecha de inicio de la liquidación
  # anulada y el tope del plazo máximo para ejecutar la resolución.
  input annulled_liquidation_interest_start_date content date
  input new_liquidation_date content date
  input resolution_execution_deadline content date
  internal interest_end_date content date
  output new_liquidation_interest_start_date content date
  output new_liquidation_interest_end_date content date

declaration structure LgtInterestRateSegment:
  # Art. 26.6: cada tipo vigente «a lo largo del período» en el que el interés resulte exigible.
  data segment_start_date content date
  data segment_end_date content date
  data segment_days content integer
  data applicable_interest_rate content decimal

declaration scope LgtDefaultInterestAmount:
  # Arts. 26.3 y 26.6: interés calculado por días con el tipo de cada tramo del período.
  input default_interest_base content money
  input interest_rate_segments content list of LgtInterestRateSegment
  internal weighted_rate_days content decimal
  internal accrual_days content integer
  output default_interest_amount content money
  output weighted_average_interest_rate content optional of decimal
```
