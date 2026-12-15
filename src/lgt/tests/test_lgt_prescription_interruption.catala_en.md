> Using Lgt_prescription_interruption
> Using Lgt_prescription_periods

# Tests (Coder) — W6-LGT-07 Interrupción de la prescripción: los actos interruptivos del art. 68 y el reinicio del cómputo

Cubre el único `scope` del módulo, `LgtPrescriptionInterruption`: las cuatro listas de actos
interruptivos del art. 68.1 a 68.4, la asistencia mutua del 68.5, el reinicio del cómputo del 68.6
y del 68.7, la extensión a los demás obligados del 68.8 y la de las obligaciones conexas del 68.9.

Umbrales del backlog, con sus literales:

- **El ticket no declara `boundary_thresholds`.** El art. 68 no fija importes ni porcentajes: es
  una lista de actos, una fecha de reinicio y los hechos del llamador, así que no hay literales
  `u-0.01` / `u+0.01` que probar y el módulo no maneja `money` ni `decimal`.

Clases de entrada del ticket, con sus casos:

- **`empty_and_singleton_list`.** El recorrido de la lista de actos tiene dos extremos y los dos se
  prueban: la lista vacía (cero actos, sin interrupción, la fecha de inicio del art. 67 intacta,
  sin extensión a otros obligados) y la lista de un solo acto, que es la forma en que el expediente
  acredita el acto interruptivo típico. Se prueban además listas de dos actos para comprobar que el
  acto que fija el reinicio es el último de los que interrumpen y no el último de los recibidos.
- **`boundary_dates`.** El reinicio es el día siguiente al acto interruptivo, de modo que cada
  frontera de fecha se prueba con el día que le sigue: fin de mes de 31 días (`|2026-12-31|`,
  `|2026-01-31|`), fin de mes de 30 (`|2026-06-30|`), fin de febrero de un año común
  (`|2023-02-28|`, `|2026-02-28|`) y el 29 de febrero de un año bisiesto (`|2024-02-29|`), que es
  el punto donde se rompen los cómputos de plazos (ADR 003, divergencia D-2).

```catala
#[test]
declaration scope Test_Art68_ListaVacia:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_ListaVacia:
  # Art. 68: sin actos interruptivos no hay interrupción. El módulo no inventa una interrupción que
  # no consta y no devuelve el día inicial del art. 67 como si fuera un reinicio: no hay fecha de
  # reinicio (`Absent`) y el estado lo dice (`NoInterruption`). Nada se extiende a los demás
  # obligados.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 0
  assertion result.interruption_occurred = false
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoInterruption
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_1_Singleton_AccionDeLaAdministracion:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_1_Singleton_AccionDeLaAdministracion:
  # Art. 68.1.a): una sola acción de la Administración conducente a la liquidación interrumpe el
  # derecho a liquidar, y el cómputo se reinicia el día siguiente: el 31 de diciembre de 2026 deja
  # el reinicio en el 1 de enero de 2027 (art. 68.6 y art. 5.1 CC).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-12-31|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-12-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2027-01-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_1_ActoDeDevolucion_NoInterrumpeElDerechoA:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_1_ActoDeDevolucion_NoInterrumpeElDerechoA:
  # Art. 68.4.a): la acción de la Administración dirigida a efectuar la devolución es un acto
  # interruptivo del derecho d), no del derecho a). Con el derecho a) computado, la lista de un
  # acto de esa clase no interrumpe nada: no hay fecha de reinicio y el estado es `NoInterruption`.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: AdministrationRefundAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 0
  assertion result.interruption_occurred = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoInterruption
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_2_Recaudacion_ReinicioAlDiaSiguiente:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_2_Recaudacion_ReinicioAlDiaSiguiente:
  # Art. 68.2.a): la acción de la Administración dirigida de forma efectiva a la recaudación
  # interrumpe el derecho a exigir el pago. El acto es del 29 de febrero de un año bisiesto, así que
  # el día siguiente cae en el 1 de marzo de 2024.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2024-02-29|
    -- act_kind: AdministrationCollectionAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2028-02-29|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2024-03-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = Extends
```

