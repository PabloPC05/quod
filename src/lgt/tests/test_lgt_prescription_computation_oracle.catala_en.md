> Using Lgt_prescription_computation

# Tests (Oracle) — W6-LGT-06 Cómputo de los plazos de prescripción: el día inicial de cada derecho del art. 66

Casos del **Oracle ciego**: cada valor esperado de este fichero está deducido a mano del texto legal
fijado y de la `catala-metadata` congelada por el Planner, sin ejecutar la implementación y sin haber
leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y §5.2). Si un caso falla, el hallazgo es del
módulo o de la spec, y se escala con el cierre JSON: aquí no se adapta ningún valor.

Fuente única, copiada de `sources/` sin resumir: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`) [LGT_58_2003], artículo 67.

La interfaz que se prueba es la `catala-metadata` congelada, con huella
`c5a507895818ad9588920c190861851b3a147a1fd8cb7aa746c6c63dd3f3eba9`: un solo scope,
`LgtPrescriptionStartDate`, con la enumeración `LgtPrescriptionStartRule` de ocho reglas, dos entradas
de fecha obligatorias (`filing_deadline_date`, `voluntary_period_end_date`), cuatro opcionales
(`accrual_date`, `refund_deadline_date`, `latest_collection_action_notice_date`,
`responsibility_facts_date`) y una salida de fecha (`prescription_start_date`).

## Art. 67 — texto fijado

Apartado 1 (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1344-1356`):

```text
1\. El plazo de prescripción comenzará a contarse en los distintos casos a los que se refiere el artículo 66 de esta Ley conforme a las siguientes reglas:

En el caso a), desde el día siguiente a aquel en que finalice el plazo reglamentario para presentar la correspondiente declaración o autoliquidación.

En los tributos de cobro periódico por recibo, cuando para determinar la deuda tributaria mediante la oportuna liquidación no sea necesaria la presentación de declaración o autoliquidación, el plazo de prescripción comenzará el día de devengo del tributo.

En el caso b), desde el día siguiente a aquel en que finalice el plazo de pago en período voluntario, sin perjuicio de lo dispuesto en el apartado 2 de este artículo.

En el caso c), desde el día siguiente a aquel en que finalice el plazo para solicitar la correspondiente devolución derivada de la normativa de cada tributo o, en defecto de plazo, desde el día siguiente a aquel en que dicha devolución pudo solicitarse; desde el día siguiente a aquel en que se realizó el ingreso indebido o desde el día siguiente a la finalización del plazo para presentar la autoliquidación si el ingreso indebido se realizó dentro de dicho plazo; o desde el día siguiente a aquel en que adquiera firmeza la sentencia o resolución administrativa que declare total o parcialmente improcedente el acto impugnado.

En el supuesto de tributos que graven una misma operación y que sean incompatibles entre sí, el plazo de prescripción para solicitar la devolución del ingreso indebido del tributo improcedente comenzará a contarse desde la resolución del órgano específicamente previsto para dirimir cuál es el tributo procedente.

En el caso d), desde el día siguiente a aquel en que finalicen los plazos establecidos para efectuar las devoluciones derivadas de la normativa de cada tributo o desde el día siguiente a la fecha de notificación del acuerdo donde se reconozca el derecho a percibir la devolución o el reembolso del coste de las garantías.
```

