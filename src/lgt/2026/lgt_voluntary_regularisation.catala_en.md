> Module Lgt_voluntary_regularisation
> Using Lgt_late_filing_surcharge
> Using Lgt_late_payment_interest
> Using Lgt_prescription_periods
> Using Lgt_prescription_computation
> Using Lgt_prescription_interruption

# W6-LGT-08 — Regularización voluntaria: el recargo del art. 27, el interés del art. 26 y el estado del derecho de los arts. 66 a 68 sobre el expediente

Este módulo **no transcribe ningún precepto nuevo**. Es la costura que conecta los cuatro módulos ya
escritos de la deuda tributaria sobre un expediente sintético: el recargo por declaración
extemporánea sin requerimiento previo (art. 27, `Lgt_late_filing_surcharge`, W6-LGT-02), el interés
de demora (art. 26, `Lgt_late_payment_interest`, W6-LGT-01), el día inicial del cómputo de la
prescripción (art. 67, `Lgt_prescription_computation`, W6-LGT-06) y la interrupción (art. 68,
`Lgt_prescription_interruption`, W6-LGT-07), con el plazo del art. 66 (`Lgt_prescription_periods`,
W6-LGT-05) que los tres últimos consumen.

Ninguna de esas cuatro piezas se recalcula aquí. El recargo lo publica el módulo del art. 27, el
interés el del art. 26 y el reinicio el del art. 68; lo que este módulo añade es la **conexión**, y
con ella tres estados que ningún módulo suelto podía publicar:

| Magnitud | Quién la calcula | Qué añade la costura |
| :--- | :--- | :--- |
| Recargo del art. 27.2 y su reducción del 27.5 | `LgtLateFilingSurcharge`, `LgtLateFilingSurchargeReduction` | nada: se copia tal cual |
| Salvedad del art. 26.2.b) in fine | `LgtLateFilingSurcharge` (`interest_excluded_by_surcharge`) | el hecho combinado que la salvedad consume (ADR 055 §1) |
| Inicio del interés en la rama del 15 por ciento | `LgtLateFilingSurchargeInterest` | se usa solo cuando el régimen no excluye el interés |
| Importe del interés | `LgtDefaultInterestAccrual`, `LgtDefaultInterestPeriod`, `LgtDefaultInterestAmount` | el estado que distingue el importe calculado del tipo no acreditado |
| Día inicial del art. 67 | `LgtPrescriptionStartDate` | nada: se copia tal cual |
| Interrupción del art. 68 | `LgtPrescriptionInterruption` | el estado del derecho en la fecha de referencia |

**Todos los datos del expediente son sintéticos.** No hay ni un dato real de personas ni de ningún
contribuyente: las fechas, importes y actos de los casos son inventados para probar el cómputo.

## 1. Texto fijado

Las citas de este módulo van a `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (Ley 58/2003, de 17 de
diciembre, General Tributaria, BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`,
entrada `LGT_58_2003` del `sources/MANIFEST.json`), que es el mismo texto contra el que se
transcribieron los cuatro módulos enlazados:

- art. 27.1 y su párrafo segundo, en las líneas 542 a 544: prestación accesoria por presentar fuera de
  plazo sin requerimiento previo, y qué se considera requerimiento previo;
- art. 27.2, párrafos primero a tercero, en las líneas 546 a 550: la escala del 1 por ciento más 1 por
  ciento por mes completo, el recargo del 15 por ciento pasados 12 meses y los intereses de esa rama;
- art. 27.2, párrafo cuarto, en la línea 552: el tramo de interés que no se exige en las liquidaciones
  derivadas de declaraciones extemporáneas;
- art. 27.3, en la línea 568, y art. 27.5, en las líneas 572 a 574: compatibilidad con el período
  ejecutivo y reducción del 25 por ciento;
- art. 26.2, letra b) y su salvedad, en las líneas 506 a 518; art. 26.3 en la línea 520; art. 26.4 en
  las líneas 522 a 524; art. 26.6 en las líneas 528 a 530;
- arts. 66, en las líneas 1316 a 1324; 67, en las líneas 1344 a 1362; y 68, en las líneas 1370 a 1418.

Este módulo **no copia** esos párrafos: los cita por línea y remite al módulo que los transcribió
literalmente, para que el texto legal viva en un solo sitio. Las frases entre comillas angulares que
aparecen en los comentarios del código son extractos de esos párrafos, copiados sin alteración.

