> Using Lgt_prescription_interruption
> Using Lgt_prescription_periods

# Tests (Oracle) — W6-LGT-07 Interrupción de la prescripción: la lista de fechas de actos interruptivos y el reinicio del cómputo

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 68 completo (líneas 1368-1418) y artículo 66
(líneas 1316-1324).

La interfaz que se prueba es la `catala-metadata` **recongelada por el ADR 043 §1 y §2**: un único
*scope*, `LgtPrescriptionInterruption`, con doce entradas y nueve salidas. `prescription_restart_date`
es `optional of date` y se publica junto con `restart_state`, `acts_chronologically_ordered` y las
cinco fechas de hito del art. 68.7 (resolución firme, notificación del Ministerio Fiscal, firmeza de
la conclusión del concurso, aprobación del convenio y exigibilidad de la deuda sometida al convenio).
Todos los escenarios de este fichero se declaran con el prefijo `Test_W6LGT07_` y definen las **doce**
entradas, porque las nueve salidas dependen de ellas: dejar una sin definir deja la salida sin valor
y la aserción no comprobaría nada.

## 0. Texto fijado que se aplica

### interrupcion_del_derecho_a_art_68_1 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1370–1376

```text
1\. El plazo de prescripción del derecho a que se refiere el párrafo a) del artículo 66 de esta Ley se interrumpe:

a) Por cualquier acción de la Administración tributaria, realizada con conocimiento formal del obligado tributario, conducente al reconocimiento, regularización, comprobación, inspección, aseguramiento y liquidación de todos o parte de los elementos de la obligación tributaria que proceda, aunque la acción se dirija inicialmente a una obligación tributaria distinta como consecuencia de la incorrecta declaración del obligado tributario.

b) Por la interposición de reclamaciones o recursos de cualquier clase, por las actuaciones realizadas con conocimiento formal del obligado tributario en el curso de dichas reclamaciones o recursos, por la remisión del tanto de culpa a la jurisdicción penal o por la presentación de denuncia ante el Ministerio Fiscal, así como por la recepción de la comunicación de un órgano jurisdiccional en la que se ordene la paralización del procedimiento administrativo en curso.

c) Por cualquier actuación fehaciente del obligado tributario conducente a la liquidación o autoliquidación de la deuda tributaria.
```

### interrupcion_del_derecho_b_art_68_2 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1378–1384

```text
2\. El plazo de prescripción del derecho a que se refiere el párrafo b) del artículo 66 de esta ley se interrumpe:

a) Por cualquier acción de la Administración tributaria, realizada con conocimiento formal del obligado tributario, dirigida de forma efectiva a la recaudación de la deuda tributaria.

b) Por la interposición de reclamaciones o recursos de cualquier clase, por las actuaciones realizadas con conocimiento formal del obligado en el curso de dichas reclamaciones o recursos, por la declaración del concurso del deudor o por el ejercicio de acciones civiles o penales dirigidas al cobro de la deuda tributaria, así como por la recepción de la comunicación de un órgano jurisdiccional en la que se ordene la paralización del procedimiento administrativo en curso.

c) Por cualquier actuación fehaciente del obligado tributario conducente al pago o extinción de la deuda tributaria.
```

### interrupcion_del_derecho_c_art_68_3 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1386–1390

```text
3\. El plazo de prescripción del derecho al que se refiere el párrafo c) del artículo 66 de esta ley se interrumpe:

a) Por cualquier actuación fehaciente del obligado tributario que pretenda la devolución, el reembolso o la rectificación de su autoliquidación.

b) Por la interposición, tramitación o resolución de reclamaciones o recursos de cualquier clase.
```

### interrupcion_del_derecho_d_art_68_4 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1392–1398

```text
4\. El plazo de prescripción del derecho al que se refiere el párrafo d) del artículo 66 de esta ley se interrumpe:

a) Por cualquier acción de la Administración tributaria dirigida a efectuar la devolución o el reembolso.

b) Por cualquier actuación fehaciente del obligado tributario por la que exija el pago de la devolución o el reembolso.

c) Por la interposición, tramitación o resolución de reclamaciones o recursos de cualquier clase.
```

### asistencia_mutua_art_68_5 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` línea 1400

```text
5\. Las actuaciones a las que se refieren los apartados anteriores y las de naturaleza análoga producirán los efectos interruptivos de la prescripción cuando se realicen en otro Estado en el marco de la asistencia mutua, aun cuando dichos actos no produzcan efectos interruptivos semejantes en el Estado en el que materialmente se realicen.
```

### reinicio_del_computo_art_68_6 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` línea 1402

```text
6\. Producida la interrupción, se iniciará de nuevo el cómputo del plazo de prescripción, salvo lo establecido en el apartado siguiente.
```

### reinicio_con_resolucion_firme_art_68_7 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1404–1408

```text
7\. Cuando el plazo de prescripción se hubiera interrumpido por la interposición del recurso ante la jurisdicción contencioso-administrativa, por el ejercicio de acciones civiles o penales, por la remisión del tanto de culpa a la jurisdicción competente o la presentación de denuncia ante el Ministerio Fiscal o por la recepción de una comunicación judicial de paralización del procedimiento, el cómputo del plazo de prescripción se iniciará de nuevo cuando la Administración tributaria reciba la notificación de la resolución firme que ponga fin al proceso judicial o que levante la paralización, o cuando se reciba la notificación del Ministerio Fiscal devolviendo el expediente.

Cuando el plazo de prescripción se hubiera interrumpido por la declaración de concurso del deudor, el cómputo se iniciará de nuevo cuando adquiera firmeza la resolución judicial de conclusión del concurso. Si se hubiere aprobado un convenio, el plazo de prescripción se iniciará de nuevo en el momento de su aprobación para las deudas tributarias no sometidas al mismo. Respecto de las deudas tributarias sometidas al convenio concursal, el cómputo del plazo de prescripción se iniciará de nuevo cuando aquéllas resulten exigibles al deudor.

Lo dispuesto en este apartado no será aplicable al plazo de prescripción del derecho de la Administración tributaria para exigir el pago cuando no se hubiera acordado la suspensión en vía contencioso-administrativa.
```

### extension_a_otros_obligados_art_68_8 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1410–1414