```catala
#[test]
declaration scope Test_Art68_7_Concurso_EsperaLaFirmezaDeLaConclusion:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_Concurso_EsperaLaFirmezaDeLaConclusion:
  # Art. 68.7, párrafo segundo: interrumpido el plazo por la declaración del concurso del deudor, el
  # cómputo no se reinicia al día siguiente (art. 68.6) sino cuando adquiere firmeza la resolución
  # judicial de conclusión del concurso, y empieza el día siguiente a esa firmeza (ADR 029 §2.1).
  # El derecho es el b) y la suspensión en vía contencioso-administrativa consta acordada, así que
  # el apartado 7 se aplica (art. 68.7, párrafo tercero).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-01-31|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2026-05-15|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-05-16|
```

```catala
#[test]
declaration scope Test_Art68_7_TantoDeCulpa_EsperaLaResolucionFirme:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_TantoDeCulpa_EsperaLaResolucionFirme:
  # Art. 68.7, párrafo primero, primer hito: interrumpido el plazo por la remisión del tanto de culpa
  # a la jurisdicción penal, el cómputo se reinicia cuando la Administración recibe la notificación
  # de la resolución firme que pone fin al proceso judicial, y empieza el día siguiente (ADR 029
  # §2.1). El hito no es la notificación del Ministerio Fiscal, que además no consta aquí: la
  # denuncia tiene el suyo y se prueba en el §9 (ADR 044 §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-03-15|
    -- act_kind: CriminalReferralToCriminalJurisdiction }]
  definition result.firm_resolution_notice_date equals Present content |2027-02-28|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-03-15|
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2027-03-01|
```

```catala
#[test]
declaration scope Test_Art68_7_ParalizacionSinFechaFirme_VuelveAl68_6:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_ParalizacionSinFechaFirme_VuelveAl68_6:
  # Art. 68.7, párrafo primero: la comunicación judicial de paralización hace que el reinicio espere
  # a la resolución firme. Mientras el llamador no conoce esa fecha —llega en `Absent`—, el módulo
  # no inventa una fecha procesal ni cae al día siguiente al acto: no publica fecha y el estado dice
  # a qué hito se espera (`AwaitingFirmResolutionNotice`), con `restart_waits_for_firm_resolution`
  # en verdadero.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-12-31|
    -- act_kind: JudicialStayOrder }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-12-31|
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingFirmResolutionNotice
```

```catala
#[test]
declaration scope Test_Art68_1_DosActos_ElUltimoFijaElReinicio:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_1_DosActos_ElUltimoFijaElReinicio:
  # Art. 68.6: cada interrupción vuelve a poner el contador a cero, así que con dos actos
  # interruptivos el reinicio es el día siguiente al más reciente (31 de diciembre de 2026), no al
  # primero (28 de febrero de 2026, fin de febrero de un año común).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-12-31|
      -- act_kind: TaxpayerAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-12-31|
  assertion result.interruptive_acts_count = 2
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_Art68_1_DosActos_ElUltimoNoInterrumpe:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_1_DosActos_ElUltimoNoInterrumpe:
  # Art. 68.2.b) frente al art. 68.1: la declaración del concurso interrumpe el derecho b) pero no
  # el a). Con el derecho a) computado, el único acto interruptivo es el primero y el reinicio se
  # cuenta desde él: el último de la lista recibida no es el último de los que interrumpen.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-06-30|
      -- act_kind: TaxpayerAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-12-31|
      -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2027-06-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-12-31|
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art68_3_DevolucionSolicitada:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_3_DevolucionSolicitada:
  # Art. 68.3.a): la actuación fehaciente del obligado que pretende la devolución interrumpe el
  # derecho a solicitarla y el cómputo se reinicia el día siguiente al 30 de junio.
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: TaxpayerRefundRequest }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.interruption_extends_to_other_obligors = Extends
```