## 2. Alcance

- `LgtRegularisationCharge` — arts. 27.1, 27.2, 27.3 y 27.5 y arts. 26.2.b), 26.3, 26.4 y 26.6: el
  recargo del expediente, su reducción, y el interés del art. 26 en los dos regímenes del art. 27.2.
- `LgtRegularisationPrescriptionCheck` — arts. 66, 67 y 68: el día inicial, el vencimiento acreditado,
  el reinicio acreditado y el estado del derecho en la fecha de referencia del expediente.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 27.2, párrafos quinto a séptimo (supresión del recargo por regularización de otros períodos):
  tiene su propio scope en `LgtLateFilingSurchargeWaiver`, con cinco hechos que no pertenecen al
  expediente de esta costura; conectar esa rama es otro ticket y no se simula aquí.
- Art. 27.4: requisito formal de identificación del período impositivo, sin magnitud.
- Art. 26.1, párrafo segundo, y art. 26.5: reglas sobre lo que la Administración no tiene que probar y
  sobre la nueva liquidación tras una anulación. Ninguna de las dos aparece en el expediente regular.
- Art. 28: los recargos del período ejecutivo son del módulo `Lgt_enforcement_surcharges` (W6-LGT-03).
  Art. 27.3 se limita a publicar si se añaden, como ya hace el módulo del recargo.
- Art. 67.2: la costura admite el día inicial de los responsables porque `LgtPrescriptionStartDate` lo
  publica, pero el expediente de los casos es el del obligado principal.

## 3. La salvedad del art. 26.2.b) in fine: qué booleano la consume

El art. 26.2.b) exige el interés cuando finaliza el plazo de presentación de una autoliquidación «salvo
lo dispuesto en el apartado 2 del artículo 27 de esta ley relativo a la presentación de declaraciones
extemporáneas sin requerimiento previo». El apartado 2 del art. 27 tiene dos ramas y solo una excluye
el interés:

- el párrafo segundo, con la escala del 1 por ciento más 1 por ciento por mes completo, dice que el
  recargo «excluirá las sanciones que hubieran podido exigirse y los intereses de demora devengados
  hasta la presentación de la autoliquidación o declaración»;
- el párrafo tercero, con el 15 por ciento, excluye solo las sanciones y añade que en esos casos «se
  exigirán los intereses de demora por el período transcurrido desde el día siguiente al término de
  los 12 meses posteriores a la finalización del plazo establecido para la presentación hasta el
  momento en que la autoliquidación o declaración se haya presentado».

Por eso la salvedad **no se aplica con la procedencia del recargo**, que es cierta en las dos ramas,
sino con el hecho de que el régimen excluya el interés: `interest_excluding_regime_applies` es
`late_filing_surcharge_applies and interest_excluded_by_surcharge`. El contrato del fragmento apuntaba
a `late_filing_surcharge_applies` a secas (W6-LGT-01, `consumes`), y esa lectura habría dejado sin
interés la rama del 15 por ciento, que el art. 27.2, párrafo tercero, exige. La corrección del extremo
del contrato y su motivo están en el ADR 055 §1; el alcance del módulo del art. 26 no se toca.

## 4. Las tasas no están en `sources/`: el estado `unknown` y no el cero

El tipo del interés de demora es el interés legal del dinero incrementado en el 25 por ciento, salvo el
que fije la Ley de Presupuestos Generales del Estado y salvo el interés legal de las deudas
garantizadas (art. 26.6). **Ni el interés legal del dinero ni el tipo de la Ley de Presupuestos están
en `sources/`**: son entradas del llamador con su tipo declarado (ADR 018 §4). Lo que sí está en el
texto fijado son los porcentajes del recargo —1 por ciento, 15 por ciento y la reducción del 25 por
ciento— y los cuatro años del art. 66, y esos no se teclean: los publican sus módulos.

De ahí la regla de esta costura: cuando el expediente no acredita la tasa del período, el importe del
interés **no se publica** y el estado es `InterestDueRateNotAccredited`. Un `$0.00` ahí sería una
cifra inventada —diría que no se debe nada— y el texto no dice eso: dice que hay un interés cuyo tipo
el expediente no aporta. La lista de tramos vacía es la ausencia de tramos acreditados, no un tipo
cero, y su importe no llega a ninguna salida.

