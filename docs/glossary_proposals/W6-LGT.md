# W6-LGT — Ley General Tributaria: deuda tributaria (Oleada 6A)

Términos nuevos que introducen los siete módulos de la Oleada 6A, en el formato de
`docs/GLOSSARY.md` (término BOE | identificador Catala | tipo | artículo). Los identificadores son los
de la `catala-metadata` congelada en `docs/wave6_backlog/lgt_deuda.json`; las etiquetas de regla
(`label`) son locales del módulo y no forman parte de ningún contrato `produces`/`consumes`.

Tipos nativos (`money`, `decimal`, `integer`, `boolean`, `date`) y los de la biblioteca estándar de
Catala (`optional of …`, `list of …`, `Date` y `Duration`) no se redefinen: se reutilizan tal cual. No
se propone ningún tipo nuevo de `src/core/fiscal_types.catala_en.md` ni de
`src/core/fiscal_math.catala_en.md`, y ninguno de los nombres de esta propuesta aparece en
`docs/SYMBOLS_INDEX.md`.

`accrual_date` reutiliza el término de `Fiscal_types.TaxPeriod` («fecha de devengo», arts. 12 y 13
LIRPF) con el significado del art. 67.1, párrafo segundo LGT. `payment_date` se propone como el
término general del momento del ingreso, que hoy ningún módulo de `src/` declara.

## Términos transversales de la oleada

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Fecha del término del plazo para presentar e ingresar | `filing_deadline_date` | `date` | Arts. 27.2, 66 bis.2 y 67.1.a) |
| Fecha de presentación de la autoliquidación o declaración extemporánea | `presentation_date` | `date` | Arts. 27.2 y 27.2.a) |
| Fecha en que finaliza el plazo de pago en período voluntario | `voluntary_period_end_date` | `date` | Arts. 62.1, 62.2 y 67.1.b) |
| Fecha de recepción de la notificación de la liquidación | `notification_received_date` | `date` | Art. 62.2 |
| Días de retraso del obligado | `delay_days` | `integer` | Art. 26.3 (ADR 018 §3) |
| Tipo del interés de demora aplicable | `applicable_default_interest_rate` | `decimal` | Art. 26.6 |
| Interés legal del dinero del ejercicio | `legal_interest_rate` | `decimal` | Art. 26.6 (ADR 018 §4) |
| Importe del interés de demora | `default_interest_amount` | `money` | Arts. 26.3 y 26.6 |
| Importe no ingresado en período voluntario | `unpaid_in_voluntary_period_amount` | `money` | Arts. 28.1 y 26.3 |
| Recargo por declaración extemporánea | `late_filing_surcharge` | `money` | Art. 27.2 |
| Recargo del período ejecutivo | `enforcement_surcharge_amount` | `money` | Arts. 28.2 a 28.4 |
| Plazo de prescripción en años | `prescription_years` | `integer` | Arts. 66 y 66 bis.2 |
| Fecha en que empieza a contarse el plazo de prescripción | `prescription_start_date` | `date` | Arts. 67.1 y 67.2 |
| Fecha en que se reinicia el cómputo tras la interrupción | `prescription_restart_date` | `date` | Art. 68.6 |

## W6-LGT-01 — `Lgt_late_payment_interest` (art. 26)

### Enumeraciones, estructuras y scopes

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Supuesto de exigencia del interés de demora | `LgtDefaultInterestTrigger` | `enumeration` de 7 constructores | Art. 26.2 |
| Clase de plazo de resolución incumplido por la Administración | `LgtAdministrationDelayKind` | `enumeration` de 5 constructores | Art. 26.4 |
| Tramo de retraso imputable a la Administración | `LgtAdministrationDelay` | `structure` | Art. 26.4 |
| Tramo de tipo del período de devengo | `LgtInterestRateSegment` | `structure` | Art. 26.6 y RGR 191.3 |
| Exigencia del interés y su base | `LgtDefaultInterestAccrual` | `scope` | Arts. 26.1 a 26.3 |
| Tipo del interés de demora | `LgtDefaultInterestRate` | `scope` | Art. 26.6 |
| Período de devengo con sus exclusiones | `LgtDefaultInterestPeriod` | `scope` | Arts. 26.3, 26.4 y 26.5 |
| Interés de la nueva liquidación tras una anulación | `LgtDefaultInterestNewLiquidation` | `scope` | Art. 26.5 |
| Importe del interés por días y por tramos de tipo | `LgtDefaultInterestAmount` | `scope` | Arts. 26.3 y 26.6 |