```catala
#[test]
declaration scope Test_Art68_3_RectificacionDeLaAutoliquidacion:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_3_RectificacionDeLaAutoliquidacion:
  # Art. 68.3.a): la letra a) une «la devolución, el reembolso o la rectificación de su
  # autoliquidación», así que la rectificación también interrumpe el derecho a solicitar. El acto es
  # del 31 de enero y el reinicio cae en el 1 de febrero.
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-01-31|
    -- act_kind: TaxpayerRectificationAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.prescription_restart_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_Art68_4_RectificacionNoInterrumpeElDerechoD:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_4_RectificacionNoInterrumpeElDerechoD:
  # Art. 68.4: la rectificación de la autoliquidación la enumera el apartado 3.a) y el apartado 4 no
  # la recoge, así que no interrumpe el derecho a obtener las devoluciones.
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: TaxpayerRectificationAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 0
  assertion result.interruption_occurred = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoInterruption
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_4_AccionDeLaAdministracionParaDevolver:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_4_AccionDeLaAdministracionParaDevolver:
  # Art. 68.4.a): la acción de la Administración dirigida a efectuar la devolución o el reembolso
  # interrumpe el derecho a obtener las devoluciones.
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: AdministrationRefundAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art68_5_AsistenciaMutua_DerechoA:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_5_AsistenciaMutua_DerechoA:
  # Art. 68.5: las actuaciones realizadas en otro Estado en el marco de la asistencia mutua producen
  # efectos interruptivos aunque no los produzcan en ese Estado. Aquí, sobre el derecho a liquidar.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: MutualAssistanceAct }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.prescription_restart_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art68_5_AsistenciaMutua_DerechoB:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_5_AsistenciaMutua_DerechoB:
  # Art. 68.5 sobre el derecho b): el apartado 5 no distingue el derecho del que provenga el acto
  # análogo, así que la asistencia mutua interrumpe también el derecho a exigir el pago.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: MutualAssistanceAct }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.prescription_restart_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art68_5_AsistenciaMutua_DerechoC:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_5_AsistenciaMutua_DerechoC:
  # Art. 68.5 sobre el derecho c): la asistencia mutua interrumpe también el derecho a solicitar las
  # devoluciones, cuya lista del apartado 3 no tiene ningún acto de la Administración española.
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: MutualAssistanceAct }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.prescription_restart_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art68_5_AsistenciaMutua_DerechoD:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_5_AsistenciaMutua_DerechoD:
  # Art. 68.5 sobre el derecho d): la asistencia mutua interrumpe también el derecho a obtener las
  # devoluciones.
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: MutualAssistanceAct }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.prescription_restart_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art68_8_MancomunadaReclamadaEnParte_NoExtiende:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_8_MancomunadaReclamadaEnParte_NoExtiende:
  # Art. 68.8, párrafo primero, segunda frase: si la obligación es mancomunada y solo se reclama a
  # uno de los obligados la parte que le corresponde, el plazo no se interrumpe para los demás. La
  # interrupción consta para el obligado reclamado, pero no se extiende.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals true
  definition result.claim_limited_to_one_obligor equals true
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_8_MancomunadaReclamadaEntera_Extiende:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_8_MancomunadaReclamadaEntera_Extiende:
  # Art. 68.8, párrafo primero: la excepción pide las dos cosas a la vez —obligación mancomunada y
  # reclamación limitada a la parte de uno—. Con la obligación mancomunada pero reclamada entera, la
  # interrupción se extiende a todos los obligados.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals true
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = Extends
```

```catala
#[test]
declaration scope Test_Art68_8_Solidaria_ExtiendeAunqueSeReclameAUno:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_8_Solidaria_ExtiendeAunqueSeReclameAUno:
  # Art. 68.8, párrafo primero: «incluidos los responsables» y la solidaridad no admiten la
  # excepción, que el precepto reserva a la obligación mancomunada.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals true
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = Extends
```

```catala
#[test]
declaration scope Test_Art68_8_SinInterrupcion_NoExtiende:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_8_SinInterrupcion_NoExtiende:
  # Art. 68.8: la regla del párrafo primero es «Interrumpido el plazo …», así que sin acto
  # interruptivo no hay efecto que extender, aunque la obligación no sea mancomunada.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals true
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruption_occurred = false
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_9_ObligacionesConexas_DerechoA:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_9_ObligacionesConexas_DerechoA:
  # Art. 68.9: la interrupción del derecho a) relativa a una obligación tributaria determina la de
  # los derechos a) y c) de las obligaciones conexas cuando en éstas se produzca o haya de
  # producirse una tributación distinta.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals true
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = Extends
```