Lo mismo con el vencimiento de la prescripción: `LgtPrescriptionInterruption` ya distingue el
vencimiento no acreditado del plazo vivo (ADR 044 §3), y esta costura hereda esa distinción en
`right_status = PrescriptionNotAccredited`. Sin vencimiento acreditado no se publica ni «prescrito» ni
«no prescrito».

## 5. Modelo

```catala-metadata
declaration enumeration LgtRegularisationInterestStatus:
  # Art. 26.2.b) in fine, leído con el art. 27.2: el recargo de la escala del 1 por ciento excluye
  # «los intereses de demora devengados hasta la presentación» y la rama del 15 por ciento los exige
  # «desde el día siguiente al término de los 12 meses». El estado separa la exclusión del importe
  # calculado y de la tasa que el expediente no acredita: sin tasa no hay cero.
  -- InterestExcludedByLateFilingSurcharge
  -- InterestDueAndComputed
  -- InterestDueRateNotAccredited

declaration enumeration LgtRegularisationRightStatus:
  # Arts. 66 y 68: estado del derecho del art. 66 en la fecha de referencia del expediente. El
  # vencimiento es un hecho que hay que acreditar (ADR 044 §3 y ADR 054 §1): sin él el estado es
  # `PrescriptionNotAccredited`, que no es «no prescrito».
  -- PrescriptionPeriodRunning
  -- PrescriptionExpired
  -- PrescriptionNotAccredited

declaration scope LgtRegularisationCharge:
  # Arts. 27.1, 27.2, 27.3 y 27.5 sobre el expediente de una autoliquidación presentada fuera de
  # plazo, y arts. 26.2.b), 26.3, 26.4 y 26.6 para el interés que el art. 27 no excluye. El recargo
  # lo publica `Lgt_late_filing_surcharge` (W6-LGT-02) y el interés `Lgt_late_payment_interest`
  # (W6-LGT-01); este scope no recalcula ninguno de los dos.
  input prior_administrative_requirement content boolean
  input presented_after_statutory_deadline content boolean
  input paid_or_requested_deferral_at_presentation content boolean
  input filing_deadline_date content date
  input presentation_date content date
  input complete_months_of_delay content integer
  input amount_to_be_paid content money
  input surcharge_paid_within_voluntary_period content boolean
  input tax_debt_paid_within_voluntary_period content boolean
  input instalment_granted_with_guarantee content boolean
  input liquidation_derived_from_late_declaration content boolean
  input sanction_suspension_before_voluntary_period_end content boolean
  input executive_or_reduced_enforcement_surcharge_chargeable content boolean
  input interest_delay_days content integer
  input administration_delays content list of Lgt_late_payment_interest.LgtAdministrationDelay
  input interest_accrual_start_date_general content date
  input accredited_interest_rate_segments content optional of list of Lgt_late_payment_interest.LgtInterestRateSegment
  input interest_segments_cover_accrual_period content boolean
  applicability_scope scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability
  surcharge_scope scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge
  reduction_scope scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction
  surcharge_interest_scope scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest
  accrual_scope scope Lgt_late_payment_interest.LgtDefaultInterestAccrual
  period_scope scope Lgt_late_payment_interest.LgtDefaultInterestPeriod
  amount_scope scope Lgt_late_payment_interest.LgtDefaultInterestAmount
  internal interest_excluding_regime_applies content boolean
  internal interest_rate_accredited content boolean
  output late_filing_surcharge_applies content boolean
  output surcharge_percentage content decimal
  output late_filing_surcharge content money
  output surcharge_reduction_amount content money
  output reduced_surcharge_amount content money
  output enforcement_period_surcharges_also_chargeable content boolean
  output interest_excluded_by_surcharge_regime content boolean
  output interest_accrual_start_date content optional of date
  output interest_accrual_days content integer
  # Art. 26.4: días de dilación imputable a la Administración, no la exclusión del art. 27.2.
  output interest_excluded_days content integer
  output interest_status content LgtRegularisationInterestStatus
  output default_interest_amount content optional of money

declaration scope LgtRegularisationPrescriptionCheck:
  # Arts. 66, 67 y 68 sobre el expediente: el plazo lo publica `Lgt_prescription_periods`
  # (W6-LGT-05), el día inicial `Lgt_prescription_computation` (W6-LGT-06) y la interrupción
  # `Lgt_prescription_interruption` (W6-LGT-07). Este scope no añade años ni actos: compone los
  # tres y publica el estado del derecho en la fecha de referencia.
  input prescribed_right content Lgt_prescription_periods.LgtPrescribedRight
  input start_rule content Lgt_prescription_computation.LgtPrescriptionStartRule
  input filing_deadline_date content date
  input voluntary_period_end_date content date
  input accrual_date content optional of date
  input refund_deadline_date content optional of date
  input latest_collection_action_notice_date content optional of date
  input responsibility_facts_date content optional of date
  input interruptive_acts content list of Lgt_prescription_interruption.LgtInterruptiveAct
  input firm_resolution_notice_date content optional of date
  input prosecutor_file_return_notice_date content optional of date
  input insolvency_conclusion_firm_date content optional of date
  input convenio_approval_date content optional of date
  input debt_subject_to_convenio content boolean
  input convenio_debt_exigible_date content optional of date
  input accredited_prescription_expiry_date content optional of date
  input accredited_restarted_prescription_expiry_date content optional of date
  input administrative_court_suspension_agreed content boolean
  input obligation_is_joint_shared content boolean
  input claim_limited_to_one_obligor content boolean
  input connected_obligations_with_different_taxation content boolean
  input reference_date content date
  period_scope scope Lgt_prescription_periods.LgtPrescriptionPeriod
  start_scope scope Lgt_prescription_computation.LgtPrescriptionStartDate
  interruption_scope scope Lgt_prescription_interruption.LgtPrescriptionInterruption
  output prescription_years content integer
  output prescription_start_date content optional of date
  output prescription_expiry_date content optional of date
  output effective_prescription_expiry_date content optional of date
  output restart_state content Lgt_prescription_interruption.LgtPrescriptionRestartState
  output prescription_restart_date content optional of date
  output interruption_occurred content boolean
  output interruption_extends_to_other_obligors content Lgt_prescription_interruption.LgtInterruptionExtension
  output interruption_extends_to_connected_obligations content Lgt_prescription_interruption.LgtInterruptionExtension
  output right_status content LgtRegularisationRightStatus
```