```text
8\. Interrumpido el plazo de prescripción para un obligado tributario, dicho efecto se extiende a todos los demás obligados, incluidos los responsables. No obstante, si la obligación es mancomunada y solo se reclama a uno de los obligados tributarios la parte que le corresponde, el plazo no se interrumpe para los demás.

Si existieran varias deudas liquidadas a cargo de un mismo obligado al pago, la interrupción de la prescripción solo afectará a la deuda a la que se refiera.

La suspensión del plazo de prescripción contenido en la letra b) del artículo 66 de esta Ley, por litigio, concurso u otras causas legales, respecto del deudor principal o de alguno de los responsables, causa el mismo efecto en relación con el resto de los sujetos solidariamente obligados al pago, ya sean otros responsables o el propio deudor principal, sin perjuicio de que puedan continuar frente a ellos las acciones de cobro que procedan.
```

### obligaciones_conexas_art_68_9 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1416–1418

```text
9\. La interrupción del plazo de prescripción del derecho a que se refiere la letra a) del artículo 66 de esta Ley relativa a una obligación tributaria determinará, asimismo, la interrupción del plazo de prescripción de los derechos a que se refieren las letras a) y c) del citado artículo relativas a las obligaciones tributarias conexas del propio obligado tributario cuando en éstas se produzca o haya de producirse una tributación distinta como consecuencia de la aplicación, ya sea por la Administración Tributaria o por los obligados tributarios, de los criterios o elementos en los que se fundamente la regularización de la obligación con la que estén relacionadas las obligaciones tributarias conexas.

A efectos de lo dispuesto en este apartado, se entenderá por obligaciones tributarias conexas aquellas en las que alguno de sus elementos resulten afectados o se determinen en función de los correspondientes a otra obligación o período distinto.
```

### derechos_que_prescriben_art_66 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1316–1324

```text
Prescribirán a los cuatro años los siguientes derechos:

a) El derecho de la Administración para determinar la deuda tributaria mediante la oportuna liquidación.

b) El derecho de la Administración para exigir el pago de las deudas tributarias liquidadas y autoliquidadas.

c) El derecho a solicitar las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.

d) El derecho a obtener las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.
```

### computo_de_los_plazos_art_67_1 — `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` líneas 1344–1356

```text
1\. El plazo de prescripción comenzará a contarse en los distintos casos a los que se refiere el artículo 66 de esta Ley conforme a las siguientes reglas:

En el caso a), desde el día siguiente a aquel en que finalice el plazo reglamentario para presentar la correspondiente declaración o autoliquidación.

En los tributos de cobro periódico por recibo, cuando para determinar la deuda tributaria mediante la oportuna liquidación no sea necesaria la presentación de declaración o autoliquidación, el plazo de prescripción comenzará el día de devengo del tributo.

En el caso b), desde el día siguiente a aquel en que finalice el plazo de pago en período voluntario, sin perjuicio de lo dispuesto en el apartado 2 de este artículo.

En el caso c), desde el día siguiente a aquel en que finalice el plazo para solicitar la correspondiente devolución derivada de la normativa de cada tributo o, en defecto de plazo, desde el día siguiente a aquel en que dicha devolución pudo solicitarse; desde el día siguiente a aquel en que se realizó el ingreso indebido o desde el día siguiente a la finalización del plazo para presentar la autoliquidación si el ingreso indebido se realizó dentro de dicho plazo; o desde el día siguiente a aquel en que adquiera firmeza la sentencia o resolución administrativa que declare total o parcialmente improcedente el acto impugnado.

En el supuesto de tributos que graven una misma operación y que sean incompatibles entre sí, el plazo de prescripción para solicitar la devolución del ingreso indebido del tributo improcedente comenzará a contarse desde la resolución del órgano específicamente previsto para dirimir cuál es el tributo procedente.

En el caso d), desde el día siguiente a aquel en que finalicen los plazos establecidos para efectuar las devoluciones derivadas de la normativa de cada tributo o desde el día siguiente a la fecha de notificación del acuerdo donde se reconozca el derecho a percibir la devolución o el reembolso del coste de las garantías.
```

## 1. La lista de actos interruptivos de cada derecho, deducida letra a letra

Los apartados 1 a 4 del art. 68 abren cada uno con la misma fórmula —«El plazo de prescripción del
derecho a que se refiere el párrafo …) del artículo 66 … se interrumpe:»— y cierran con una
enumeración cerrada de letras. Para el *scope* eso significa dos cosas: la clase del acto decide si
entra en la lista del derecho computado (`applicable_acts`) y el número de actos de esa lista es
`interruptive_acts_count`. La tabla siguiente es la deducción de las 14 clases congeladas contra las 4
listas; la cita es la que manda cuando una clase aparece en dos derechos.

| Clase de `LgtInterruptiveActKind` | a) determinar | b) exigir el pago | c) solicitar devoluciones | d) obtener devoluciones |
| :--- | :--- | :--- | :--- | :--- |
| `AdministrationAssessmentAction` | 68.1.a | — | — | — |
| `ClaimOrAppealFiled` | 68.1.b | 68.2.b | 68.3.b | 68.4.c |
| `ActDuringClaimOrAppeal` | 68.1.b | 68.2.b | 68.3.b | 68.4.c |
| `CriminalReferralOrProsecutorComplaint` | 68.1.b | — | — | — |
| `JudicialStayOrder` | 68.1.b | 68.2.b | — | — |
| `TaxpayerAssessmentAction` | 68.1.c | — | — | — |
| `AdministrationCollectionAction` | — | 68.2.a | — | — |
| `TaxpayerPaymentAction` | — | 68.2.c | — | — |
| `InsolvencyDeclaration` | — | 68.2.b | — | — |
| `CivilOrCriminalCollectionAction` | — | 68.2.b | — | — |
| `TaxpayerRefundRequest` | — | — | 68.3.a | 68.4.b |
| `AdministrationRefundAction` | — | — | — | 68.4.a |
| `TaxpayerRectificationAction` | — | — | 68.3.a | — |
| `MutualAssistanceAct` | 68.5 | 68.5 | 68.5 | 68.5 |

Las celdas con guion no son una preferencia de modelado: son la lista cerrada del apartado que gobierna
ese derecho. El 68.1.a exige una acción «conducente al reconocimiento, regularización, comprobación,
inspección, aseguramiento y liquidación», que no es una acción de recaudación; el 68.2.a exige una
acción «dirigida de forma efectiva a la recaudación», que no es una acción de liquidación; el 68.3
solo admite actuaciones del obligado y reclamaciones o recursos, y el 68.4.a menciona únicamente la
acción de la Administración «dirigida a efectuar la devolución o el reembolso».