Apartado 2 (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1358-1362`), que es el bloque fijado del
ticket:

```text
2\. El plazo de prescripción para exigir la obligación de pago a los responsables solidarios comenzará a contarse desde el día siguiente a la finalización del plazo de pago en periodo voluntario del deudor principal.

No obstante, en el caso de que los hechos que constituyan el presupuesto de la responsabilidad se produzcan con posterioridad al plazo fijado en el párrafo anterior, dicho plazo de prescripción se iniciará a partir del momento en que tales hechos hubieran tenido lugar.

Tratándose de responsables subsidiarios, el plazo de prescripción comenzará a computarse desde la notificación de la última actuación recaudatoria practicada al deudor principal o a cualquiera de los responsables solidarios.
```

Nota de la Ley 7/2012, de 29 de octubre, que modifica el apartado 2 (copiada sin el `>` inicial, que
Catala leería como directiva de módulo):

```text
<small>Se modifica el apartado 2 por el art. 1.5 de la Ley 7/2012, de 29 de octubre. [Ref. BOE-A-2012-13416](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-13416).</small>
```

## Lo que el artículo 67 dice, regla por regla

El módulo no calcula importes: su única operación es situar el **día inicial** del cómputo. La lectura
del artículo es la de que conviven **dos** formas de nombrar el *dies a quo*: la fórmula «desde el día
siguiente a aquel en que…», que aparece en las letras a), b), c) y d) del apartado 1 y en el párrafo
primero del apartado 2, y que excluye el día del hecho (art. 5.1 CC; ADR 003 §2.1); y la fórmula «el
día de devengo del tributo», que aparece **una sola vez** en todo el artículo y nombra el día mismo,
sin sumar (ADR 029 §1.1). Los otros dos párrafos del apartado 2 usan dos fórmulas más —«a partir del
momento en que» y «desde la notificación»— que señalan el hecho del que se cuenta y no el día del
cómputo, de modo que rige el art. 5.1 CC y el día inicial es el siguiente (ADR 029 §1.2).

| Regla del enum | Precepto | Día inicial deducido |
| :--- | :--- | :--- |
| `AssessmentFromFilingDeadline` | 67.1, caso a) (`:1346`) | `filing_deadline_date` + 1 día |
| `AssessmentFromAccrualForPeriodicReceiptTaxes` | 67.1, párrafo segundo (`:1348`) | `accrual_date`, **sin sumar** |
| `EnforcementFromVoluntaryPeriodEnd` | 67.1, caso b) (`:1350`) | `voluntary_period_end_date` + 1 día |
| `RequestRefundFromRefundDeadline` | 67.1, caso c) (`:1352`) | `refund_deadline_date` + 1 día |
| `ObtainRefundFromRefundDeadline` | 67.1, caso d) (`:1356`) | `refund_deadline_date` + 1 día |
| `SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd` | 67.2, párrafo primero (`:1358`) | `voluntary_period_end_date` + 1 día |
| `SecondaryLiabilityFromResponsibilityFacts` | 67.2, párrafo segundo (`:1360`) | `responsibility_facts_date` + 1 día |
| `SecondaryLiabilityFromLatestCollectionAction` | 67.2, párrafo tercero (`:1362`) | `latest_collection_action_notice_date` + 1 día |

Siete de las ocho reglas **suman un día** y solo la del devengo **no suma**: ese es el hallazgo que
este fichero vigila. El contraste se prueba con los mismos literales de fecha en reglas distintas —la
serie `B_Devengo_*` frente a las demás y la terna `Par_Misma_Terna_*`—, de modo que un fallo se lea
como una diferencia de un día y no como un error de fecha. Un módulo que aplique «día siguiente» a todo
el enum acierta en siete y falla en una; un módulo que no sume en ninguna falla en siete y acierta en
una.

Convenciones aplicadas, todas de ADR aceptados:

- «El día siguiente» es `fecha + 1 día`, sin ambigüedad de redondeo: no hay fin de mes que recortar ni
  `Date.add_round_down` que elegir (ADR 003 §2.2). El 31 de diciembre pasa al 1 de enero del año
  siguiente, el 28 de febrero de un año bisiesto pasa al 29 y el 29 de febrero pasa al 1 de marzo: las
  tres fronteras van escritas como casos porque son las fechas en que se rompen los cómputos de plazos
  (ADR 003, divergencia D-2).
- «El día de devengo» es **el día mismo**: el párrafo segundo del apartado 1 no dice «el día siguiente
  al devengo». Es la única excepción del artículo y la que fija la decisión del ADR 029 §1.1.
- La fecha de los hechos del párrafo segundo del apartado 2 entra por **`responsibility_facts_date`**,
  no por `accrual_date`: son dos hechos jurídicos distintos —el devengo del tributo y el presupuesto de
  la responsabilidad— y el texto los nombra con dos nombres distintos (ADR 029 §1.2). Los casos `G_*`
  entregan además un `accrual_date` **deliberadamente distinto**, para que un módulo que siga leyendo
  el devengo devuelva una fecha visiblemente falsa en vez de acertar por coincidencia.
- Las cuatro fechas opcionales solo se rellenan en las reglas que las usan; su rama `Absent` es una
  precondición del llamador y no un supuesto regulado (ADR 003 §4.4; ADR 029 §1.6), así que ningún caso
  de este fichero la ejercita. Los dos campos obligatorios que una regla no necesita se rellenan
  siempre con una fecha **distinta** de la que la regla consume, por el mismo motivo.
- No hay cadena de excepciones que probar: el «sin perjuicio de lo dispuesto en el apartado 2» del caso
  b) y el «no obstante» del párrafo segundo del apartado 2 no se modelan con `label` ni con condiciones
  negativas, sino con **constructores distintos** de `LgtPrescriptionStartRule`. La prevalencia se
  comprueba con el mismo par de fechas en las dos reglas (`C_Fin_De_Mes_2026_01_31`,
  `F_Fin_De_Mes_2026_03_31` y `F_Misma_Fecha_Que_Caso_b_2026_03_31`): el día inicial coincide y lo que
  cambia es el sujeto.
- Ni `Clerk` ni este fichero calculan importes, porcentajes, escalas ni prorrateos: `boundary_thresholds`
  está vacío en el backlog del ticket y los ADR 003 §3.d, §3.e.2 y §4.1 no se activan.

## Art. 67.1, caso a) — `AssessmentFromFilingDeadline`

«Desde el día siguiente a aquel en que finalice el plazo reglamentario para presentar la
correspondiente declaración o autoliquidación.» Día inicial = plazo + 1 día.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_A_Fin_De_Mes_2026_03_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_A_Fin_De_Mes_2026_03_31:
  # Art. 67.1, caso a): plazo que acaba el 31/03/2026 -> día siguiente 01/04/2026.
  # Marzo tiene 31 días, así que el cómputo no cruza de mes.
  # `boundary_dates`: 31 de marzo es fin de mes.
  # Los campos que la regla no lee llevan fechas muy distintas: si el módulo lee
  # otro campo, devuelve una fecha visiblemente falsa.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-03-31|
  definition result.voluntary_period_end_date equals |2026-01-20|
  definition result.accrual_date equals Present content |2026-09-30|
  definition result.refund_deadline_date equals Present content |2026-11-30|
  definition result.latest_collection_action_notice_date equals Present content |2026-12-15|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-04-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_A_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_A_Fin_De_Anio_2026_12_31:
  # Art. 67.1, caso a): plazo que acaba el 31/12/2026 -> día siguiente 01/01/2027,
  # que ya es del ejercicio siguiente.
  # `boundary_dates`: 31 de diciembre es fin de mes y fin de año.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-05-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_A_29_Febrero_Bisiesto_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_A_29_Febrero_Bisiesto_2024_02_29:
  # Art. 67.1, caso a): plazo que acaba el 29/02/2024 (2024 es bisiesto, divisible
  # por 4 y no secular) -> día siguiente 01/03/2024.
  # `boundary_dates`: el 29 de febrero solo existe en año bisiesto.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.voluntary_period_end_date equals |2024-01-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_A_28_Febrero_Bisiesto_2024_02_28:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_A_28_Febrero_Bisiesto_2024_02_28:
  # Art. 67.1, caso a): el día siguiente al 28/02/2024 es el 29/02/2024, porque
  # 2024 es bisiesto. Es la otra mitad de la frontera: un módulo que trate febrero
  # como si tuviera 28 días salta al 01/03/2024 y este caso lo delata.
  # `boundary_dates`: 28 de febrero de año bisiesto.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2024-02-28|
  definition result.voluntary_period_end_date equals |2024-01-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-02-29|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_A_28_Febrero_No_Bisiesto_2027_02_28:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_A_28_Febrero_No_Bisiesto_2027_02_28:
  # Art. 67.1, caso a): en un año no bisiesto (2027 no es divisible por 4), el día
  # siguiente al 28/02/2027 es el 01/03/2027. El par con el caso anterior prueba que
  # el módulo distingue los dos febreros.
  # `boundary_dates`: fin de febrero no bisiesto.
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2027-02-28|
  definition result.voluntary_period_end_date equals |2027-01-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-03-01|
```

## Art. 67.1, párrafo segundo — `AssessmentFromAccrualForPeriodicReceiptTaxes`

«En los tributos de cobro periódico por recibo … el plazo de prescripción comenzará el día de devengo
del tributo.» La ley no dice «el día siguiente al devengo»: dice «el día de devengo», y el día inicial
**es** la fecha de devengo. Es la única regla del artículo en que el valor esperado no es una fecha más
un día (ADR 029 §1.1), y la única que un módulo que sume a todo el enum devuelve mal.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_B_Devengo_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_B_Devengo_Fin_De_Anio_2026_12_31:
  # Art. 67.1, párrafo segundo: «comenzará el día de devengo del tributo».
  # Devengo 31/12/2026 -> día inicial 31/12/2026, sin sumar. Si el módulo aplicara
  # el «día siguiente» del caso a) devolvería 01/01/2027 y este caso lo delata.
  # `boundary_dates`: fin de mes y fin de año.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-05-20|
  definition result.voluntary_period_end_date equals |2026-07-31|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-12-31|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_B_Devengo_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_B_Devengo_29_Febrero_2024_02_29:
  # Art. 67.1, párrafo segundo: devengo el 29/02/2024 -> día inicial 29/02/2024, sin
  # sumar. `boundary_dates`: 29 de febrero bisiesto, la fecha que un «+ 1 día»
  # convertiría en 01/03/2024 y que aquí debe quedarse quieta.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2024-01-31|
  definition result.voluntary_period_end_date equals |2024-03-31|
  definition result.accrual_date equals Present content |2024-02-29|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-02-29|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_B_Devengo_Fin_De_Mes_2026_01_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_B_Devengo_Fin_De_Mes_2026_01_31:
  # Art. 67.1, párrafo segundo: devengo el 31/01/2026 -> día inicial 31/01/2026.
  # `boundary_dates`: fin de mes. Los tres campos opcionales van rellenos (menos el
  # de los hechos) con fechas distintas para que solo el devengo pueda mover el
  # resultado.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-03-15|
  definition result.voluntary_period_end_date equals |2026-04-30|
  definition result.accrual_date equals Present content |2026-01-31|
  definition result.refund_deadline_date equals Present content |2026-06-30|
  definition result.latest_collection_action_notice_date equals Present content |2026-08-31|
  definition result.responsibility_facts_date equals Present content |2026-10-15|
  assertion result.prescription_start_date = Present content |2026-01-31|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_B_Devengo_Fin_De_Junio_2026_06_30:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_B_Devengo_Fin_De_Junio_2026_06_30:
  # Art. 67.1, párrafo segundo: devengo el 30/06/2026 -> día inicial 30/06/2026, que
  # el módulo no puede convertir en 01/07/2026. `boundary_dates`: fin de mes y fin
  # de semestre.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-09-30|
  definition result.voluntary_period_end_date equals |2026-11-30|
  definition result.accrual_date equals Present content |2026-06-30|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-06-30|
```

## Art. 67.1, caso b) — `EnforcementFromVoluntaryPeriodEnd`

«Desde el día siguiente a aquel en que finalice el plazo de pago en período voluntario, sin perjuicio
de lo dispuesto en el apartado 2 de este artículo.» Día inicial = fin del período voluntario + 1 día.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_C_Fin_De_Mes_2026_01_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_C_Fin_De_Mes_2026_01_31:
  # Art. 67.1, caso b): período voluntario que acaba el 31/01/2026 -> día siguiente
  # 01/02/2026. `boundary_dates`: fin de mes.
  definition result.start_rule equals EnforcementFromVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-01-31|
  definition result.accrual_date equals Present content |2026-08-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_C_Fin_De_Junio_2026_06_30:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_C_Fin_De_Junio_2026_06_30:
  # Art. 67.1, caso b): período voluntario que acaba el 30/06/2026 -> día siguiente
  # 01/07/2026. `boundary_dates`: fin de mes.
  definition result.start_rule equals EnforcementFromVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-03-31|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-10-31|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_C_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_C_Fin_De_Anio_2026_12_31:
  # Art. 67.1, caso b): período voluntario que acaba el 31/12/2026 -> día siguiente
  # 01/01/2027. `boundary_dates`: fin de año.
  definition result.start_rule equals EnforcementFromVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_C_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_C_29_Febrero_2024_02_29:
  # Art. 67.1, caso b): período voluntario que acaba el 29/02/2024 -> día siguiente
  # 01/03/2024. `boundary_dates`: 29 de febrero bisiesto.
  definition result.start_rule equals EnforcementFromVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2024-01-15|
  definition result.voluntary_period_end_date equals |2024-02-29|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

## Art. 67.1, caso c) — `RequestRefundFromRefundDeadline`

«Desde el día siguiente a aquel en que finalice el plazo para solicitar la correspondiente devolución
derivada de la normativa de cada tributo o, en defecto de plazo, desde el día siguiente a aquel en que
dicha devolución pudo solicitarse; desde el día siguiente a aquel en que se realizó el ingreso indebido
o desde el día siguiente a la finalización del plazo para presentar la autoliquidación si el ingreso
indebido se realizó dentro de dicho plazo; o desde el día siguiente a aquel en que adquiera firmeza la
sentencia o resolución administrativa que declare total o parcialmente improcedente el acto impugnado.»

El precepto enumera **cuatro** días iniciales alternativos, y las cuatro ramas se resuelven igual: sumar
un día a una fecha que el llamador entrega ya calificada por `refund_deadline_date` (ADR 029 §1.3). Lo
que este fichero prueba es el cálculo, que es el mismo en las cuatro: un día de más, nunca el día de la
fecha entregada.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_D_Fin_De_Junio_2026_06_30:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_D_Fin_De_Junio_2026_06_30:
  # Art. 67.1, caso c): plazo para solicitar la devolución que acaba el 30/06/2026
  # -> día siguiente 01/07/2026. `boundary_dates`: fin de mes.
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-08-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-06-30|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_D_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_D_29_Febrero_2024_02_29:
  # Art. 67.1, caso c): plazo para solicitar la devolución que acaba el 29/02/2024
  # -> día siguiente 01/03/2024. `boundary_dates`: 29 de febrero bisiesto.
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2024-01-31|
  definition result.voluntary_period_end_date equals |2024-04-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2024-02-29|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_D_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_D_Fin_De_Anio_2026_12_31:
  # Art. 67.1, caso c): plazo para solicitar la devolución que acaba el 31/12/2026
  # -> día siguiente 01/01/2027. `boundary_dates`: fin de año. El devengo, relleno
  # con el 28/02/2026, es irrelevante en esta regla.
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-05-31|
  definition result.voluntary_period_end_date equals |2026-09-30|
  definition result.accrual_date equals Present content |2026-02-28|
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

## Art. 67.1, caso d) — `ObtainRefundFromRefundDeadline`

«Desde el día siguiente a aquel en que finalicen los plazos establecidos para efectuar las devoluciones
derivadas de la normativa de cada tributo o desde el día siguiente a la fecha de notificación del
acuerdo donde se reconozca el derecho a percibir la devolución o el reembolso del coste de las
garantías.» Las dos ramas se resuelven igual —fecha entregada + 1 día—, y el llamador elige la suya por
`refund_deadline_date` (ADR 029 §1.4).

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_E_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_E_Fin_De_Anio_2026_12_31:
  # Art. 67.1, caso d): plazo para efectuar la devolución que acaba el 31/12/2026
  # -> día siguiente 01/01/2027. `boundary_dates`: fin de año.
  definition result.start_rule equals ObtainRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.voluntary_period_end_date equals |2026-10-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_E_Fin_De_Mes_2026_01_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_E_Fin_De_Mes_2026_01_31:
  # Art. 67.1, caso d): plazo para efectuar la devolución que acaba el 31/01/2026
  # -> día siguiente 01/02/2026. `boundary_dates`: fin de mes.
  definition result.start_rule equals ObtainRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-07-31|
  definition result.voluntary_period_end_date equals |2026-11-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-01-31|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_E_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_E_29_Febrero_2024_02_29:
  # Art. 67.1, caso d): plazo para efectuar la devolución que acaba el 29/02/2024
  # -> día siguiente 01/03/2024. `boundary_dates`: 29 de febrero bisiesto.
  definition result.start_rule equals ObtainRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2024-03-31|
  definition result.voluntary_period_end_date equals |2024-05-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2024-02-29|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

## Art. 67.2, párrafo primero — `SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd`

«El plazo de prescripción para exigir la obligación de pago a los responsables solidarios comenzará a
contarse desde el día siguiente a la finalización del plazo de pago en periodo voluntario del deudor
principal.» Día inicial = fin del período voluntario del deudor principal + 1 día.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_F_Fin_De_Mes_2026_03_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_F_Fin_De_Mes_2026_03_31:
  # Art. 67.2, párrafo primero: período voluntario del deudor principal que acaba el
  # 31/03/2026 -> día siguiente 01/04/2026. `boundary_dates`: fin de mes.
  definition result.start_rule equals SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-08-31|
  definition result.voluntary_period_end_date equals |2026-03-31|
  definition result.accrual_date equals Present content |2026-05-31|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-04-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_F_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_F_Fin_De_Anio_2026_12_31:
  # Art. 67.2, párrafo primero: período voluntario del deudor principal que acaba el
  # 31/12/2026 -> día siguiente 01/01/2027. `boundary_dates`: fin de año. La
  # notificación de la última actuación (30/06/2026) es irrelevante aquí: es la
  # fecha del párrafo tercero, no la de este.
  definition result.start_rule equals SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-06-30|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_F_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_F_29_Febrero_2024_02_29:
  # Art. 67.2, párrafo primero: período voluntario del deudor principal que acaba el
  # 29/02/2024 -> día siguiente 01/03/2024. `boundary_dates`: 29 de febrero
  # bisiesto.
  definition result.start_rule equals SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2024-01-10|
  definition result.voluntary_period_end_date equals |2024-02-29|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_F_Misma_Fecha_Que_Caso_b_2026_03_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_F_Misma_Fecha_Que_Caso_b_2026_03_31:
  # Art. 67.1, caso b), «sin perjuicio de lo dispuesto en el apartado 2»: con la
  # misma fecha de fin de período voluntario que C_Fin_De_Mes_2026_01_31 desplazada
  # al 31/03/2026, el día inicial es el mismo que el del caso b) (01/04/2026),
  # porque las dos reglas suman un día. El «sin perjuicio» cambia el sujeto, no el
  # día; lo que lo hace efectivo es elegir otro constructor del enum.
  definition result.start_rule equals SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-09-30|
  definition result.voluntary_period_end_date equals |2026-03-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-04-01|
```

## Art. 67.2, párrafo segundo — `SecondaryLiabilityFromResponsibilityFacts`

«No obstante, en el caso de que los hechos que constituyan el presupuesto de la responsabilidad se
produzcan con posterioridad al plazo fijado en el párrafo anterior, dicho plazo de prescripción se
iniciará a partir del momento en que tales hechos hubieran tenido lugar.»

El texto no dice «el día siguiente», pero tampoco dice «el día de los hechos», que es lo que el párrafo
segundo del apartado 1 dice del devengo. «A partir del momento en que tales hechos hubieran tenido
lugar» señala el hecho del que se cuenta, no el día del cómputo, y un plazo «a contar de» un momento
determinado excluye ese día y empieza al siguiente por el art. 5.1 CC. Día inicial = fecha de los hechos
+ 1 día (ADR 029 §1.2).

Dos precisiones de contrato, no de cálculo: la fecha del hecho entra por **`responsibility_facts_date`**
—campo propio, distinto del devengo del art. 67.1—, y la condición «con posterioridad al plazo fijado en
el párrafo anterior» no la verifica el módulo: la hace efectiva el llamador al elegir este constructor en
lugar del párrafo primero (ADR 003 §4.4). Los casos entregan un `accrual_date` deliberadamente distinto
del de los hechos para que un módulo que siguiera leyendo el devengo devuelva una fecha falsa.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_G_Hechos_2026_05_15:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_G_Hechos_2026_05_15:
  # Art. 67.2, párrafo segundo: hechos el 15/05/2026 -> día inicial 16/05/2026. El
  # art. 5.1 CC excluye el día del hecho y el ADR 029 §1.2 lo aplica a este párrafo
  # («2026-05-15 -> 2026-05-16»). El devengo va con otra fecha a propósito.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-04-30|
  definition result.accrual_date equals Present content |2026-03-20|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Present content |2026-05-15|
  assertion result.prescription_start_date = Present content |2026-05-16|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_G_Hechos_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_G_Hechos_29_Febrero_2024_02_29:
  # Art. 67.2, párrafo segundo: hechos el 29/02/2024 -> día inicial 01/03/2024 (un
  # día más: el ADR 029 §1.2 fija justo este par, «2024-02-29 -> 2024-03-01»).
  # `boundary_dates`: 29 de febrero bisiesto.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2024-01-31|
  definition result.voluntary_period_end_date equals |2024-04-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2024-03-31|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Present content |2024-02-29|
  assertion result.prescription_start_date = Present content |2024-03-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_G_Hechos_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_G_Hechos_Fin_De_Anio_2026_12_31:
  # Art. 67.2, párrafo segundo: hechos el 31/12/2026 -> día inicial 01/01/2027
  # («2026-12-31 -> 2027-01-01», ADR 029 §1.2). `boundary_dates`: fin de año; el
  # «día siguiente» cruza el cambio de ejercicio. La notificación de la última
  # actuación (15/07/2026) es irrelevante en esta regla.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.voluntary_period_end_date equals |2026-09-30|
  definition result.accrual_date equals Present content |2026-04-30|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-07-15|
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_G_Hechos_Fin_De_Mes_2026_01_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_G_Hechos_Fin_De_Mes_2026_01_31:
  # Art. 67.2, párrafo segundo: hechos el 31/01/2026 -> día inicial 01/02/2026, no
  # 31/01/2026. `boundary_dates`: fin de mes. Los cuatro opcionales van rellenos y
  # solo el de los hechos puede mover el resultado.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-05-31|
  definition result.voluntary_period_end_date equals |2026-07-31|
  definition result.accrual_date equals Present content |2026-03-01|
  definition result.refund_deadline_date equals Present content |2026-03-31|
  definition result.latest_collection_action_notice_date equals Present content |2026-11-30|
  definition result.responsibility_facts_date equals Present content |2026-01-31|
  assertion result.prescription_start_date = Present content |2026-02-01|
```

## Art. 67.2, párrafo tercero — `SecondaryLiabilityFromLatestCollectionAction`

«Tratándose de responsables subsidiarios, el plazo de prescripción comenzará a computarse desde la
notificación de la última actuación recaudatoria practicada al deudor principal o a cualquiera de los
responsables solidarios.» «Desde la notificación» no es «el día de la notificación»: señala el hecho del
que se cuenta, y el plazo «a contar de» esa fecha excluye el día y empieza al siguiente por el art. 5.1
CC. Día inicial = notificación + 1 día.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_H_Notificacion_Fin_De_Mes_2026_07_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_H_Notificacion_Fin_De_Mes_2026_07_31:
  # Art. 67.2, párrafo tercero: notificación de la última actuación recaudatoria el
  # 31/07/2026 -> día inicial 01/08/2026. `boundary_dates`: fin de mes.
  definition result.start_rule equals SecondaryLiabilityFromLatestCollectionAction
  definition result.filing_deadline_date equals |2026-03-31|
  definition result.voluntary_period_end_date equals |2026-05-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-07-31|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-08-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_H_Notificacion_Fin_De_Anio_2026_12_31:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_H_Notificacion_Fin_De_Anio_2026_12_31:
  # Art. 67.2, párrafo tercero: notificación el 31/12/2026 -> día inicial
  # 01/01/2027. `boundary_dates`: fin de año. El campo del devengo, relleno con un
  # 28/02/2026, es irrelevante en esta regla.
  definition result.start_rule equals SecondaryLiabilityFromLatestCollectionAction
  definition result.filing_deadline_date equals |2026-08-31|
  definition result.voluntary_period_end_date equals |2026-10-31|
  definition result.accrual_date equals Present content |2026-02-28|
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-12-31|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_H_Notificacion_29_Febrero_2024_02_29:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_H_Notificacion_29_Febrero_2024_02_29:
  # Art. 67.2, párrafo tercero: notificación el 29/02/2024 -> día inicial
  # 01/03/2024. `boundary_dates`: 29 de febrero bisiesto.
  definition result.start_rule equals SecondaryLiabilityFromLatestCollectionAction
  definition result.filing_deadline_date equals |2024-01-31|
  definition result.voluntary_period_end_date equals |2024-03-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2024-02-29|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2024-03-01|
```

## La terna decisiva: las cinco mismas fechas en cinco reglas

Con **idénticas** fechas de entrada —la del plazo de presentación, la del fin del período voluntario, el
devengo, el plazo de devolución, la notificación de la última actuación y la fecha de los hechos, todas
el 31/12/2026—, cuatro de las cinco reglas devuelven 01/01/2027 y solo la del devengo devuelve
31/12/2026. Ese único día de diferencia separa la excepción del párrafo segundo del apartado 1 del resto
del artículo, y es lo que distingue un error de un día de un error de fecha: si el módulo se equivoca en
la fecha, fallan las cinco; si suma donde no debe, falla solo la del devengo.

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_b:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_b:
  # Terna común: plazo de presentación, fin del período voluntario, devengo, plazo
  # de devolución, notificación y hechos, todos el 31/12/2026.
  # Art. 67.1, caso b): «desde el día siguiente a aquel en que finalice el plazo de
  # pago en período voluntario» -> 31/12/2026 + 1 = 01/01/2027.
  definition result.start_rule equals EnforcementFromVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Present content |2026-12-31|
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Devengo:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Devengo:
  # La misma terna. Art. 67.1, párrafo segundo: «comenzará el día de devengo del
  # tributo» -> día inicial 31/12/2026, exactamente un día antes que las otras
  # cuatro reglas con las mismas entradas. Un módulo que trate igual las ocho reglas
  # devuelve aquí 01/01/2027 y este caso lo delata; es el caso que hay que mirar
  # porque el error de un día es invisible en los fines de mes que no cruzan año.
  definition result.start_rule equals AssessmentFromAccrualForPeriodicReceiptTaxes
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Present content |2026-12-31|
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2026-12-31|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Responsables_Solidarios:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Responsables_Solidarios:
  # La misma terna. Art. 67.2, párrafo primero: «desde el día siguiente a la
  # finalización del plazo de pago en periodo voluntario del deudor principal» ->
  # 01/01/2027, igual que el caso b) del apartado 1: la diferencia entre las dos
  # reglas es el sujeto, no el día.
  definition result.start_rule equals SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Present content |2026-12-31|
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Notificacion:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Notificacion:
  # La misma terna. Art. 67.2, párrafo tercero: «desde la notificación de la última
  # actuación recaudatoria» -> día inicial 01/01/2027, igual que la regla del
  # párrafo primero del mismo apartado con las mismas entradas: las dos cuentan
  # desde un hecho y suman un día (art. 5.1 CC; ADR 029 §1.2).
  definition result.start_rule equals SecondaryLiabilityFromLatestCollectionAction
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Present content |2026-12-31|
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2027-01-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Hechos:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Par_Misma_Terna_Regla_Hechos:
  # La misma terna. Art. 67.2, párrafo segundo: «a partir del momento en que tales
  # hechos hubieran tenido lugar» -> día inicial 01/01/2027, también un día más. La
  # fecha entra por responsibility_facts_date: el devengo lleva la misma fecha aquí
  # solo para que el contraste con la regla del devengo sea exacto, y con él el
  # módulo que confunda los dos campos devuelve 31/12/2026 en esta regla y falla.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-12-31|
  definition result.voluntary_period_end_date equals |2026-12-31|
  definition result.accrual_date equals Present content |2026-12-31|
  definition result.refund_deadline_date equals Present content |2026-12-31|
  definition result.latest_collection_action_notice_date equals Present content |2026-12-31|
  definition result.responsibility_facts_date equals Present content |2026-12-31|
  assertion result.prescription_start_date = Present content |2027-01-01|
```

## Cobertura de las ocho reglas

Cada constructor de `LgtPrescriptionStartRule` tiene al menos un caso, y las dos reglas de devolución
—que comparten el campo `refund_deadline_date` y difieren en el derecho (solicitar frente a obtener)— se
prueban por separado con la misma fecha, para que un módulo que las confunda se vea:

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Recorrido_Regla_Solicitar_Devolucion:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Recorrido_Regla_Solicitar_Devolucion:
  # Art. 67.1, caso c): derecho a solicitar la devolución. Plazo que acaba el
  # 30/06/2026 -> día inicial 01/07/2026.
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-05-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-06-30|
  definition result.latest_collection_action_notice_date equals Present content |2026-09-30|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-07-01|
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Recorrido_Regla_Obtener_Devolucion:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Recorrido_Regla_Obtener_Devolucion:
  # Art. 67.1, caso d): derecho a obtener la devolución. Con la misma fecha de plazo
  # que el caso anterior (30/06/2026) el día inicial es el mismo —01/07/2026—,
  # porque el cálculo también lo es; lo que no puede intercambiarse sin que el
  # llamador se equivoque de precepto es la regla.
  definition result.start_rule equals ObtainRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-05-31|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2026-06-30|
  definition result.latest_collection_action_notice_date equals Present content |2026-09-30|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Present content |2026-07-01|
```

## Umbrales, fronteras y clases de borde

El ticket no declara **ningún** umbral: `boundary_thresholds` está vacío y `threshold_articles` también,
porque el módulo no recibe importes, porcentajes, años, escalas ni tramos, y su única operación es
sumar un día a una fecha. Por eso `thresholds_verified` del cierre va vacío: no existe aquí un
`u - 0.01` / `u` / `u + 0.01` que desplazar, ni una columna «cuota íntegra» que comprobar, ni una escala
cuyo límite pertenezca al tramo inferior (ADR 003 §1.2 no se activa).

La única clase de borde declarada es **`boundary_dates`**, y su evidencia son las fechas que rompen un
cómputo de plazos, todas dentro de bloques `catala` de este fichero:

| Fecha | Casos que la usan |
| :--- | :--- |
| `|2024-02-29|` (29 de febrero bisiesto) | `A_29_Febrero_Bisiesto_2024_02_29`, `B_Devengo_29_Febrero_2024_02_29`, `C_29_Febrero_2024_02_29`, `D_29_Febrero_2024_02_29`, `E_29_Febrero_2024_02_29`, `F_29_Febrero_2024_02_29`, `G_Hechos_29_Febrero_2024_02_29`, `H_Notificacion_29_Febrero_2024_02_29` |
| `|2024-02-28|` (víspera del 29 bisiesto) | `A_28_Febrero_Bisiesto_2024_02_28` |
| `|2026-01-31|`, `|2026-03-31|`, `|2026-06-30|`, `|2026-07-31|` (fin de mes) | `A_Fin_De_Mes_2026_03_31`, `B_Devengo_Fin_De_Mes_2026_01_31`, `B_Devengo_Fin_De_Junio_2026_06_30`, `C_Fin_De_Mes_2026_01_31`, `C_Fin_De_Junio_2026_06_30`, `D_Fin_De_Junio_2026_06_30`, `E_Fin_De_Mes_2026_01_31`, `F_Fin_De_Mes_2026_03_31`, `G_Hechos_Fin_De_Mes_2026_01_31`, `H_Notificacion_Fin_De_Mes_2026_07_31` |
| `|2026-12-31|` (fin de año) | `A_Fin_De_Anio_2026_12_31`, `B_Devengo_Fin_De_Anio_2026_12_31`, `C_Fin_De_Anio_2026_12_31`, `D_Fin_De_Anio_2026_12_31`, `E_Fin_De_Anio_2026_12_31`, `F_Fin_De_Anio_2026_12_31`, `G_Hechos_Fin_De_Anio_2026_12_31`, `H_Notificacion_Fin_De_Anio_2026_12_31` y la terna `Par_Misma_Terna_*` |

Las clases `negative_money`, `zero_divisor` y `empty_and_singleton_list` no tienen entrada sobre la que
probarse: la interfaz congelada no declara ningún `money`, ninguna `list` y ningún cociente. No se finge
una evidencia que el contrato no admite.

## Lo que este fichero no prueba, y por qué

- **El párrafo de los tributos incompatibles** (`:1354`): la devolución del ingreso indebido del tributo
  improcedente se cuenta «desde la resolución del órgano específicamente previsto para dirimir cuál es el
  tributo procedente», que es una fecha de otro procedimiento y no una de las ocho reglas del enum. Queda
  fuera por decisión del ADR 018 §13 y no se aproxima a ninguna regla.
- **Las ramas alternativas del caso c)** (en defecto de plazo; día del ingreso indebido; firmeza de la
  sentencia) y **la segunda rama del caso d)** (notificación del acuerdo de reconocimiento): las cuatro y
  las dos se resuelven con el mismo cálculo —un día más—, y la fecha de la rama aplicable la entrega el
  llamador por `refund_deadline_date`, ya calificada (ADR 029 §1.3 y §1.4). El fichero prueba el cálculo
  con `2026-06-30`, `2026-12-31` y `2024-02-29`.