## 6. El recargo, la reducción y el interés del expediente

```catala
scope LgtRegularisationCharge:
  # Contrato de entradas (art. 27.1 y 27.2): los tres hechos del módulo del recargo, las dos fechas
  # del expediente, los meses completos que el llamador cuenta de fecha a fecha (ADR 018 §7.1) y el
  # importe a ingresar de la autoliquidación.
  #   -- prior_administrative_requirement: hay actuación administrativa con conocimiento formal del
  #      obligado conducente al reconocimiento, regularización, comprobación, inspección,
  #      aseguramiento o liquidación de la deuda.
  #   -- presented_after_statutory_deadline: la autoliquidación se presentó después del término del
  #      plazo de presentación e ingreso.
  #   -- paid_or_requested_deferral_at_presentation: al presentar se ingresó o se solicitó
  #      aplazamiento, fraccionamiento o compensación (art. 27.3).
  #   -- filing_deadline_date y presentation_date: el término del plazo y la fecha de presentación.
  #   -- complete_months_of_delay: meses completos de retraso; precondición entero ≥ 0.
  #   -- amount_to_be_paid: importe a ingresar resultante de la autoliquidación.
  definition applicability_scope.prior_administrative_requirement equals
    prior_administrative_requirement
  definition applicability_scope.presented_after_statutory_deadline equals
    presented_after_statutory_deadline
  definition applicability_scope.paid_or_requested_deferral_at_presentation equals
    paid_or_requested_deferral_at_presentation

  # Contrato de entradas (art. 27.2 y 27.5): el recargo y su reducción se piden con los mismos
  # hechos que publica su módulo. La reducción no se calcula aquí.
  definition surcharge_scope.filing_deadline_date equals filing_deadline_date
  definition surcharge_scope.presentation_date equals presentation_date
  definition surcharge_scope.complete_months_of_delay equals complete_months_of_delay
  definition surcharge_scope.amount_to_be_paid equals amount_to_be_paid

  definition reduction_scope.surcharge_amount equals surcharge_scope.late_filing_surcharge
  definition reduction_scope.surcharge_paid_within_voluntary_period equals
    surcharge_paid_within_voluntary_period
  definition reduction_scope.tax_debt_paid_within_voluntary_period equals
    tax_debt_paid_within_voluntary_period
  definition reduction_scope.instalment_granted_with_guarantee equals
    instalment_granted_with_guarantee

  # Art. 27.2, párrafo tercero y cuarto: la fecha de inicio del interés de la rama del 15 por ciento
  # y el hecho de que la liquidación derive de una declaración extemporánea.
  definition surcharge_interest_scope.filing_deadline_date equals filing_deadline_date
  definition surcharge_interest_scope.liquidation_derived_from_late_declaration equals
    liquidation_derived_from_late_declaration

  # Art. 27.1: la presencia del recargo del art. 27 en el expediente.
  definition late_filing_surcharge_applies equals
    applicability_scope.late_filing_surcharge_applies

  # Art. 27.3: si al presentar no hubo ingreso ni solicitud de aplazamiento, la liquidación por
  # recargos e intereses de la presentación extemporánea no impide los del período ejecutivo.
  definition enforcement_period_surcharges_also_chargeable equals
    applicability_scope.enforcement_period_surcharges_also_chargeable

  # Art. 27.2: el tipo del recargo, tal como lo publica su módulo. La escala del 1 por ciento y la del
  # 15 por ciento no se reescriben aquí y el tipo se publica siempre, porque es el de la escala del
  # artículo y no de este expediente.
  definition surcharge_percentage equals surcharge_scope.surcharge_percentage

  # Art. 27.1: `late_filing_surcharge_applies` decide si el art. 27 rige en el expediente. Cuando no
  # rige —presentación en plazo o requerimiento previo— no hay recargo que exigir y los tres importes
  # del artículo son $0.00. Ese cero es del hecho que **no existe** (`not_applicable`) y se distingue
  # del hecho que **no consta**: si lo que falta es la tasa del interés, el importe no se publica y el
  # estado lo dice. El importe de la escala que el módulo del art. 27 calcula no se da a conocer, para
  # que ningún lector sume un recargo que el art. 27.1 no permite.
  definition late_filing_surcharge equals
    if late_filing_surcharge_applies then surcharge_scope.late_filing_surcharge else $0.00

  # Art. 27.5: la reducción del 25 por ciento y el importe reducido, sin recalcular el porcentaje.
  definition surcharge_reduction_amount equals
    if late_filing_surcharge_applies then reduction_scope.surcharge_reduction_amount else $0.00
  definition reduced_surcharge_amount equals
    if late_filing_surcharge_applies then reduction_scope.reduced_surcharge_amount else $0.00

  # Art. 26.2.b) in fine: la salvedad que excluye el interés es el régimen que lo excluye, no la
  # procedencia del recargo. En la rama del 15 por ciento el recargo es exigible y el interés
  # también, desde el día siguiente al término de los 12 meses (art. 27.2, párrafo tercero).
  definition interest_excluding_regime_applies equals
    late_filing_surcharge_applies and surcharge_scope.interest_excluded_by_surcharge

  definition interest_excluded_by_surcharge_regime equals interest_excluding_regime_applies

  # Art. 26.2.b): el supuesto del interés es la presentación extemporánea de la autoliquidación, y la
  # salvedad entra por el hecho combinado de arriba.
  definition accrual_scope.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition accrual_scope.late_filing_surcharge_regime_applies equals
    interest_excluding_regime_applies
  definition accrual_scope.sanction_suspension_before_voluntary_period_end equals
    sanction_suspension_before_voluntary_period_end
  definition accrual_scope.executive_or_reduced_enforcement_surcharge_chargeable equals
    executive_or_reduced_enforcement_surcharge_chargeable

  # Art. 26.3: «el importe no ingresado en plazo» es el importe a ingresar de la autoliquidación
  # extemporánea. El supuesto del cobro de una devolución improcedente no es el de este expediente y
  # su campo va con el cero literal que el artículo pone para el importe que no se devengó: no es una
  # cifra estimada ni entra en ninguna base mientras el supuesto sea el de la letra b).
  definition accrual_scope.unpaid_in_time_amount equals amount_to_be_paid
  definition accrual_scope.improperly_refunded_amount equals $0.00

  # Arts. 26.3 y 26.4: los dos extremos identifican la ventana del devengo y los días los cuenta el
  # llamador sobre esa misma ventana (ADR 018 §3: Catala 1.3.2 no convierte la diferencia de dos
  # fechas en un `integer`); las dilaciones imputables a la Administración descuentan dentro del
  # módulo del art. 26. El inicio es el que publica `interest_accrual_start_date`, no el término del
  # plazo de presentación: en la rama del 15 por ciento el devengo arranca al término de los 12 meses
  # (art. 27.2, párrafo tercero) y en el supuesto sin recargo, el día que el llamador acredita. Cuando
  # el régimen excluye el interés, la ventana es la del retraso completo porque es la que el artículo
  # excluye, y sus días no llegan a ningún importe.
  definition period_scope.delay_start_date equals
    if not late_filing_surcharge_applies then interest_accrual_start_date_general
    else if (interest_excluding_regime_applies) then filing_deadline_date
    else surcharge_interest_scope.late_filing_interest_start_date
  definition period_scope.delay_end_date equals presentation_date
  definition period_scope.delay_days equals interest_delay_days
  definition period_scope.administration_delays equals administration_delays

  # Arts. 26.3 y 26.6: la base la publica el módulo del art. 26 —con su $0 cuando la salvedad deja el
  # interés sin devengo— y los tramos de tipo son los que el expediente acredita. Una lista vacía es
  # la ausencia de tramos acreditados: no es un tipo cero y su importe no se publica.
  definition amount_scope.default_interest_base equals accrual_scope.default_interest_base
  definition amount_scope.interest_rate_segments equals
    match accredited_interest_rate_segments with pattern
    -- Absent: []
    -- Present content segments: segments

  definition interest_accrual_days equals period_scope.interest_accrual_days

  # Art. 26.4: `interest_excluded_days` son los días de **dilación imputable a la Administración** que
  # descuenta el módulo del art. 26 y no tienen nada que ver con `interest_excluded_by_surcharge_regime`,
  # que es el hecho del art. 27.2 que deja el interés sin devengo. Los dos nombres dicen «excluido» y
  # este módulo publica los dos hechos, así que la confusión se cierra aquí.
  definition interest_excluded_days equals period_scope.interest_excluded_days

  # Un tramo acreditado solo vale si cubre el período de devengo que el expediente cuenta; sin las
  # dos cosas no hay tasa que aplicar y el importe no se publica (ADR 055 §2).
  definition interest_rate_accredited equals
    (match accredited_interest_rate_segments with pattern
     -- Absent: false
     -- Present content segments: true)
    and interest_segments_cover_accrual_period

  # Art. 27.2, párrafo segundo: en la escala del 1 por ciento el recargo excluye los intereses
  # devengados hasta la presentación. Art. 27.2, párrafo tercero: en la rama del 15 por ciento se
  # exigen desde el día siguiente al término de los 12 meses, y esa fecha la publica el módulo del
  # recargo. Sin recargo en el expediente, el inicio es el que el llamador acredite (art. 26.2.b sin
  # salvedad).
  definition interest_accrual_start_date equals
    if not late_filing_surcharge_applies then
      Present content interest_accrual_start_date_general
    else if (interest_excluding_regime_applies) then Absent
    else Present content surcharge_interest_scope.late_filing_interest_start_date

  # Estado del interés: la exclusión del art. 27.2, el importe calculado con la tasa acreditada o la
  # tasa que el expediente no aporta. No hay un cuarto estado con importe cero.
  definition interest_status equals
    if interest_excluding_regime_applies then InterestExcludedByLateFilingSurcharge
    else if interest_rate_accredited then InterestDueAndComputed
    else InterestDueRateNotAccredited

  # Art. 26.3: el importe solo se da a conocer cuando la tasa está acreditada. Con el régimen que
  # excluye el interés no hay importe que publicar —la exclusión no es un cero— y sin tasa tampoco.
  definition default_interest_amount equals
    if interest_status = InterestDueAndComputed then
      Present content amount_scope.default_interest_amount
    else Absent
```