Recuentos que se deducen de la tabla, y que son el valor exacto de `interruptive_acts_count` cuando la
lista de entrada contiene las 14 clases:

| Derecho | Clases aplicables | Recuento |
| :--- | :--- | ---: |
| a) `DetermineTaxDebtByAssessment` | 6 | 6 |
| b) `EnforcePaymentOfLiquidatedDebt` | 7 | 7 |
| c) `RequestRefunds` | 4 | 4 |
| d) `ObtainRefunds` | 4 | 4 |

Dos celdas quedan **deliberadamente sin probar** porque el texto no las cierra y un test que las
afirmara sería una invención del Oracle, no una lectura del BOE (se escalan como dudas del cierre):
`TaxpayerRectificationAction` en el derecho a) —el 68.1.c habla de «cualquier actuación fehaciente del
obligado tributario conducente a la liquidación o autoliquidación», y una rectificación de la
autoliquidación puede leerse dentro o fuera— y el reparto de `MutualAssistanceAct` entre derechos, que
el 68.5 resuelve por la naturaleza del acto y no por su clase.

## 2. Derecho a) — art. 68.1: seis clases y el día siguiente al último acto

El 68.6 no dice cuál es el día del nuevo cómputo, pero la propia LGT sí lo dice en el art. 67.1: el
plazo de prescripción de los cuatro derechos «comenzará a contarse» en cada caso «desde el día
siguiente a aquel en que…». Ese es el *dies a quo* que la norma escribe para este mismo plazo, así que
el cómputo que el 68.6 reinicia empieza el **día siguiente al acto interruptivo**; concurren el art.
5.1 del Código Civil («quedará éste excluido del cómputo, el cual deberá empezar en el día siguiente»),
el ADR 003 §2.1 y la decisión 2 del ADR 018 §14. El cálculo a mano de cada fecha de este apartado, con
los fines de mes como fronteras de la aritmética de días:

| Acto más reciente aplicable | Día siguiente (reinicio esperado) | Por qué es frontera |
| :--- | :--- | :--- |
| `2026-01-31` | `2026-02-01` | fin de mes de 31 días: el día siguiente cambia de mes |
| `2026-02-28` | `2026-03-01` | último día de febrero de un año no bisiesto |
| `2026-03-31` | `2026-04-01` | fin de trimestre |
| `2026-04-30` | `2026-05-01` | fin de mes de 30 días |

El primer escenario es el acto aislado del 68.1.a. El segundo prueba que el recuento cuenta actos y no
fechas ni clases distintas: dos acciones de la Administración en dos fechas son dos actos, y el cómputo
se reinicia desde el más reciente. El tercero es el filtro: una acción de recaudación posterior (68.2.a,
derecho b)) no interrumpe el derecho a liquidar, así que no entra en el recuento ni desplaza la fecha de
reinicio. El cuarto ejercita la lista completa del 68.1 (las seis clases, incluidas las dos del 68.7) y
solo afirma el recuento y el hecho de la interrupción, porque el día del reinicio de esas dos lo decide
el 68.7 y se prueba en el §6.

```catala
#[test]
declaration scope Test_W6LGT07_Right_A_Administration_Assessment_Action_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_A_Administration_Assessment_Action_Interrupts:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Right_A_Two_Assessment_Actions_Count_Two_Acts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_A_Two_Assessment_Actions_Count_Two_Acts:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-03-31|
      -- act_kind: AdministrationAssessmentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 2
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-04-01|
  assertion result.restart_waits_for_firm_resolution = false

#[test]
declaration scope Test_W6LGT07_Right_A_Excludes_Administration_Collection_Action:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_A_Excludes_Administration_Collection_Action:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: AdministrationCollectionAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Right_A_Whole_Article_68_1_List:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_A_Whole_Article_68_1_List:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-10|
      -- act_kind: AdministrationAssessmentAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-20|
      -- act_kind: ClaimOrAppealFiled
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-25|
      -- act_kind: ActDuringClaimOrAppeal
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-28|
      -- act_kind: CriminalReferralOrProsecutorComplaint
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-10|
      -- act_kind: JudicialStayOrder
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: TaxpayerAssessmentAction
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-09-30|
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
  assertion result.interruptive_acts_count = 6
  assertion result.interruption_occurred = true
```

## 3. Derecho b) — art. 68.2: siete clases, la recaudación y el pago

El 68.2.a pide una acción «dirigida de forma efectiva a la recaudación»: es la única acción de la
Administración que interrumpe el derecho a exigir el pago, y por eso una acción de comprobación y
liquidación posterior no la desplaza. El 68.2.c pide una actuación del obligado «conducente al pago o
extinción»: el pago interrumpe el derecho a exigirlo, que es la lectura literal de la letra (el 68.6
reinicia el cómputo, no extingue el derecho).

| Escenario | Actos aplicables | Recuento | Reinicio |
| :--- | :--- | ---: | :--- |
| acto aislado del 68.2.a | `AdministrationCollectionAction` @2026-01-31 | 1 | `2026-02-01` |
| pago en fin de año | `TaxpayerPaymentAction` @2025-12-31 | 1 | `2026-01-01` |
| acción de liquidación posterior | `AdministrationCollectionAction` @2026-01-31 | 1 | `2026-02-01` |
| lista completa del 68.2 | siete clases | 7 | las del 68.7 lo difieren |

El fin de año `2025-12-31` es la frontera del cálculo: el día siguiente es `2026-01-01`, y un módulo que
devolviera el mismo día fallaría en este escenario y no en los de fin de mes.