- **La rama `Absent` de las cuatro fechas opcionales**: es una precondición incumplida del llamador, no un
  supuesto regulado, y un valor de relleno sería una fecha que la ley no fija (ADR 003 §4.4; ADR 029
  §1.6). Ningún caso la ejercita: cada regla recibe su fecha y las demás son irrelevantes.
- **La condición temporal del párrafo segundo del apartado 2** («con posterioridad al plazo fijado en el
  párrafo anterior»): la hace efectiva el llamador al elegir `SecondaryLiabilityFromResponsibilityFacts`
  en lugar de `SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd`, no el módulo.
- **La composición con los otros módulos** (`Lgt_prescription_periods` y `Lgt_prescription_interruption`):
  este scope publica el día inicial; el plazo de cuatro años y la interrupción los publican otros tickets.

## La rama `Absent` de la fecha que la regla consume no publica día inicial (ADR 043 §2)

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_D_Sin_Plazo_Devolucion_Sin_Dia_Inicial:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_D_Sin_Plazo_Devolucion_Sin_Dia_Inicial:
  # Art. 67.1, caso d) con el plazo para efectuar la devolución sin acreditar: el módulo no publica
  # día inicial. `filing_deadline_date` (20/04/2026) es el hecho del caso a) y no el del caso d).
  definition result.start_rule equals ObtainRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Present content |2026-02-28|
  assertion result.prescription_start_date = Absent
```

```catala
#[test]
declaration scope Test_W6LGT06_Oracle_Responsables_Hechos_Sin_Fecha_Sin_Dia_Inicial:
  output result scope Lgt_prescription_computation.LgtPrescriptionStartDate
scope Test_W6LGT06_Oracle_Responsables_Hechos_Sin_Fecha_Sin_Dia_Inicial:
  # Art. 67.2, párrafo segundo, sin la fecha de los hechos del presupuesto de la responsabilidad: no
  # hay día inicial. La última actuación recaudatoria (31/01/2026) es el hecho del párrafo tercero.
  definition result.start_rule equals SecondaryLiabilityFromResponsibilityFacts
  definition result.filing_deadline_date equals |2026-04-20|
  definition result.voluntary_period_end_date equals |2026-05-20|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Present content |2026-01-31|
  definition result.responsibility_facts_date equals Absent
  assertion result.prescription_start_date = Absent
```