## 7. El estado del derecho de los arts. 66 a 68

```catala
scope LgtRegularisationPrescriptionCheck:
  # Contrato de entradas (art. 66): el derecho cuyo plazo se computa, tal como lo enumera el módulo
  # del art. 66. La cifra de años de ese plazo no se teclea: se lee de `prescription_years`.
  definition period_scope.prescribed_right equals prescribed_right

  # Contrato de entradas (art. 67): la regla del día inicial que corresponde al derecho, con sus
  # fechas. Las cuatro fechas que solo existen en algunos supuestos son opcionales y la rama
  # `Absent` no se rellena con otra fecha (ADR 043 §2).
  definition start_scope.start_rule equals start_rule
  definition start_scope.filing_deadline_date equals filing_deadline_date
  definition start_scope.voluntary_period_end_date equals voluntary_period_end_date
  definition start_scope.accrual_date equals accrual_date
  definition start_scope.refund_deadline_date equals refund_deadline_date
  definition start_scope.latest_collection_action_notice_date equals
    latest_collection_action_notice_date
  definition start_scope.responsibility_facts_date equals responsibility_facts_date

  # Contrato de entradas (art. 68): los actos acreditados con su fecha y su clase, los hitos del
  # apartado 7 y el vencimiento del plazo en curso. Sin vencimiento acreditado el módulo del art. 68
  # no publica reinicio (ADR 044 §3) y este scope no lo sustituye.
  definition interruption_scope.prescribed_right equals prescribed_right
  definition interruption_scope.interruptive_acts equals interruptive_acts
  definition interruption_scope.firm_resolution_notice_date equals firm_resolution_notice_date
  definition interruption_scope.prosecutor_file_return_notice_date equals
    prosecutor_file_return_notice_date
  definition interruption_scope.insolvency_conclusion_firm_date equals
    insolvency_conclusion_firm_date
  definition interruption_scope.convenio_approval_date equals convenio_approval_date
  definition interruption_scope.debt_subject_to_convenio equals debt_subject_to_convenio
  definition interruption_scope.convenio_debt_exigible_date equals convenio_debt_exigible_date
  definition interruption_scope.prescription_expiry_date equals
    accredited_prescription_expiry_date
  definition interruption_scope.administrative_court_suspension_agreed equals
    administrative_court_suspension_agreed
  definition interruption_scope.obligation_is_joint_shared equals obligation_is_joint_shared
  definition interruption_scope.claim_limited_to_one_obligor equals claim_limited_to_one_obligor
  definition interruption_scope.connected_obligations_with_different_taxation equals
    connected_obligations_with_different_taxation

  # Art. 66: los años del plazo, publicados una sola vez por su módulo.
  definition prescription_years equals period_scope.prescription_years

  # Art. 67: el día inicial, que puede no constar.
  definition prescription_start_date equals start_scope.prescription_start_date

  # Arts. 68.6 y 68.7: el reinicio del cómputo y su estado, sin reordenar el expediente ni fabricar
  # el hito que no consta (ADR 044 §1 y §2).
  definition restart_state equals interruption_scope.restart_state
  definition prescription_restart_date equals interruption_scope.prescription_restart_date
  definition interruption_occurred equals interruption_scope.interruption_occurred
  definition interruption_extends_to_other_obligors equals
    interruption_scope.interruption_extends_to_other_obligors
  definition interruption_extends_to_connected_obligations equals
    interruption_scope.interruption_extends_to_connected_obligations

  # Art. 68.8 y 68.9: cuando el acto acreditado es posterior al vencimiento, el derecho ya estaba
  # extinguido y el estado es `PrescriptionExpired`; no se reinicia un plazo que no existía.
  definition prescription_expiry_date equals accredited_prescription_expiry_date

  # Arts. 66 y 68: el vencimiento que rige en la fecha de referencia. Con un reinicio acreditado es el
  # del plazo nuevo; en los demás casos es el acreditado del plazo en curso. Se publica aparte de
  # `prescription_expiry_date` —que es el vencimiento del plazo **anterior** al último acto y el que
  # consume el módulo del art. 68 (ADR 044 §3)— para que quien lea la salida del estado no tenga que
  # componerlo, y para que el estado y la fecha no puedan decir cosas distintas del mismo plazo.
  definition effective_prescription_expiry_date equals
    if restart_state = Restarted then accredited_restarted_prescription_expiry_date
    else accredited_prescription_expiry_date

  # Arts. 66 y 68: el estado del derecho en la fecha de referencia del expediente. Con un reinicio
  # acreditado el plazo que corre es el nuevo, y su vencimiento es otro hecho que hay que acreditar:
  # sin él el estado es `PrescriptionNotAccredited`, no «no prescrito». Los estados de espera del
  # art. 68.7 y los dos defectos del expediente (`NoChronologicalOrder` y
  # `MilestoneBeforeAccreditedAct`) tampoco acreditan el derecho, así que comparten ese estado.
  definition right_status equals
    if restart_state = PrescriptionAlreadyExpired then PrescriptionExpired
    else if restart_state = Restarted then
      (match accredited_restarted_prescription_expiry_date with pattern
       -- Absent: PrescriptionNotAccredited
       -- Present content expiry:
          if reference_date > expiry then PrescriptionExpired
          else PrescriptionPeriodRunning)
    else if restart_state = NoInterruption then
      (match accredited_prescription_expiry_date with pattern
       -- Absent: PrescriptionNotAccredited
       -- Present content expiry:
          if reference_date > expiry then PrescriptionExpired
          else PrescriptionPeriodRunning)
    else PrescriptionNotAccredited
```

