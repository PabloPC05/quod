> Module Lgt_prescription_interruption
> Using Lgt_prescription_periods

# W6-LGT-07 — Interrupción de la prescripción: la lista de fechas de actos interruptivos y el reinicio del cómputo

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-07`; artículos: LGT 68). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `cc7cac19018c90287e6c27fad834e24b15133d523890878c01c323220ddf36e7`) al implementar el bloque `catala`.

La huella es la del recongelado acotado del ADR 043 §1: `prescription_restart_date` pasa a
`optional of date`, el módulo publica `restart_state` y `acts_chronologically_ordered`, el reinicio
del art. 68.7 espera a su hito (con las entradas del convenio y de la notificación del Ministerio
Fiscal) y desaparece `initial_prescription_start_date`, que devolvía el día inicial del art. 67 como
si fuera un reinicio. Este ticket **no se entrega implementado en esta rama**: el contrato queda
congelado y el módulo sigue `pendiente`, porque la ruta de deuda cierra primero el art. 26
(`W6-LGT-01`) y el art. 67 (`W6-LGT-06`) y el art. 68 se entrega en su propia revisión.

```catala-metadata
declaration enumeration LgtInterruptiveActKind:
  # Art. 68: actos con eficacia interruptiva de los derechos del art. 66. Los apartados 1 a 4 dan una
  # lista distinta por derecho y los apartados 5 a 9 fijan los efectos del acto.
  -- AdministrationAssessmentAction
  -- ClaimOrAppealFiled
  -- ActDuringClaimOrAppeal
  -- CriminalReferralOrProsecutorComplaint
  -- JudicialStayOrder
  -- TaxpayerAssessmentAction
  -- AdministrationCollectionAction
  -- TaxpayerPaymentAction
  -- InsolvencyDeclaration
  -- CivilOrCriminalCollectionAction
  -- TaxpayerRefundRequest
  -- AdministrationRefundAction
  -- TaxpayerRectificationAction
  -- MutualAssistanceAct

declaration structure LgtInterruptiveAct:
  # Art. 68: cada acto interruptivo, con su fecha y su clase.
  data act_date content date
  data act_kind content LgtInterruptiveActKind

declaration enumeration LgtPrescriptionRestartState:
  # Art. 68: estado del reinicio del cómputo. `Restarted` es el reinicio con fecha; los cuatro
  # `Awaiting…` son los hitos del art. 68.7 que el expediente todavía no acredita; los tres últimos
  # son los casos en que no hay fecha de reinicio que publicar.
  -- Restarted
  -- AwaitingFirmResolutionNotice
  -- AwaitingProsecutorFileReturn
  -- AwaitingInsolvencyConclusion
  -- AwaitingConvenioDebtExigibility
  -- NoInterruption
  -- NoChronologicalOrder
  -- PrescriptionAlreadyExpired

declaration scope LgtPrescriptionInterruption:
  # Arts. 68.1 a 68.9: qué actos interrumpen cada derecho, cuándo se reinicia el cómputo y a qué
  # obligados y obligaciones alcanza la interrupción. El reinicio del art. 68.7 empieza el día
  # siguiente al hito que la causa exige —la resolución firme, la notificación del Ministerio
  # Fiscal, la firmeza de la conclusión del concurso, la aprobación del convenio o la exigibilidad
  # de la deuda sometida a él— y nunca el día siguiente al acto mientras el hito no conste.
  input prescribed_right content Lgt_prescription_periods.LgtPrescribedRight
  input interruptive_acts content list of LgtInterruptiveAct
  input firm_resolution_notice_date content optional of date
  input prosecutor_file_return_notice_date content optional of date
  input insolvency_conclusion_firm_date content optional of date
  input convenio_approval_date content optional of date
  input debt_subject_to_convenio content boolean
  input convenio_debt_exigible_date content optional of date
  input prescription_expiry_date content optional of date
  input administrative_court_suspension_agreed content boolean
  input obligation_is_joint_shared content boolean
  input claim_limited_to_one_obligor content boolean
  input connected_obligations_with_different_taxation content boolean
  internal applicable_acts content list of LgtInterruptiveAct
  internal awaiting_state content LgtPrescriptionRestartState
  internal latest_milestone_date content optional of date
  internal prescription_expired_before_last_act content boolean
  output interruptive_acts_count content integer
  output interruption_occurred content boolean
  output acts_chronologically_ordered content boolean
  output prescription_restart_date content optional of date
  output restart_state content LgtPrescriptionRestartState
  output restart_waits_for_firm_resolution content boolean
  output interruption_extends_to_other_obligors content boolean
  output interruption_extends_to_connected_obligations content boolean
```
