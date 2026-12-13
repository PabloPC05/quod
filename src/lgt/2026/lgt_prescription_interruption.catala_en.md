> Module Lgt_prescription_interruption
> Using Lgt_prescription_periods

# W6-LGT-07 — Interrupción de la prescripción: la lista de fechas de actos interruptivos y el reinicio del cómputo

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-07`; artículos: LGT 68). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3c1034fe01c80dc7fc6e20a5846732baae914126fcf90562edd77813df945262`) al implementar el bloque `catala`.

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

declaration scope LgtPrescriptionInterruption:
  # Arts. 68.1 a 68.9: qué actos interrumpen cada derecho, cuándo se reinicia el cómputo y a qué
  # obligados y obligaciones alcanza la interrupción. El reinicio de los supuestos del art. 68.7
  # empieza el día siguiente a la resolución firme o a la firmeza de la conclusión del concurso, y
  # el apartado 7 no se aplica al plazo de la Administración para exigir el pago si no se acordó la
  # suspensión en vía contencioso-administrativa.
  input prescribed_right content Lgt_prescription_periods.LgtPrescribedRight
  input interruptive_acts content list of LgtInterruptiveAct
  input initial_prescription_start_date content date
  input firm_resolution_notice_date content optional of date
  input insolvency_conclusion_firm_date content optional of date
  input administrative_court_suspension_agreed content boolean
  input obligation_is_joint_shared content boolean
  input claim_limited_to_one_obligor content boolean
  input connected_obligations_with_different_taxation content boolean
  internal applicable_acts content list of LgtInterruptiveAct
  output interruptive_acts_count content integer
  output interruption_occurred content boolean
  output prescription_restart_date content date
  output restart_waits_for_firm_resolution content boolean
  output interruption_extends_to_other_obligors content boolean
  output interruption_extends_to_connected_obligations content boolean
```