## 8. El expediente sintético

Los dos casos que los tests de frontera ejecutan, con fechas inventadas y sin ningún dato real:

| Caso | Término del plazo | Presentación | Meses completos | Régimen | Recargo | Interés |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| A | `2026-01-20` | `2026-03-10` | `1` | escala del 1 por ciento | 2 % de `$2,500.00` = `$50.00`; reducido del 27.5 = `$37.50` | excluido por el art. 27.2, párrafo segundo |
| B | `2025-01-15` | `2026-03-10` | `13` | 15 por ciento | 15 % de `$2,500.00` = `$375.00` | exigible desde `2026-01-16`; tasa no acreditada en `sources/` → estado `InterestDueRateNotAccredited` y sin importe |

En el caso B el tránsito a los 12 meses se calcula con las fechas: el día del duodécimo aniversario
del término (`2026-01-15`) todavía rige la escala y el día siguiente ya es la rama del 15 por ciento
(ADR 018 §7.2), que es la fecha que publica `LgtLateFilingSurchargeInterest`. Los días de devengo de
ese tramo y los tramos de tipo los aporta el llamador: el módulo no los inventa.

Para la prescripción, el expediente sintético es el del derecho a liquidar la deuda (art. 66.a) con el
día inicial del art. 67.1.a) —el día siguiente al término del plazo de presentación— y sin ningún acto
interruptivo acreditado: el estado es `NoInterruption` y, si el vencimiento de cuatro años no consta en
el expediente, `right_status` es `PrescriptionNotAccredited`. El módulo no suma los cuatro años a la
fecha inicial: el vencimiento es un hecho del expediente (ADR 044 §3) y los años, que sí están en el
texto, los publica `LgtPrescriptionPeriod`.