```catala
#[test]
declaration scope Test_Art68_9_ObligacionesConexas_DerechoC_NoExtiende:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_9_ObligacionesConexas_DerechoC_NoExtiende:
  # Art. 68.9: el apartado propaga el efecto desde el derecho a) y no desde el c), de modo que una
  # interrupción del derecho a solicitar las devoluciones no se extiende a las obligaciones conexas.
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: TaxpayerRefundRequest }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals true
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
```

```catala
#[test]
declaration scope Test_Art68_7_DerechoB_SinSuspension_NoDifiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_DerechoB_SinSuspension_NoDifiere:
  # Art. 68.7, párrafo tercero: el apartado no se aplica al plazo para exigir el pago cuando no se
  # hubiera acordado la suspensión en vía contencioso-administrativa. Con el derecho b) y sin
  # suspensión, el reinicio es el día siguiente al acto del 68.6 y no la resolución firme que el
  # llamador entrega como señuelo (ADR 029 §2.2).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: CivilOrCriminalCollectionAction }]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-09-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-05-01|
```

```catala
#[test]
declaration scope Test_Art68_7_DerechoB_ConSuspension_Difiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_DerechoB_ConSuspension_Difiere:
  # Art. 68.7, párrafo tercero: con la suspensión acordada, el apartado 7 sí rige para el derecho b)
  # y el cómputo se reinicia el día siguiente a la resolución firme (ADR 029 §2.2 y §2.1).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: CivilOrCriminalCollectionAction }]
  definition result.firm_resolution_notice_date equals Present content |2026-09-30|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
```

```catala
#[test]
declaration scope Test_Art68_7_DerechoB_Concurso_SinSuspension_NoDifiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_DerechoB_Concurso_SinSuspension_NoDifiere:
  # Art. 68.7, párrafo tercero: sin suspensión acordada, tampoco el concurso difiere el plazo del
  # derecho b); la firmeza de la conclusión que el llamador entrega no se usa y el reinicio es el
  # día siguiente a la declaración del concurso (ADR 029 §2.2).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-01-31|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2026-03-31|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_Art68_7_DerechoA_SinSuspension_SiempreDifiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_DerechoA_SinSuspension_SiempreDifiere:
  # Art. 68.7, párrafo tercero, control cruzado: la exclusión alcanza solo al plazo para exigir el
  # pago. Para el derecho a liquidar el booleano es irrelevante y el diferimiento rige siempre; el
  # hito es el de la causa acreditada —el tanto de culpa espera la resolución firme— y se suma un
  # día (ADR 029 §2.2 y §2.1, ADR 044 §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: CriminalReferralToCriminalJurisdiction }]
  definition result.firm_resolution_notice_date equals Present content |2026-09-30|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-11-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
```

## 8. El reinicio diferido, el orden de los actos y el plazo vencido (ADR 043 §1 y §2)

Los escenarios de esta sección prueban las tres cosas que la revisión `#pullrequestreview-6355466491`
exigió y que el módulo no podía expresar con una fecha no opcional: que el art. 68.7 tiene cinco
hitos distintos y no dos, que el reinicio no se calcula sobre una lista desordenada y que un acto
posterior al vencimiento no revive una prescripción ya extinguida. Todos los valores están calculados
a mano desde el texto fijado, y las fechas son de fin de mes para que la frontera del día siguiente
se vea.