Constructores de `LgtDefaultInterestTrigger`, en el orden del texto: `VoluntaryPeriodExpiredWithoutPayment`
(26.2.a), `SelfAssessmentLateOrIncorrect` (26.2.b), `ActExecutionSuspended` (26.2.c),
`EnforcementPeriodStarted` (26.2.d), `MutualAssistanceCollectionRequest` (26.2.e),
`ImproperRefundObtained` (26.2.f) y `NoStatutoryTrigger` (ninguno de los supuestos, para que el scope
sea total).

Constructores de `LgtAdministrationDelayKind`: `GeneralResolutionDeadline`,
`CompensationResolutionDeadline`, `AssessmentDeadline`, `AdministrativeAppealResolutionDeadline` y
`DeferralOrInstalmentResolutionDeadline` (la contra-excepción del párrafo segundo del art. 26.4).

### Campos

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Supuesto de exigencia (entrada) | `interest_trigger` | `LgtDefaultInterestTrigger` | Art. 26.2 |
| Se aplica el régimen del recargo por declaración extemporánea | `late_filing_surcharge_regime_applies` | `boolean` | Art. 26.2.b) in fine |
| Es exigible el recargo ejecutivo o el de apremio reducido | `executive_or_reduced_enforcement_surcharge_chargeable` | `boolean` | Art. 26.2.d) in fine |
| Importe no ingresado en plazo | `unpaid_in_time_amount` | `money` | Art. 26.3 |
| Cuantía de la devolución cobrada improcedentemente | `improperly_refunded_amount` | `money` | Art. 26.3 |
| El supuesto no devenga interés | `trigger_excludes_interest` | `boolean` (interno) | Art. 26.2 |
| Procedencia del interés de demora | `default_interest_due` | `boolean` | Arts. 26.1 y 26.2 |
| Base del interés de demora | `default_interest_base` | `money` | Art. 26.3 |
| Tipo que fija la Ley de Presupuestos | `budget_act_default_interest_rate` | `decimal` | Art. 26.6 (ADR 018 §4) |
| La Ley de Presupuestos establece otro tipo | `budget_act_sets_default_interest_rate` | `boolean` | Art. 26.6 |
| Deuda garantizada con aval solidario o seguro de caución | `debt_secured_by_guarantee_or_insurance_certificate` | `boolean` | Art. 26.6, párrafo segundo |
| Incremento del 25 por ciento | `statutory_increase` | `decimal` (interno) | Art. 26.6 |
| Interés legal incrementado | `increased_legal_interest_rate` | `decimal` (interno) | Art. 26.6 |
| Inicio del retraso | `delay_start_date` | `date` | Art. 26.3 |
| Fin del retraso | `delay_end_date` | `date` | Art. 26.3 |
| Días del tramo de dilación | `delay_days` | `integer` | Art. 26.4 |
| Clase de dilación | `delay_kind` | `LgtAdministrationDelayKind` | Art. 26.4 |
| Dilaciones imputables a la Administración | `administration_delays` | `list of LgtAdministrationDelay` | Art. 26.4 |
| Días de devengo del interés | `interest_accrual_days` | `integer` | Arts. 26.3 y 26.4 |
| Días no devengados por dilación | `interest_excluded_days` | `integer` | Art. 26.4 |
| Inicio del interés de la liquidación anulada | `annulled_liquidation_interest_start_date` | `date` | Art. 26.5 |
| Fecha de la nueva liquidación | `new_liquidation_date` | `date` | Art. 26.5 |
| Plazo máximo para ejecutar la resolución | `resolution_execution_deadline` | `date` | Art. 26.5 |
| Fin del devengo de la nueva liquidación | `interest_end_date` | `date` (interno) | Art. 26.5 |
| Inicio del devengo de la nueva liquidación | `new_liquidation_interest_start_date` | `date` | Art. 26.5 |
| Fin del devengo de la nueva liquidación | `new_liquidation_interest_end_date` | `date` | Art. 26.5 |
| Inicio del tramo de tipo | `segment_start_date` | `date` | Art. 26.6 |
| Fin del tramo de tipo | `segment_end_date` | `date` | Art. 26.6 |
| Días del tramo de tipo | `segment_days` | `integer` | Art. 26.6 |
| Tipo del tramo | `applicable_interest_rate` | `decimal` | Art. 26.6 |
| Tramos de tipo del período | `interest_rate_segments` | `list of LgtInterestRateSegment` | Art. 26.6 |
| Producto del tipo por los días | `weighted_rate_days` | `decimal` (interno) | Art. 26.6 |
| Días totales de devengo | `accrual_days` | `integer` (interno) | Art. 26.6 |
| Tipo medio ponderado del período | `weighted_average_interest_rate` | `optional of decimal` | Art. 26.6 |