```catala
#[test]
declaration scope Test_W6LGT07_Right_B_Administration_Collection_Action_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_B_Administration_Collection_Action_Interrupts:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationCollectionAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Right_B_Taxpayer_Payment_Action_Year_End:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_B_Taxpayer_Payment_Action_Year_End:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2025-12-31|
      -- act_kind: TaxpayerPaymentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-01-01|
  assertion result.restart_waits_for_firm_resolution = false

#[test]
declaration scope Test_W6LGT07_Right_B_Excludes_Administration_Assessment_Action:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_B_Excludes_Administration_Assessment_Action:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationCollectionAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-04-30|
      -- act_kind: AdministrationAssessmentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Right_B_Whole_Article_68_2_List:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_B_Whole_Article_68_2_List:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-10|
      -- act_kind: AdministrationCollectionAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-20|
      -- act_kind: ClaimOrAppealFiled
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-25|
      -- act_kind: ActDuringClaimOrAppeal
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-28|
      -- act_kind: InsolvencyDeclaration
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-10|
      -- act_kind: CivilOrCriminalCollectionAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-20|
      -- act_kind: JudicialStayOrder
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: TaxpayerPaymentAction
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 7
  assertion result.interruption_occurred = true
```

## 4. Derecho c) — art. 68.3: la actuación del obligado y las reclamaciones

El 68.3 solo enumera dos letras: la actuación fehaciente del obligado que «pretenda la devolución, el
reembolso o la rectificación de su autoliquidación» y las reclamaciones o recursos. La
`AdministrationRefundAction` del 68.4.a no está en la lista y por eso el tercer escenario la deja fuera
del recuento y de la fecha, aunque sea posterior.

| Escenario | Actos aplicables | Recuento | Reinicio |
| :--- | :--- | ---: | :--- |
| solicitud del obligado | `TaxpayerRefundRequest` @2026-03-31 | 1 | `2026-04-01` |
| rectificación de la autoliquidación | `TaxpayerRectificationAction` @2026-04-30 | 1 | `2026-05-01` |
| acción de devolución de la Administración (posterior) | `TaxpayerRefundRequest` @2026-01-31 | 1 | `2026-02-01` |
| lista completa del 68.3 | cuatro clases | 4 | las reclamaciones lo difieren |

```catala
#[test]
declaration scope Test_W6LGT07_Right_C_Taxpayer_Refund_Request_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_C_Taxpayer_Refund_Request_Interrupts:
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-03-31|
      -- act_kind: TaxpayerRefundRequest
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-04-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Right_C_Taxpayer_Rectification_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_C_Taxpayer_Rectification_Interrupts:
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-04-30|
      -- act_kind: TaxpayerRectificationAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-05-01|
  assertion result.restart_waits_for_firm_resolution = false

#[test]
declaration scope Test_W6LGT07_Right_C_Excludes_Administration_Refund_Action:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_C_Excludes_Administration_Refund_Action:
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: TaxpayerRefundRequest
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: AdministrationRefundAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Right_C_Whole_Article_68_3_List:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_C_Whole_Article_68_3_List:
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-10|
      -- act_kind: TaxpayerRefundRequest
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-20|
      -- act_kind: TaxpayerRectificationAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-25|
      -- act_kind: ClaimOrAppealFiled
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-28|
      -- act_kind: ActDuringClaimOrAppeal
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-09-30|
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
  assertion result.interruptive_acts_count = 4
  assertion result.interruption_occurred = true
```

## 5. Derecho d) — art. 68.4: la devolución que la Administración debe y el obligado exige

El 68.4.a es la única acción de la Administración que interrumpe el derecho a **obtener** la devolución:
la manda «dirigida a efectuar la devolución o el reembolso». El 68.4.b es la actuación del obligado que
**exige** el pago de la devolución o el reembolso, que la enumeración congelada sirve con la misma clase
`TaxpayerRefundRequest` que el 68.3.a. La `TaxpayerPaymentAction` del 68.2.c es el pago de la deuda, no
la exigencia de la devolución, y queda fuera del recuento del tercer escenario.

| Escenario | Actos aplicables | Recuento | Reinicio |
| :--- | :--- | ---: | :--- |
| acción de devolución | `AdministrationRefundAction` @2026-06-30 | 1 | `2026-07-01` |
| exigencia del obligado | `TaxpayerRefundRequest` @2026-02-28 | 1 | `2026-03-01` |
| pago de la deuda (posterior) | `AdministrationRefundAction` @2026-01-31 | 1 | `2026-02-01` |
| lista completa del 68.4 | cuatro clases | 4 | las reclamaciones lo difieren |

```catala
#[test]
declaration scope Test_W6LGT07_Right_D_Administration_Refund_Action_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_D_Administration_Refund_Action_Interrupts:
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-06-30|
      -- act_kind: AdministrationRefundAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Right_D_Taxpayer_Refund_Demand_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_D_Taxpayer_Refund_Demand_Interrupts:
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: TaxpayerRefundRequest
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-03-01|
  assertion result.restart_waits_for_firm_resolution = false

#[test]
declaration scope Test_W6LGT07_Right_D_Excludes_Taxpayer_Payment_Action:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_D_Excludes_Taxpayer_Payment_Action:
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationRefundAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: TaxpayerPaymentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Right_D_Whole_Article_68_4_List:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Right_D_Whole_Article_68_4_List:
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-10|
      -- act_kind: AdministrationRefundAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-20|
      -- act_kind: TaxpayerRefundRequest
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-25|
      -- act_kind: ClaimOrAppealFiled
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-28|
      -- act_kind: ActDuringClaimOrAppeal
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-09-30|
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
  assertion result.interruptive_acts_count = 4
  assertion result.interruption_occurred = true
```

## 6. Arts. 68.6 y 68.7: el reinicio se espera cuando el acto es judicial o concursal

El 68.6 manda reiniciar el cómputo «producida la interrupción», y el 68.7 le pone cinco excepciones: el
recurso ante la jurisdicción contencioso-administrativa, el ejercicio de acciones civiles o penales, la
remisión del tanto de culpa, la denuncia ante el Ministerio Fiscal y la comunicación judicial de
paralización —todas con el reinicio en la notificación de la resolución firme— y, en el párrafo segundo,
la declaración de concurso, con el reinicio en la firmeza de la conclusión. El cálculo a mano de cada
fecha es el mismo del §2: el día siguiente al hecho del que depende el reinicio (ADR 003 §2.1, aplicado
aquí a la fecha de la notificación que el 68.7 convierte en disparadera del cómputo).