```catala
#[test]
declaration scope Test_Art68_7_ConvenioAprobado_DeudaNoSometida:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_ConvenioAprobado_DeudaNoSometida:
  # Art. 68.7, párrafo segundo, segunda frase: «Si se hubiere aprobado un convenio, el plazo de
  # prescripción se iniciará de nuevo en el momento de su aprobación para las deudas tributarias no
  # sometidas al mismo». El reinicio es el día siguiente a la aprobación, no la firmeza de la
  # conclusión (que aquí se declara más tarde a propósito, para que se vea que no se usa).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2027-06-30|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Present content |2026-09-30|
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_7_Convenio_DeudaSometida_Exigible:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_Convenio_DeudaSometida_Exigible:
  # Art. 68.7, párrafo segundo, tercera frase: «Respecto de las deudas tributarias sometidas al
  # convenio concursal, el cómputo del plazo de prescripción se iniciará de nuevo cuando aquéllas
  # resulten exigibles al deudor». Rige la exigibilidad, no la aprobación del convenio.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Present content |2026-09-30|
  definition result.debt_subject_to_convenio equals true
  definition result.convenio_debt_exigible_date equals Present content |2027-01-31|
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2027-02-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_7_Convenio_DeudaSometida_SinFecha:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_Convenio_DeudaSometida_SinFecha:
  # Art. 68.7, párrafo segundo, tercera frase, con la exigibilidad todavía `Absent`: no hay fecha de
  # reinicio y el estado dice a qué se espera. La firmeza de la conclusión del concurso no sustituye
  # a la exigibilidad de una deuda sometida al convenio: son hitos distintos.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2026-12-31|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Present content |2026-09-30|
  definition result.debt_subject_to_convenio equals true
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingConvenioDebtExigibility
```

```catala
#[test]
declaration scope Test_Art68_7_MinisterioFiscal_DevuelveExpediente:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_MinisterioFiscal_DevuelveExpediente:
  # Art. 68.7, párrafo primero, segundo hito: «o cuando se reciba la notificación del Ministerio
  # Fiscal devolviendo el expediente». Es el hito propio de la denuncia, no de la remisión del tanto
  # de culpa, y el módulo lo toma por la clase del acto y no porque prefiera una de las dos fechas:
  # la resolución firme se declara más tarde a propósito y no desplaza a la del Fiscal (ADR 044 §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-03-31|
    -- act_kind: ProsecutorComplaintFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-01-31|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Present content |2026-06-30|
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-03-31|
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_OrdenCronologico_Roto:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_OrdenCronologico_Roto:
  # `List.last_element` devuelve el último de la lista, no el más reciente: con los actos
  # desordenados no se calcula reinicio y el estado lo publica. Los dos actos son interruptivos del
  # derecho a), así que el recuento es dos y el problema es solo el orden.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-06-30|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-03-31|
      -- act_kind: AdministrationAssessmentAction }
  ]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 2
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoChronologicalOrder
```

```catala
#[test]
declaration scope Test_Art68_OrdenCronologico_Conservado:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_OrdenCronologico_Conservado:
  # La misma lista en orden: el último es el más reciente y el reinicio es el día siguiente. La
  # comprobación no rechaza una lista ordenada.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-03-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-06-30|
      -- act_kind: AdministrationAssessmentAction }
  ]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_PlazoVencido_NoSeRevive:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_PlazoVencido_NoSeRevive:
  # Art. 66 con el art. 68: el vencimiento del plazo que estaba corriendo es el 30-06-2026 y el acto
  # llega el 30-09-2026. El derecho ya estaba extinguido y el acto no lo interrumpe, aunque conste y
  # sea de la clase que el derecho a) admite.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-09-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2026-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = PrescriptionAlreadyExpired
```

```catala
#[test]
declaration scope Test_Art68_VencimientoElMismoDia_Interrumpe:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_VencimientoElMismoDia_Interrumpe:
  # Frontera del §7: el plazo concluye al final del día de vencimiento, así que el acto de ese mismo
  # día (30-09-2026) sí interrumpe y el reinicio es el 01-10-2026.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-09-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2026-09-30|
  assertion result.prescription_restart_date = Present content |2026-10-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_EjerciciosVarios_DosInterrupciones:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_EjerciciosVarios_DosInterrupciones:
  # Caso sintético de varios ejercicios: la comprobación de un ejercicio anterior interrumpe en 2023
  # y otra en 2026. Manda la más reciente y el reinicio es el 01-02-2026; el recuento es dos.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2023-01-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction }
  ]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # Vencimiento del plazo en curso acreditado por el llamador (art. 66): cuatro años desde el
  # último acto de la prueba, para que el acto esté acreditadamente dentro de un plazo vivo
  # (ADR 044 §3). No es el plazo que el expediente compone: es la fecha de esta prueba.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 2
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
```