## W6-LGT-02 — `Lgt_late_filing_surcharge` (art. 27)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Aplicabilidad del recargo y su compatibilidad con el período ejecutivo | `LgtLateFilingSurchargeApplicability` | `scope` | Arts. 27.1 y 27.3 |
| Recargo por declaración extemporánea | `LgtLateFilingSurcharge` | `scope` | Art. 27.2 |
| Intereses en las liquidaciones extemporáneas | `LgtLateFilingSurchargeInterest` | `scope` | Art. 27.2, párrafos tercero y cuarto |
| Supresión del recargo por regularización | `LgtLateFilingSurchargeWaiver` | `scope` | Art. 27.2, párrafos quinto a séptimo |
| Reducción del 25 por ciento | `LgtLateFilingSurchargeReduction` | `scope` | Art. 27.5 |
| Requerimiento previo de la Administración | `prior_administrative_requirement` | `boolean` | Art. 27.1, párrafo segundo |
| Presentación después del término del plazo | `presented_after_statutory_deadline` | `boolean` | Art. 27.1 |
| Ingreso o solicitud de aplazamiento al presentar | `paid_or_requested_deferral_at_presentation` | `boolean` | Art. 27.3 |
| Procedencia del recargo del art. 27 | `late_filing_surcharge_applies` | `boolean` | Art. 27.1 |
| Recargos del período ejecutivo exigibles además | `enforcement_period_surcharges_also_chargeable` | `boolean` | Art. 27.3 |
| Meses completos de retraso | `complete_months_of_delay` | `integer` | Art. 27.2 (ADR 018 §7) |
| Importe a ingresar de la autoliquidación o de la liquidación | `amount_to_be_paid` | `money` | Art. 27.2, párrafo segundo |
| Han transcurrido 12 meses | `twelve_months_elapsed` | `boolean` (interno) | Art. 27.2, párrafo tercero |
| Porcentaje mensual acumulado | `monthly_surcharge_percentage` | `decimal` (interno) | Art. 27.2, párrafo primero |
| Porcentaje del recargo | `surcharge_percentage` | `decimal` | Art. 27.2 |
| Sanciones e intereses excluidos por el recargo | `interest_excluded_by_surcharge` | `boolean` | Art. 27.2, párrafos segundo y tercero |
| Inicio de los intereses de la rama del 15 por ciento | `late_filing_interest_start_date` | `date` | Art. 27.2, párrafo tercero |
| Intereses no exigidos hasta el fin del plazo voluntario | `interest_waived_from_presentation_to_voluntary_period_end` | `boolean` | Art. 27.2, párrafo cuarto |
| La liquidación deriva de una declaración extemporánea | `liquidation_derived_from_late_declaration` | `boolean` | Art. 27.2, párrafo cuarto |
| Notificación de la liquidación de la Administración | `administration_notice_date` | `date` | Art. 27.2.a) |
| Completo reconocimiento y pago | `full_acknowledgement_and_payment` | `boolean` | Art. 27.2.b) |
| Solicitud de rectificación o recurso interpuesto | `rectification_or_appeal_filed` | `boolean` | Art. 27.2.c) |
| Sanción derivada de la regularización | `sanction_derived_from_administration_regularisation` | `boolean` | Art. 27.2.d) |
| Han transcurrido seis meses | `six_month_period_elapsed` | `boolean` (interno) | Art. 27.2.a) |
| Procedencia de la supresión del recargo | `surcharge_waiver_applies` | `boolean` | Art. 27.2, párrafo quinto |
| Recargo sobre el que se aplica la reducción | `surcharge_amount` | `money` | Art. 27.5 |
| Recargo ingresado en el plazo del art. 62.2 | `surcharge_paid_within_voluntary_period` | `boolean` | Art. 27.5 |
| Deuda ingresada en el plazo del art. 62.2 | `tax_debt_paid_within_voluntary_period` | `boolean` | Art. 27.5 |
| Aplazamiento concedido con garantía | `instalment_granted_with_guarantee` | `boolean` | Art. 27.5 |
| Se cumplen los requisitos de la reducción | `reduction_applicable` | `boolean` (interno) | Art. 27.5 |
| Importe de la reducción | `surcharge_reduction_amount` | `money` | Art. 27.5 |
| Recargo una vez reducido | `reduced_surcharge_amount` | `money` | Art. 27.5 |
| Requisitos de la reducción cumplidos | `reduction_requirements_met` | `boolean` | Art. 27.5 |