| Acto interruptivo | Derecho | Suspensión acordada | Fecha del hecho del 68.7 | `restart_waits_for_firm_resolution` | Reinicio esperado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CriminalReferralOrProsecutorComplaint` @2026-02-28 | a) | `false` | resolución firme `2026-05-31` | `true` | `2026-06-01` |
| `JudicialStayOrder` @2024-01-31 | a) | `false` | resolución firme `2024-02-29` | `true` | `2024-03-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | b) | `true` | resolución firme `2026-06-30` | `true` | `2026-07-01` |
| `InsolvencyDeclaration` @2026-01-31 | b) | `true` | conclusión del concurso `2026-03-31` | `true` | `2026-04-01` |
| `AdministrationAssessmentAction` @2026-01-31 | a) | `false` | resolución firme `2026-05-31` | `false` | `2026-02-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | b) | `false` | resolución firme `2026-06-30` (señuelo) | `false` | `2026-05-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | b) | `true` | resolución firme `2026-09-30` | `true` | `2026-10-01` |
| `InsolvencyDeclaration` @2026-01-31 | b) | `false` | conclusión del concurso `2026-03-31` (señuelo) | `false` | `2026-02-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | a) | `false` | resolución firme `2026-09-30` | `true` | `2026-10-01` |

El último escenario es el que prueba la excepción del 68.7 como excepción y no como regla: la fecha de
resolución firme está presente, pero el acto que interrumpió no es ninguno de los cinco del apartado,
así que el cómputo no la espera. Un módulo que usara la resolución firme siempre devolvería
`2026-06-01` y fallaría aquí. En todos los escenarios se define también la **otra** fecha `optional`
con un valor distinto y posterior al acto, para que un cruce de campos se delate sin que el caso sea
imposible en la realidad: en el del concurso la resolución firme es `2026-09-30`; en los judiciales la
conclusión del concurso es `2026-11-30`, `2024-06-30` o `2026-09-30` según el caso. Las dos fechas del
68.7 no pueden ser anteriores al acto que interrumpen —una resolución firme no se notifica antes de que
empiece el proceso que la produce—, y por eso el escenario del 29 de febrero bisiesto lleva el acto a
`2024-01-31` y el inicio del cómputo a `2023-12-31`: la frontera que prueba es la de la aritmética, no
una combinación cronológicamente imposible.

El **párrafo tercero** del 68.7 se modela con el booleano positivo
`administrative_court_suspension_agreed` que el ADR 029 §2.2 recongeló: «Lo dispuesto en este apartado
no será aplicable al plazo de prescripción del derecho de la Administración tributaria para exigir el
pago cuando no se hubiera acordado la suspensión en vía contencioso-administrativa». El derecho b) es
justo el de exigir el pago, así que sin suspensión acordada el apartado 7 no lo difiere y el reinicio
es el día siguiente al acto (art. 68.6); con suspensión, sí lo difiere. Para el derecho a) el booleano
es irrelevante y el diferimiento rige siempre. Los dos escenarios del derecho b) que ya existían en
este fichero fijan la suspensión en `true` para conservar su lectura diferida, y los cuatro casos
nuevos —dos del derecho b) con y sin suspensión, uno del concurso sin suspensión y el control cruzado
del derecho a) con la misma terna— prueban la exclusión sin mirar el módulo.

```catala
#[test]
declaration scope Test_W6LGT07_Restart_Waits_Criminal_Referral_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Waits_Criminal_Referral_Firm_Resolution:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: CriminalReferralOrProsecutorComplaint
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-05-31|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-11-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-06-01|

#[test]
declaration scope Test_W6LGT07_Restart_Waits_Judicial_Stay_Leap_Day_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Waits_Judicial_Stay_Leap_Day_Resolution:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2024-01-31|
      -- act_kind: JudicialStayOrder
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2024-02-29|
  definition result.insolvency_conclusion_firm_date equals Present content |2024-06-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2024-03-01|

#[test]
declaration scope Test_W6LGT07_Restart_Waits_Civil_Criminal_Collection_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Waits_Civil_Criminal_Collection_Firm_Resolution:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-04-30|
      -- act_kind: CivilOrCriminalCollectionAction
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-09-30|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|

#[test]
declaration scope Test_W6LGT07_Restart_Waits_Insolvency_Conclusion_Firmness:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Waits_Insolvency_Conclusion_Firmness:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: InsolvencyDeclaration
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-09-30|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-03-31|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-04-01|