## 9. El contrato v2: orden de la lista entera, vencimiento acreditado y el hito de cada causa (ADR 044)

La revisión `#pullrequestreview-6356628204` encontró tres defectos que la sección 8 no cerraba: que
`acts_chronologically_ordered` solo miraba si el último era un máximo —y una lista `2023, 2021, 2024`
lo es sin estar ordenada—, que un vencimiento `Absent` se leía como «plazo vivo» y que la clase que
agrupaba el tanto de culpa y la denuncia dejaba al módulo eligiendo entre dos notificaciones. Los
cinco escenarios de esta sección prueban el contrato recongelado por el ADR 044, con las fechas
calculadas a mano desde el texto fijado.

```catala
#[test]
declaration scope Test_Art68_OrdenCronologico_UltimoMaximoPeroDesordenado:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_OrdenCronologico_UltimoMaximoPeroDesordenado:
  # Art. 68.6 con el art. 68.7: el último acto de la lista (`2024-02-29`) es el más reciente de los
  # tres, pero la lista no está ordenada porque `2021-05-31` sigue a `2023-01-31`. Que el último sea
  # un máximo no acredita el orden, así que no se publica reinicio y el estado lo dice (ADR 044 §1).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2023-01-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2021-05-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2024-02-29|
      -- act_kind: AdministrationAssessmentAction }
  ]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2031-12-31|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 3
  assertion result.acts_chronologically_ordered = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoChronologicalOrder
```

```catala
#[test]
declaration scope Test_Art68_VencimientoNoAcreditado_NoReinicia:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_VencimientoNoAcreditado_NoReinicia:
  # Art. 66 con el art. 68: el acto consta y es de la clase que el derecho a) admite, pero el
  # vencimiento del plazo que estaba corriendo no consta. La ausencia de evidencia no es prueba de
  # que el plazo siguiera vivo: el módulo no publica reinicio y deja el caso en espera en lugar de
  # resucitar una deuda que quizá estaba extinguida (ADR 044 §3).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-03-31|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 1
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingExpiryAccreditation
```

```catala
#[test]
declaration scope Test_Art68_7_HitoAnteriorAlActo_NoReinicia:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_HitoAnteriorAlActo_NoReinicia:
  # Art. 68.7, párrafo primero: la resolución firme acreditada (`2026-01-31`) es anterior al acto que
  # cierra la interrupción (`2026-06-30`). Un hito anterior no puede ser el día desde el que vuelve a
  # contarse un plazo que empieza después de él, así que el reinicio queda indeterminado en lugar de
  # publicarse con una fecha que el precepto no autoriza (ADR 044 §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: CriminalReferralToCriminalJurisdiction }]
  definition result.firm_resolution_notice_date equals Present content |2026-01-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = MilestoneBeforeAccreditedAct
```

```catala
#[test]
declaration scope Test_Art68_7_Denuncia_SinNotificacionFiscal_Espera:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_Denuncia_SinNotificacionFiscal_Espera:
  # Art. 68.7, párrafo primero, segundo hito: el acto es la denuncia ante el Ministerio Fiscal, así
  # que el hito es la notificación del Fiscal devolviendo el expediente. Hay una resolución firme
  # declarada, pero es de otro proceso y no es el hito de esta causa: el módulo no la toma y espera
  # (ADR 044 §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-05-31|
    -- act_kind: ProsecutorComplaintFiled }]
  definition result.firm_resolution_notice_date equals Present content |2026-12-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-05-31|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingProsecutorFileReturn
```

```catala
#[test]
declaration scope Test_Art68_7_TantoDeCulpa_SinResolucionFirme_Espera:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_TantoDeCulpa_SinResolucionFirme_Espera:
  # Art. 68.7, párrafo primero, primer hito: el acto es la remisión del tanto de culpa, así que el
  # hito es la resolución firme que pone fin al proceso judicial. La notificación del Fiscal consta,
  # pero es el hito de la denuncia y no de esta causa: el módulo espera (ADR 044 §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-05-31|
    -- act_kind: CriminalReferralToCriminalJurisdiction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Present content |2026-08-31|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-05-31|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingFirmResolutionNotice
```