## W6-LGT-03 — `Lgt_enforcement_surcharges` (art. 28 y RGR 72)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Tipo de recargo del período ejecutivo | `LgtEnforcementSurchargeType` | `enumeration` de 4 constructores | Art. 28.1 |
| Recargo exigible y su importe | `LgtEnforcementSurcharge` | `scope` | Arts. 28.1 a 28.4 y 28.6 |
| Compatibilidad con los intereses de demora | `LgtEnforcementInterestCompatibility` | `scope` | Art. 28.5 y RGR 72 |
| Deuda de otro Estado o entidad internacional (asistencia mutua) | `mutual_assistance_debt` | `boolean` | Art. 28.6 |
| Pago total antes de la notificación de la providencia de apremio | `paid_before_enforcement_notice` | `boolean` | Art. 28.2 |
| Pago total antes de la finalización del plazo del art. 62.5 | `paid_before_reduced_enforcement_deadline` | `boolean` | Art. 28.3 |
| Recargo exigible | `enforcement_surcharge_type` | `LgtEnforcementSurchargeType` | Art. 28.1 |
| Porcentaje del recargo exigible | `applicable_surcharge_percentage` | `decimal` | Arts. 28.2 a 28.4 |
| Clasificación interna del recargo | `surcharge_type` | `LgtEnforcementSurchargeType` (interno) | Art. 28.1 |
| Inicio del período ejecutivo | `enforcement_period_start_date` | `date` | Art. 28.1 y RGR 72.1 |
| Fecha del ingreso | `payment_date` | `date` | RGR 72.1 |
| Los intereses se devengan desde el inicio del período ejecutivo | `interest_chargeable_from_enforcement_start` | `boolean` | Art. 28.5 |
| Base de los intereses del período ejecutivo | `enforcement_interest_base` | `money` | RGR 72.2 |
| Inicio de los intereses del período ejecutivo | `enforcement_interest_start_date` | `date` | RGR 72.1 |
| Fin de los intereses del período ejecutivo | `enforcement_interest_end_date` | `date` | RGR 72.1 |

Constructores de `LgtEnforcementSurchargeType`: `Executive` (art. 28.2), `ReducedEnforcement`
(art. 28.3), `OrdinaryEnforcement` (art. 28.4) y `NoEnforcementSurcharge` (art. 28.6).

## W6-LGT-04 — `Lgt_voluntary_period_deadlines` (art. 62.1 y 62.2, RGR 11.2)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Plazo de las deudas resultantes de una autoliquidación | `LgtSelfAssessmentDeadline` | `scope` | Art. 62.1 |
| Plazo de las deudas resultantes de una liquidación | `LgtAssessmentLiquidationDeadline` | `scope` | Art. 62.2 |
| Fecha que fija la normativa del tributo | `tax_deadline_date` | `date` | Art. 62.1 |
| El vencimiento es día inhábil | `deadline_is_statutory_holiday` | `boolean` | Art. 62.2 y RGR 11.2 |
| Primer día hábil siguiente | `next_business_day_date` | `date` | Art. 62.2 y RGR 11.2 |
| El vencimiento cae en sábado | `deadline_falls_on_saturday` | `boolean` (interno) | RGR 11.2 |
| Día del mes de la notificación | `notification_day` | `integer` (interno) | Art. 62.2 |
| Vencimiento antes del traslado | `calendar_deadline_date` | `date` (interno) | Art. 62.2 |
| Notificación entre los días uno y 15 | `first_half_of_month_notification` | `boolean` | Art. 62.2 |

## W6-LGT-05 — `Lgt_prescription_periods` (arts. 66 y 66 bis)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Derecho que prescribe | `LgtPrescribedRight` | `enumeration` de 4 constructores | Art. 66 |
| Plazo de prescripción del art. 66 | `LgtPrescriptionPeriod` | `scope` | Art. 66 |
| Plazo de comprobación de bases y deducciones | `LgtCompensationCheckPeriod` | `scope` | Art. 66 bis |
| Derecho que se computa | `prescribed_right` | `LgtPrescribedRight` | Art. 66 |
| Se comprueban bases compensadas o deducciones aplicadas | `compensated_bases_or_applied_deductions_to_check` | `boolean` | Art. 66 bis.2 |
| Años del plazo de comprobación | `check_right_prescription_years` | `integer` | Art. 66 bis.1 y 66 bis.2 |
| Día inicial del plazo de comprobación | `check_right_prescription_start_date` | `date` | Art. 66 bis.2 |

Constructores de `LgtPrescribedRight`: `DetermineTaxDebtByAssessment` (66.a), `EnforcePaymentOfLiquidatedDebt`
(66.b), `RequestRefunds` (66.c) y `ObtainRefunds` (66.d).

