> Using Lgt_prescription_computation

# Tests (Coder) — W6-LGT-06 Cómputo de los plazos de prescripción: el día inicial de cada derecho del art. 66

Cubre las ocho reglas del art. 67 LGT: el día siguiente al hecho que señala cada letra del
apartado 1, el día de devengo de los tributos de cobro periódico por recibo —el único día inicial
que **no** es el siguiente— y las tres reglas de los responsables del apartado 2.

El ticket no declara umbrales en dinero (`boundary_thresholds` vacío): los dos tipos de frontera que
sí tiene el módulo son el de calendario, que es la clase de entrada declarada `boundary_dates`, y el
de la regla que no suma el día. El primero se prueba con los últimos días de mes de 31 y de 30 días
(`|2026-12-31|`, `|2026-01-31|`, `|2026-06-30|`, `|2026-09-30|`), con el 28 de febrero de un año
común (`|2026-02-28|`) y con el 29 de febrero de un año bisiesto (`|2024-02-29|`), que es donde se
rompen los cómputos de plazos. El segundo, con la misma fecha de entrada en la regla del devengo y
en la del caso a): el 31 de diciembre de 2026 es día inicial en una y el 1 de enero de 2027 en la
otra, de modo que un error de un día no puede confundirse con un error de fecha.

Cada caso aporta también fechas distintas de la que su regla usa, para probar el contrato de la
`catala-metadata` congelada: cada regla usa la suya y las demás son irrelevantes.

## 1. Reglas del apartado 1 (arts. 66 y 67.1 LGT)

```catala
#[test]
declaration scope Test_Case_A_Day_After_Filing_Deadline:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_A_Day_After_Filing_Deadline:
  # Caso a): «desde el día siguiente a aquel en que finalice el plazo reglamentario para
  # presentar la correspondiente declaración o autoliquidación».
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-04-21|
```

```catala
#[test]
declaration scope Test_Case_A_Filing_Deadline_At_Year_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_A_Filing_Deadline_At_Year_End:
  # Frontera de fecha: un plazo que termina el último día del año empieza a contarse el primero
  # del siguiente, sin quedarse en el mismo día ni saltarse ninguno.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2027-02-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_Case_A_Filing_Deadline_At_Month_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_A_Filing_Deadline_At_Month_End:
  # Frontera de fecha: 31 de enero. El día siguiente es el 1 de febrero, no el 32 de enero.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.voluntary_period_end_date equals |2026-03-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_Case_A_Filing_Deadline_Last_Day_Of_February_Non_Leap:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_A_Filing_Deadline_Last_Day_Of_February_Non_Leap:
  # Frontera de fecha: 2026 no es bisiesto, así que el 28 de febrero es el último día del mes y el
  # día siguiente es el 1 de marzo.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-04-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-03-01|
```

```catala
#[test]
declaration scope Test_Case_A_Filing_Deadline_Leap_Year_February_Twenty_Ninth:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_A_Filing_Deadline_Leap_Year_February_Twenty_Ninth:
  # Frontera de fecha: 2024 es bisiesto y el plazo termina el 29 de febrero; el día siguiente es
  # el 1 de marzo.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.voluntary_period_end_date equals |2024-04-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

```catala
#[test]
declaration scope Test_Periodic_Receipt_Starts_On_The_Accrual_Day:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Periodic_Receipt_Starts_On_The_Accrual_Day:
  # Art. 67.1, párrafo segundo: en los tributos de cobro periódico por recibo el plazo «comenzará
  # el día de devengo del tributo», que es el propio día y no el siguiente. La fecha de
  # presentación es muy anterior para que se vea que no se usa.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-06-20|
  definition result.accrual_date equals Present content |2026-03-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-03-31|
```

```catala
#[test]
declaration scope Test_Periodic_Receipt_Accrual_At_Year_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Periodic_Receipt_Accrual_At_Year_End:
  # Frontera de fecha: el devengo del 31 de diciembre es el día inicial; no se desplaza al 1 de
  # enero del año siguiente porque esta regla no suma el día.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-11-20|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-12-31|