#[test]
declaration scope Test_W6LGT07_Restart_Does_Not_Wait_For_Assessment_Action:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Does_Not_Wait_For_Assessment_Action:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
  ]
  definition result.firm_resolution_notice_date equals Present content |2026-05-31|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-09-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_W6LGT07_Restart_Right_B_No_Suspension_Does_Not_Wait:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Right_B_No_Suspension_Does_Not_Wait:
  # Art. 68.7, párrafo tercero: sin suspensión acordada, el apartado no se aplica al plazo para
  # exigir el pago. Derecho b), acciones civiles o penales del 2026-04-30 y dos fechas del 68.7 que
  # el llamador entrega como señuelos: el reinicio es el día siguiente al acto, 2026-05-01, y no
  # espera resolución firme (ADR 029 §2.2 y §2.7).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-04-30|
      -- act_kind: CivilOrCriminalCollectionAction
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-05-01|
```

```catala
#[test]
declaration scope Test_W6LGT07_Restart_Right_B_With_Suspension_Waits:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Right_B_With_Suspension_Waits:
  # Art. 68.7, párrafo tercero: con la suspensión acordada el apartado sí rige para el derecho b).
  # Acciones civiles o penales del 2026-04-30 y resolución firme del 2026-09-30: el reinicio es el
  # día siguiente, 2026-10-01 (ADR 029 §2.1, §2.2 y §2.7).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-04-30|
      -- act_kind: CivilOrCriminalCollectionAction
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
```

```catala
#[test]
declaration scope Test_W6LGT07_Restart_Right_B_Insolvency_No_Suspension_Does_Not_Wait:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Right_B_Insolvency_No_Suspension_Does_Not_Wait:
  # Art. 68.7, párrafo tercero: el concurso tampoco difiere el plazo del derecho b) si no se acordó
  # la suspensión. Declaración del concurso del 2026-01-31 con la firmeza de la conclusión del
  # 2026-03-31 como señuelo: el reinicio es 2026-02-01 (ADR 029 §2.2 y §2.7).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: InsolvencyDeclaration
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
```

```catala
#[test]
declaration scope Test_W6LGT07_Restart_Right_A_No_Suspension_Always_Waits:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Right_A_No_Suspension_Always_Waits:
  # Art. 68.7, párrafo tercero, control cruzado: la exclusión solo alcanza al plazo para exigir el
  # pago. Con el derecho a) y la misma terna de fechas, el diferimiento rige aunque la suspensión no
  # se haya acordado: reinicio 2026-10-01 (ADR 029 §2.2 y §2.7).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-04-30|
      -- act_kind: CriminalReferralOrProsecutorComplaint
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
```

## 7. Art. 68.8: la extensión a los demás obligados y su excepción

El apartado da una regla y una excepción: «Interrumpido el plazo … dicho efecto se extiende a todos los
demás obligados, incluidos los responsables. **No obstante**, si la obligación es **mancomunada y** solo
se reclama a uno de los obligados tributarios **la parte que le corresponde**, el plazo no se interrumpe
para los demás». La excepción es una conjunción de dos hechos: obligación mancomunada y reclamación
limitada a la cuota. Por eso se prueba la matriz completa y la celda que distingue una conjunción de una
disyunción es la tercera: con obligación **solidaria** y reclamación parcial la interrupción **sí** se
extiende, porque falta el primero de los dos hechos.

| `obligation_is_joint_shared` | `claim_limited_to_one_obligor` | ¿Excepción del 68.8? | `interruption_extends_to_other_obligors` |
| :--- | :--- | :--- | :--- |
| `true` | `true` | sí: los dos hechos concurren | `false` |
| `true` | `false` | no: se reclama la totalidad | `true` |
| `false` | `true` | no: la obligación no es mancomunada | `true` |
| `false` | `false` | no | `true` |

Los cuatro escenarios interrumpen con el mismo acto (`AdministrationAssessmentAction` @2026-01-31,
derecho a), reinicio `2026-02-01`): solo cambian los dos booleanos, así que un módulo que cableara la
excepción como una negación suelta de `claim_limited_to_one_obligor` aprobaría el primero y el segundo y
fallaría el tercero.

```catala
#[test]
declaration scope Test_W6LGT07_Extension_Joint_Shared_And_Limited_To_One_Obligor:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Extension_Joint_Shared_And_Limited_To_One_Obligor:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = false
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Extension_Joint_Shared_Claimed_In_Full:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Extension_Joint_Shared_Claimed_In_Full:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Extension_Several_Obligors_Single_Share_Claimed:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Extension_Several_Obligors_Single_Share_Claimed:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
  ]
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.prescription_restart_date = Present content |2026-02-01|

#[test]
declaration scope Test_W6LGT07_Extension_Solidary_Obligation_Claimed_In_Full:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Extension_Solidary_Obligation_Claimed_In_Full:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
```

## 8. Art. 68.9: las obligaciones conexas solo cuelgan del derecho a) del art. 66

El apartado tiene una única puerta de entrada y una única puerta de salida: parte de «la interrupción
del plazo de prescripción del derecho a que se refiere **la letra a)** del artículo 66» y alcanza «los
derechos a que se refieren **las letras a) y c)** del citado artículo relativas a las obligaciones
tributarias conexas … cuando en éstas se produzca o haya de producirse una tributación distinta». De ahí
salen las dos condiciones del booleano congelado: el derecho computado tiene que ser el a) y el hecho de
la tributación distinta tiene que constar. La lista de los cinco escenarios aisla una condición cada
vez.

| Derecho computado | Interrupción | `connected_obligations_with_different_taxation` | `interruption_extends_to_connected_obligations` |
| :--- | :--- | :--- | :--- |
| a) `DetermineTaxDebtByAssessment` | sí | `true` | `true` |
| a) `DetermineTaxDebtByAssessment` | sí | `false` | `false` |
| b) `EnforcePaymentOfLiquidatedDebt` | sí | `true` | `false` |
| c) `RequestRefunds` | sí | `true` | `false` |
| d) `ObtainRefunds` | sí | `true` | `false` |

El derecho c) es el caso fino del apartado: es **destino** de la extensión («las letras a) y c) … de las
obligaciones conexas»), pero no **origen**, porque el precepto solo arranca de la letra a). Por eso el
cuarto escenario no extiende.

```catala
#[test]
declaration scope Test_W6LGT07_Connected_Obligations_Extend_From_Right_A:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Connected_Obligations_Extend_From_Right_A:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
  ]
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
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = true

#[test]
declaration scope Test_W6LGT07_Connected_Obligations_Need_Different_Taxation:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Connected_Obligations_Need_Different_Taxation:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationAssessmentAction
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Connected_Obligations_Do_Not_Extend_From_Right_B:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Connected_Obligations_Do_Not_Extend_From_Right_B:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationCollectionAction
    }
  ]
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
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Connected_Obligations_Do_Not_Extend_From_Right_C:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Connected_Obligations_Do_Not_Extend_From_Right_C:
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: TaxpayerRefundRequest
    }
  ]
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
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = false

#[test]
declaration scope Test_W6LGT07_Connected_Obligations_Do_Not_Extend_From_Right_D:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Connected_Obligations_Do_Not_Extend_From_Right_D:
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: AdministrationRefundAction
    }
  ]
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
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = false
```

## 9. Art. 68.5: la actuación realizada en otro Estado en el marco de la asistencia mutua

El apartado no añade un derecho ni una fecha: da efecto interruptivo a las actuaciones de los apartados
anteriores —y a las de naturaleza análoga— «cuando se realicen en otro Estado en el marco de la
asistencia mutua, aun cuando dichos actos no produzcan efectos interruptivos semejantes en el Estado en
el que materialmente se realicen». La consecuencia es que un acto de esta clase **interrumpe**, y por eso
el escenario lo prueba aislado y en el derecho a): recuento 1, interrupción de `true` y reinicio el día
siguiente al acto. Lo que la clase congelada no dice es a qué letra del art. 66 es análoga la actuación
(el 68.5 la califica por su naturaleza, no por su clase), así que este fichero no prueba más que el
efecto interruptivo y lo deja anotado como duda del cierre.

```catala
#[test]
declaration scope Test_W6LGT07_Mutual_Assistance_Act_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Mutual_Assistance_Act_Interrupts:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: MutualAssistanceAct
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_waits_for_firm_resolution = false
```

## 10. La lista vacía: sin acto no hay interrupción, y no se inventa una

El art. 68 no interrumpe por el transcurso del tiempo ni por la existencia del procedimiento: cada letra
empieza con «se interrumpe … por». Sin ningún acto en la lista no hay interrupción, y el 68.6 —que solo
actúa «producida la interrupción»— no se dispara: la fecha de reinicio que el *scope* publica es la de
inicio del cómputo del art. 67, que es la única que el llamador ha entregado, sin desplazarla un día. Los
tres booleanos de extensión caen a `false`: el 68.8 extiende «dicho efecto» y el 68.9 extiende «la
interrupción», y aquí no hay ninguno de los dos.

```catala
#[test]
declaration scope Test_W6LGT07_Empty_List_Does_Not_Interrupt:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Empty_List_Does_Not_Interrupt:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Present content |2026-05-31|
  definition result.insolvency_conclusion_firm_date equals Present content |2026-09-30|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals true
  definition result.claim_limited_to_one_obligor equals true
  definition result.connected_obligations_with_different_taxation equals true
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 0
  assertion result.interruption_occurred = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoInterruption
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = false
  assertion result.interruption_extends_to_connected_obligations = false