## 9. Notas de modelado

1. **Cero redondeos propios.** El único producto sobre un importe legal lo hacen los módulos del
   recargo y del interés; esta costura no multiplica `money` por nada ni convierte dos veces
   (ADR 003 §3.d). El suelo `$0` de todo importe vive en quien lo calcula (ADR 003 §4.1).
2. **Ni una condición negativa artificial.** Las dos condiciones `not` del código son literales del
   texto: `not late_filing_surcharge_applies` elige el régimen del art. 26.2.b) sin salvedad y
   `not (…)` es la negación de un hecho positivo del expediente, no un `Conflict` silenciado
   (AGENTS.md §1.2). El reparto entre la escala del 1 por ciento y la del 15 por ciento no se hace
   aquí: lo hace el módulo del art. 27 con `label` y `exception`.
3. **Los tipos se leen, no se escriben.** Ni el 1 por ciento, ni el 15 por ciento, ni el 25 por
   ciento de la reducción, ni los cuatro años del art. 66 aparecen **en el código** de este fichero:
   los publican los módulos que transcriben sus preceptos. Las cifras del §1 y del §8 son citas del
   texto y del expediente sintético, no constantes del modelo.
4. **Sin dato no hay cifra.** `interest_segments_cover_accrual_period` es la acreditación declarada
   de que los tramos aportados cubren el período que el expediente cuenta; sin ella el importe no se
   publica, aunque haya tramos. Es la misma disciplina que el caso acreditado nulo del art. 30.2 de
   la LIS.
5. **`unknown` no es cero ni recomendación.** Los dos estados de esta costura —
   `InterestDueRateNotAccredited` y `PrescriptionNotAccredited`— publican que el expediente no
   acredita el hecho. No hay aquí ninguna comparación de escenarios ni ninguna recomendación de
   regularizar: el módulo publica lo que el texto permite calcular con lo que el expediente acredita.