## 10. El recurso contencioso-administrativo frente a la reclamación: dos actos, dos efectos (ADR 044 §5)

El art. 68.7, párrafo primero, nombra como primera causa que difiere el reinicio «la interposición del
recurso ante la jurisdicción contencioso-administrativa», y el hito es la notificación de la
resolución firme que pone fin al proceso judicial. La reclamación económico-administrativa no está en
ese párrafo: interrumpe por el art. 68.1.b) y reinicia al día siguiente por el art. 68.6. Los dos
escenarios siguientes fijan esa diferencia, que el contrato anterior no podía expresar porque las dos
causas compartían la clase `ClaimOrAppealFiled`.

```catala
#[test]
declaration scope Test_Art68_7_RecursoContenciosoAdministrativo_Difiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_RecursoContenciosoAdministrativo_Difiere:
  # Art. 68.7, párrafo primero, primera causa: el recurso ante la jurisdicción
  # contencioso-administrativa interrumpido el 28-02-2026 no reinicia al día siguiente, sino cuando la
  # Administración recibe la notificación de la resolución firme (31-01-2027) y desde el día siguiente
  # (ADR 044 §5 y §2).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-01-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2027-02-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_7_ReclamacionEconomicoAdministrativa_NoDifiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_ReclamacionEconomicoAdministrativa_NoDifiere:
  # Art. 68.1.b) con el art. 68.6: la interposición de la reclamación es «reclamaciones o recursos de
  # cualquier clase» e interrumpe, pero no está entre las causas del apartado 7, así que el cómputo se
  # reinicia el día siguiente al acto aunque una resolución firme conste después (ADR 044 §5).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: ClaimOrAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-01-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-03-01|
  assertion result.restart_state = Restarted
```

## 11. El recurso contencioso-administrativo interrumpe los cuatro derechos y solo difiere donde el texto lo manda (ADR 044 §5)

El art. 68.2.b), el 68.3.b) y el 68.4.c) dicen «reclamaciones o recursos de cualquier clase», así que el
recurso ante la jurisdicción contencioso-administrativa interrumpe también los derechos b), c) y d). El
párrafo tercero del art. 68.7 exceptúa **solo** el plazo para exigir el pago cuando no se hubiera
acordado la suspensión: con ese derecho el diferimiento exige la suspensión, y con los otros tres rige
siempre. Los tres escenarios siguientes fijan las tres combinaciones.

```catala
#[test]
declaration scope Test_Art68_7_RecursoContencioso_DerechoB_ConSuspension_Difiere:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_RecursoContencioso_DerechoB_ConSuspension_Difiere:
  # Art. 68.2.b) con el art. 68.7, párrafos primero y tercero: el recurso interrumpe el derecho a exigir
  # el pago y, con la suspensión acordada en vía contencioso-administrativa, el cómputo espera la
  # resolución firme: 31-01-2027 y reinicio el 01-02-2027 (ADR 044 §5).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-01-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2027-02-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_7_RecursoContencioso_DerechoB_SinSuspension_ReiniciaAlDiaSiguiente:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_RecursoContencioso_DerechoB_SinSuspension_ReiniciaAlDiaSiguiente:
  # Art. 68.7, párrafo tercero: «no será aplicable al plazo de prescripción del derecho … para exigir el
  # pago cuando no se hubiera acordado la suspensión». Sin suspensión, el recurso sigue interrumpiendo
  # (art. 68.2.b) pero el cómputo se reinicia el día siguiente al acto, 01-03-2026, aunque la
  # resolución firme conste después (ADR 044 §5).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-01-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-03-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_Art68_7_RecursoContencioso_DerechoC_DifiereSinSuspension:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_Art68_7_RecursoContencioso_DerechoC_DifiereSinSuspension:
  # Art. 68.3.b) con el art. 68.7: la interposición, tramitación o resolución de recursos de cualquier
  # clase interrumpe el derecho a solicitar las devoluciones, y el párrafo tercero no exceptúa ese
  # plazo, así que el cómputo espera la resolución firme aunque no haya suspensión (ADR 044 §5).
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-01-31|
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2027-02-01|
  assertion result.restart_state = Restarted
```