## W6-LGT-06 — `Lgt_prescription_computation` (art. 67)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Regla de cómputo del día inicial | `LgtPrescriptionStartRule` | `enumeration` de 8 constructores | Arts. 67.1 y 67.2 |
| Día inicial del plazo de prescripción | `LgtPrescriptionStartDate` | `scope` | Arts. 67.1 y 67.2 |
| Regla aplicable | `start_rule` | `LgtPrescriptionStartRule` | Art. 67.1 |
| Plazo para solicitar o efectuar la devolución | `refund_deadline_date` | `optional of date` | Art. 67.1, casos c) y d) |
| Notificación de la última actuación recaudatoria | `latest_collection_action_notice_date` | `optional of date` | Art. 67.2, párrafo tercero |

Constructores de `LgtPrescriptionStartRule`: `AssessmentFromFilingDeadline` (67.1.a),
`AssessmentFromAccrualForPeriodicReceiptTaxes` (67.1, párrafo segundo),
`EnforcementFromVoluntaryPeriodEnd` (67.1.b), `RequestRefundFromRefundDeadline` (67.1.c),
`ObtainRefundFromRefundDeadline` (67.1.d),
`SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd` (67.2, párrafo primero),
`SecondaryLiabilityFromResponsibilityFacts` (67.2, párrafo segundo) y
`SecondaryLiabilityFromLatestCollectionAction` (67.2, párrafo tercero).

## W6-LGT-07 — `Lgt_prescription_interruption` (art. 68)

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Clase de acto interruptivo | `LgtInterruptiveActKind` | `enumeration` de 14 constructores | Art. 68.1 a 68.5 |
| Acto interruptivo | `LgtInterruptiveAct` | `structure` | Art. 68 |
| Interrupción y reinicio del cómputo | `LgtPrescriptionInterruption` | `scope` | Art. 68 |
| Fecha del acto interruptivo | `act_date` | `date` | Art. 68 |
| Clase del acto interruptivo | `act_kind` | `LgtInterruptiveActKind` | Art. 68 |
| Actos interruptivos | `interruptive_acts` | `list of LgtInterruptiveAct` | Art. 68 |
| Día inicial del cómputo interrumpido | `initial_prescription_start_date` | `date` | Art. 67 |
| Notificación de la resolución firme | `firm_resolution_notice_date` | `optional of date` | Art. 68.7, párrafo primero |
| Firmeza de la conclusión del concurso | `insolvency_conclusion_firm_date` | `optional of date` | Art. 68.7, párrafo segundo |
| Obligación mancomunada | `obligation_is_joint_shared` | `boolean` | Art. 68.8, párrafo primero |
| Reclamación a un solo obligado | `claim_limited_to_one_obligor` | `boolean` | Art. 68.8, párrafo primero |
| Tributación distinta en las obligaciones conexas | `connected_obligations_with_different_taxation` | `boolean` | Art. 68.9 |
| Actos aplicables al derecho computado | `applicable_acts` | `list of LgtInterruptiveAct` (interno) | Art. 68.1 a 68.4 |
| Número de actos interruptivos | `interruptive_acts_count` | `integer` | Art. 68 |
| Hubo interrupción | `interruption_occurred` | `boolean` | Art. 68.6 |
| El reinicio espera a la resolución firme | `restart_waits_for_firm_resolution` | `boolean` | Art. 68.7 |
| La interrupción alcanza a los demás obligados | `interruption_extends_to_other_obligors` | `LgtInterruptionExtension` | Art. 68.8 |
| La interrupción alcanza a las obligaciones conexas | `interruption_extends_to_connected_obligations` | `LgtInterruptionExtension` | Art. 68.9 |

Constructores de `LgtInterruptiveActKind`: `AdministrationAssessmentAction` (68.1.a),
`ClaimOrAppealFiled` (68.1.b, 68.2.b, 68.3.b y 68.4.c), `ActDuringClaimOrAppeal` (68.1.b),
`CriminalReferralOrProsecutorComplaint` (68.1.b), `JudicialStayOrder` (68.1.b y 68.2.b),
`TaxpayerAssessmentAction` (68.1.c), `AdministrationCollectionAction` (68.2.a),
`TaxpayerPaymentAction` (68.2.c), `InsolvencyDeclaration` (68.2.b),
`CivilOrCriminalCollectionAction` (68.2.b), `TaxpayerRefundRequest` (68.3.a),
`AdministrationRefundAction` (68.4.a), `TaxpayerRectificationAction` (68.3.a) y `MutualAssistanceAct`
(68.5).