```

## 11. Las reclamaciones y recursos interrumpen los cuatro derechos

El 68.1.b, el 68.2.b, el 68.3.b y el 68.4.c abren la interrupción por «la interposición de reclamaciones
o recursos de cualquier clase» (y el 68.3.b y el 68.4.c añaden la «tramitación o resolución»). Es la
única clase que aparece en las cuatro listas, así que los cuatro escenarios la prueban aislada y afirman
el recuento y el hecho de la interrupción. No se afirma el día del reinicio ni
`restart_waits_for_firm_resolution`: el 68.7 difiere el cómputo cuando la interrupción viene del «recurso
ante la jurisdicción contencioso-administrativa», y la clase congelada no distingue el recurso
administrativo del judicial, así que fijar aquí una fecha sería decidir por el módulo algo que el
enumerado no permite decidir (duda del cierre).

```catala
#[test]
declaration scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_A:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_A:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: ClaimOrAppealFiled
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true

#[test]
declaration scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_B:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_B:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: ClaimOrAppealFiled
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true

#[test]
declaration scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_C:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_C:
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: ClaimOrAppealFiled
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true

#[test]
declaration scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_D:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Claim_Or_Appeal_Interrupts_Right_D:
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-31|
      -- act_kind: ClaimOrAppealFiled
    }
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
```

## 12. Umbrales, fronteras y clases de borde del ticket

El ticket no declara ningún umbral (`boundary_thresholds: []`) y el módulo no recibe importes: no hay
`$u-0.01`, `$u` ni `$u+0.01` que probar, ni escala, ni cuota íntegra, ni cadena de `label`/`exception`
que el texto haga prevalecer —el 68.8 y el 68.9 se resuelven con los booleanos de sus hechos, que se
prueban en los §7 y §8, y el 68.7 con las dos fechas `optional` del §6. La «cuota íntegra» del BOE no
existe en este artículo.

Las dos clases de borde declaradas sí tienen evidencia, y toda dentro de bloques de código `catala`:

- `empty_and_singleton_list`: la lista vacía del §10 (`interruptive_acts equals []`) y las listas de un
  solo elemento de los §2 a §6 y de los §8, §9 y §11 (una sola entrada de `LgtInterruptiveAct`, con `--`
  y sin separador `;`). Los dos extremos del recorrido quedan cubiertos: cero actos y un acto.
- `boundary_dates`: los fines de mes `2026-01-31` (§2, §3, §6), `2026-02-28` (§3, §5, §6), `2026-03-31`
  (§2, §4, §6), `2026-04-30` (§3, §6), `2026-06-30` (§5, §6), `2026-09-30` (§6), el fin de año
  `2025-12-31` (§3) y el 29 de febrero bisiesto `2024-02-29` (§6, como fecha de la resolución firme).
  Cada uno se afirma por el día siguiente que produce, que es el punto exacto donde un cómputo de plazos
  se rompe (ADR 003, divergencia D-2): un 31 de enero da 1 de febrero y un 29 de febrero da 1 de marzo,
  no el 28 de febrero.

| Fecha de frontera | Día siguiente que se afirma | Escenario |
| :--- | :--- | :--- |
| `2026-01-31` | `2026-02-01` | §2 acto aislado, §3, §4, §5, §6 |
| `2026-02-28` | `2026-03-01` | §5 exigencia del obligado |
| `2026-03-31` | `2026-04-01` | §4 solicitud del obligado |
| `2026-04-30` | `2026-05-01` | §4 rectificación |
| `2026-06-30` | `2026-07-01` | §5 acción de devolución |
| `2026-09-30` | `2026-10-01` | §6 resolución firme con suspensión (derecho b) y control del a) |
| `2025-12-31` | `2026-01-01` | §3 pago del obligado |
| `2024-02-29` | `2024-03-01` | §6 resolución firme en año bisiesto |

## 13. Lo que este fichero no prueba, y por qué

- **El art. 68.8, párrafo segundo** («si existieran varias deudas liquidadas a cargo de un mismo obligado
  al pago, la interrupción … solo afectará a la deuda a la que se refiera»): la interfaz congelada no
  recibe la deuda ni un identificador de deuda, así que no hay entrada sobre la que probarlo.
- **El art. 68.8, párrafo tercero** (la suspensión por litigio, concurso u otras causas legales se
  comunica a los demás sujetos solidariamente obligados): habla de la **suspensión** del plazo de la
  letra b), no de su interrupción, y no tiene campo en el `scope`.
- **El art. 68.7, párrafo segundo, segunda y tercera frases** (el convenio aprobado y las deudas
  sometidas a él, con el reinicio cuando resulten exigibles): desde el ADR 043 §2 sí están en la
  interfaz —`convenio_approval_date`, `debt_subject_to_convenio` y `convenio_debt_exigible_date`— y
  sus casos están en el §14. Lo que el fichero no prueba es qué fecha de aprobación o de exigibilidad
  es la correcta cuando el juez y el registro dan fechas distintas: se toma la que acredita el
  expediente.
- **El art. 68.7, párrafo tercero**: se modela desde el ADR 029 §2.2 con el booleano positivo
  `administrative_court_suspension_agreed`, no con una deducción del tipo de acto; sus cuatro casos
  están en el §6. Lo que este fichero no prueba es la composición del plazo final, que no se hace en
  este ticket (ADR 018 §14, decisión 5).
- **La fecha final de prescripción** (cuatro años desde el reinicio): el fragmento publica el reinicio y
  el plazo por separado; la composición es del cierre de la oleada (ADR 018 §14, decisión 5).
- **La nota «Téngase en cuenta» de la Ley 34/2015** (disposición transitoria única.3): regula el tránsito
  a la redacción vigente y no añade acto, fecha ni cifra (ADR 018 §15).

## 14. El reinicio diferido, el orden de los actos y el plazo vencido (ADR 043 §1 y §2)

Estos diez escenarios prueban lo que la revisión `#pullrequestreview-6355466491` exigió y lo que una
fecha no opcional no podía expresar. Los valores están calculados a mano desde el texto fijado:

- **Art. 68.7, párrafo primero, segundo hito.** «… o cuando se reciba la notificación del Ministerio
  Fiscal devolviendo el expediente»: fecha propia, distinta de la resolución firme, que además puede
  llegar antes o después.
- **Art. 68.7, párrafo segundo, segunda frase.** La aprobación del convenio reinicia para las deudas
  **no** sometidas al mismo: el reinicio es el día siguiente a la aprobación, no la firmeza de la
  conclusión.
- **Art. 68.7, párrafo segundo, tercera frase.** Para las deudas sometidas al convenio, el reinicio
  es el día en que resultan exigibles: ni la aprobación ni la conclusión sirven.
- **Art. 68.6 con `List.last_element`.** El reinicio se cuenta desde el acto más reciente; si el
  último de la lista no lo es, no hay fecha y el estado es `NoChronologicalOrder`.
- **Art. 66 con el art. 68.** El acto posterior al vencimiento no interrumpe; el del mismo día del
  vencimiento sí.
- **Varios ejercicios.** Dos interrupciones separadas por tres años: manda la más reciente.

```catala
#[test]
declaration scope Test_W6LGT07_Convenio_Approval_Restarts_For_Debt_Not_Subject:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Convenio_Approval_Restarts_For_Debt_Not_Subject:
  # 68.7.2.ª: concurso declarado el 30-04-2026, convenio aprobado el 30-11-2026 y deuda no sometida.
  # El reinicio es 01-12-2026. La firmeza de la conclusión (31-05-2027) no se usa.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2027-05-31|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Present content |2026-11-30|
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-12-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Convenio_Debt_Subject_Exigibility:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Convenio_Debt_Subject_Exigibility:
  # 68.7.3.ª: deuda sometida al convenio, exigible el 28-02-2027 → reinicio 01-03-2027. La aprobación
  # del convenio (30-11-2026) no se usa para esta deuda.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Present content |2026-11-30|
  definition result.debt_subject_to_convenio equals true
  definition result.convenio_debt_exigible_date equals Present content |2027-02-28|
  definition result.prescription_expiry_date equals Absent
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2027-03-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Convenio_Debt_Subject_Exigibility_Absent:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Convenio_Debt_Subject_Exigibility_Absent:
  # 68.7.3.ª con la exigibilidad sin acreditar: no hay fecha. La firmeza de la conclusión
  # (31-12-2026) no sustituye a la exigibilidad de una deuda sometida al convenio.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-06-30|
    -- act_kind: InsolvencyDeclaration }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Present content |2026-12-31|
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals true
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingConvenioDebtExigibility
```

```catala
#[test]
declaration scope Test_W6LGT07_Prosecutor_File_Return_Notice:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Prosecutor_File_Return_Notice:
  # 68.7.1.º, segundo hito: denuncia ante el Ministerio Fiscal el 31-05-2026 y expediente devuelto
  # el 31-08-2026 → reinicio 01-09-2026. La resolución firme (31-03-2027) no se usa.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-05-31|
    -- act_kind: CriminalReferralOrProsecutorComplaint }]
  definition result.firm_resolution_notice_date equals Present content |2027-03-31|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Present content |2026-08-31|
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Absent
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-09-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Prosecutor_File_Return_Absent_Awaits:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Prosecutor_File_Return_Absent_Awaits:
  # 68.7.1.º, segundo hito, sin la notificación del Ministerio Fiscal: no hay fecha y el estado dice
  # a qué se espera; no se cae al día siguiente al acto.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-02-28|
    -- act_kind: CriminalReferralOrProsecutorComplaint }]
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
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingProsecutorFileReturn
```

```catala
#[test]
declaration scope Test_W6LGT07_Unordered_Acts_Do_Not_Restart:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Unordered_Acts_Do_Not_Restart:
  # El último de la lista (31-05-2026) no es el más reciente (31-08-2026): el módulo no calcula
  # reinicio y lo publica. El recuento de actos no depende del orden.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-08-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-05-31|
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 2
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoChronologicalOrder
```

```catala
#[test]
declaration scope Test_W6LGT07_Ordered_Acts_Restart_From_Latest:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Ordered_Acts_Restart_From_Latest:
  # La misma lista en orden: 31-05-2026 y 31-08-2026, reinicio 01-09-2026.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-05-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-08-31|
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
  definition result.prescription_expiry_date equals Absent
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Present content |2026-09-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Expired_Prescription_Is_Not_Revived:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Expired_Prescription_Is_Not_Revived:
  # Vencimiento 31-07-2026 y acto 31-08-2026: el derecho estaba extinguido y no se revive.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-08-31|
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
  definition result.prescription_expiry_date equals Present content |2026-07-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = PrescriptionAlreadyExpired
```

```catala
#[test]
declaration scope Test_W6LGT07_Act_On_Expiry_Day_Interrupts:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Act_On_Expiry_Day_Interrupts:
  # Frontera: vencimiento 31-08-2026 y acto el mismo día → el plazo concluye al final del día, así
  # que interrumpe y el reinicio es 01-09-2026.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-08-31|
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
  definition result.prescription_expiry_date equals Present content |2026-08-31|
  assertion result.prescription_restart_date = Present content |2026-09-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Multi_Exercise_Interruptions:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Multi_Exercise_Interruptions:
  # Caso sintético de varios ejercicios: dos comprobaciones, una de 2023 y otra de 2026. Manda la
  # más reciente: recuento 2 y reinicio 01-02-2026.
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 2
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
```