```

```catala
#[test]
declaration scope Test_Periodic_Receipt_Accrual_At_Month_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Periodic_Receipt_Accrual_At_Month_End:
  # Frontera de fecha: devengo el 31 de enero y devengo el 30 de junio. Las dos fechas se quedan
  # como están: el día de devengo se publica sin desplazamiento.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-11-20|
  definition result.accrual_date equals Present content |2026-01-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-01-31|
```

```catala
#[test]
declaration scope Test_Periodic_Receipt_Accrual_Leap_Year_Twenty_Ninth:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Periodic_Receipt_Accrual_Leap_Year_Twenty_Ninth:
  # Frontera de fecha: el 29 de febrero de un año bisiesto es día inicial de la regla del devengo
  # sin pasar al 1 de marzo.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2024-01-20|
  definition result.voluntary_period_end_date equals |2024-11-20|
  definition result.accrual_date equals Present content |2024-02-29|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-02-29|
```

```catala
#[test]
declaration scope Test_Same_Date_Case_A_And_Periodic_Receipt_Differ_By_One_Day:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Same_Date_Case_A_And_Periodic_Receipt_Differ_By_One_Day:
  # La misma fecha de entrada —el último día del año— en la regla del caso a) y en la del devengo:
  # el caso a) suma el día y el devengo no. Es la frontera que distingue un error de un día de un
  # error de fecha, con el mismo 31 de diciembre de 2026 en las dos reglas.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_Case_B_Day_After_Voluntary_Period_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_B_Day_After_Voluntary_Period_End:
  # Caso b): «desde el día siguiente a aquel en que finalice el plazo de pago en período
  # voluntario». Frontera de fecha: el plazo termina el último día de junio.
  definition result.start_rule equals EnforcementFromVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_Case_C_Day_After_Refund_Request_Deadline:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_C_Day_After_Refund_Request_Deadline:
  # Caso c): «desde el día siguiente a aquel en que finalice el plazo para solicitar la
  # correspondiente devolución derivada de la normativa de cada tributo». Frontera de fecha: el
  # plazo de solicitud termina el 30 de septiembre.
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-09-30|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-10-01|
```

```catala
#[test]
declaration scope Test_Case_D_Day_After_Refund_Period_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_D_Day_After_Refund_Period_End:
  # Caso d): «desde el día siguiente a aquel en que finalicen los plazos establecidos para
  # efectuar las devoluciones derivadas de la normativa de cada tributo». Frontera de fecha: el
  # plazo de devolución termina el 31 de diciembre.
  definition result.start_rule equals ObtainRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

## 2. Reglas de los responsables (art. 67.2 LGT)

```catala
#[test]
declaration scope Test_Secondary_Liability_Main_Debtor_Voluntary_Period_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Secondary_Liability_Main_Debtor_Voluntary_Period_End:
  # Art. 67.2, párrafo primero: «desde el día siguiente a la finalización del plazo de pago en
  # periodo voluntario del deudor principal». Frontera de fecha: fin de año.
  definition result.start_rule equals SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_Secondary_Liability_Responsibility_Facts:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Secondary_Liability_Responsibility_Facts:
  # Art. 67.2, párrafo segundo: si los hechos que constituyen el presupuesto de la responsabilidad
  # son posteriores, el plazo «se iniciará a partir del momento en que tales hechos hubieran tenido
  # lugar». La fecha va por su propio campo, `responsibility_facts_date`, y no por el devengo del
  # art. 67.1: el 15 de mayo de 2026 da día inicial el 16.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Present content |2026-05-15|
  assertion result.prescription_start_date = Present content |2026-05-16|
```

```catala
#[test]
declaration scope Test_Secondary_Liability_Responsibility_Facts_Leap_Year:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Secondary_Liability_Responsibility_Facts_Leap_Year:
  # Frontera de fecha: los hechos del presupuesto de la responsabilidad se producen el 29 de
  # febrero de un año bisiesto y el día inicial es el 1 de marzo de 2024.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2024-01-20|
  definition result.voluntary_period_end_date equals |2024-03-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Present content |2024-02-29|
  assertion result.prescription_start_date = Present content |2024-03-01|
```

```catala
#[test]
declaration scope Test_Secondary_Liability_Responsibility_Facts_At_Year_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Secondary_Liability_Responsibility_Facts_At_Year_End:
  # Frontera de fecha: los hechos se producen el 31 de diciembre y el día inicial es el 1 de enero
  # del año siguiente.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_Secondary_Liability_Latest_Collection_Action:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Secondary_Liability_Latest_Collection_Action:
  # Art. 67.2, párrafo tercero: para los responsables subsidiarios, «desde la notificación de la
  # última actuación recaudatoria practicada al deudor principal o a cualquiera de los responsables
  # solidarios». Frontera de fecha: notificación el 28 de febrero de un año común.
  definition result.start_rule equals SecondaryLiabilityFromLatestCollectionAction
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-02-28|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-03-01|
```

```catala
#[test]
declaration scope Test_Secondary_Liability_Latest_Collection_Action_At_Month_End:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Secondary_Liability_Latest_Collection_Action_At_Month_End:
  # Frontera de fecha: notificación el 31 de enero; el día siguiente es el 1 de febrero.
  definition result.start_rule equals SecondaryLiabilityFromLatestCollectionAction
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-01-31|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-02-01|
```

## 3. Fechas irrelevantes y frontera del devengo

```catala
#[test]
declaration scope Test_Irrelevant_Dates_Do_Not_Change_The_Result:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Irrelevant_Dates_Do_Not_Change_The_Result:
  # Contrato de la spec congelada: cada regla usa su fecha y las demás son irrelevantes. Aquí las
  # cuatro fechas que el caso a) no usa están muy adelantadas o atrasadas y el resultado no se
  # mueve.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-07-15|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2024-02-29|
  definition result.refund_deadline_date equals Present content |2025-01-31|
  definition result.latest_collection_action_notice_date equals Present content |2025-12-31|
  definition result.responsibility_facts_date equals Present content |2025-06-30|
  assertion result.prescription_start_date = Present content |2026-07-16|
```

```catala
#[test]
declaration scope Test_Devengo_Ignores_Every_Other_Date:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Devengo_Ignores_Every_Other_Date:
  # La regla del devengo no suma el día y tampoco mira las demás fechas: el plazo de presentación,
  # el del período voluntario, el de devolución y la notificación de la última actuación están en
  # fechas muy anteriores o posteriores y el día inicial sigue siendo el de devengo.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2026-06-30|
  definition result.refund_deadline_date equals Present content |2026-01-31|
  definition result.latest_collection_action_notice_date equals Present content |2025-12-31|
  definition result.responsibility_facts_date equals Present content |2025-02-28|
  assertion result.prescription_start_date = Present content |2026-06-30|
```

## Sin el hecho que la regla consume no hay día inicial (ADR 043 §2)

Los dos casos siguientes prueban la rama que antes se rellenaba con `filing_deadline_date`. La regla
del llamador consume una fecha que no consta: el módulo no publica día inicial (`Absent`) en lugar de
publicar una fecha que el art. 67 no fija para esa regla.

```catala
#[test]
declaration scope Test_Case_C_Refund_Deadline_Absent_No_Start_Date:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Case_C_Refund_Deadline_Absent_No_Start_Date:
  # Art. 67.1, caso c): el día inicial es el siguiente al fin del plazo para solicitar la devolución.
  # Sin esa fecha no hay día inicial; `filing_deadline_date` es el hecho del caso a) y no lo sustituye.
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Absent
```

```catala
#[test]
declaration scope Test_Periodic_Receipt_Accrual_Absent_No_Start_Date:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate

scope Test_Periodic_Receipt_Accrual_Absent_No_Start_Date:
  # Art. 67.1, párrafo segundo: el día inicial es el de devengo del tributo. Sin devengo no hay día
  # inicial, y el plazo de pago en período voluntario no es el devengo.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-09-30|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Absent
```
