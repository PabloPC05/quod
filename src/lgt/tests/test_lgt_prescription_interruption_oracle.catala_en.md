> Using Lgt_prescription_interruption
> Using Lgt_prescription_periods

# Tests (Oracle) — W6-LGT-07 Interrupción de la prescripción: la lista de fechas de actos interruptivos y el reinicio del cómputo

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 68 completo (líneas 1368-1418) y artículo 66
(líneas 1316-1324).

La interfaz que se prueba es la `catala-metadata` recongelada tres veces: **ADR 043 §1 y §2** (fecha de
reinicio `optional`, orden comprobado, vencimiento del plazo y hitos del convenio y del Fiscal),
**ADR 044** (§1 el orden de la lista, §2 el hito de cada causa, §3 el vencimiento acreditado, §4 el
dominio del apartado 7 y §5 el recurso contencioso-administrativo con clase propia) y **ADR 054** (§1
la interrupción acreditada como hecho del efecto, §2 los tres valores del alcance y la excepción
mancomunada que no se indetermina): un único *scope*,
`LgtPrescriptionInterruption`, con trece entradas y ocho salidas. `prescription_restart_date` es
`optional of date` y se publica junto con `restart_state`, `acts_chronologically_ordered` y las cinco
fechas de hito del art. 68.7 (resolución firme, notificación del Ministerio Fiscal, firmeza de la
conclusión del concurso, aprobación del convenio y exigibilidad de la deuda sometida al convenio).
Todos los escenarios de este fichero se declaran con el prefijo `Test_W6LGT07_` y definen las **trece**
entradas, porque las ocho salidas dependen de ellas: dejar una sin definir deja la salida sin valor
y la aserción no comprobaría nada.

Lo que el ADR 044 cambió en este fichero, y por qué cada cosa se prueba como se prueba:

- **La lista se comprueba entera, por pares consecutivos** (ADR 044 §1). `acts_chronologically_ordered`
  es `true` solo si ningún acto es anterior al que le precede; que el último elemento sea el máximo no
  basta, y el módulo no reordena el expediente. Los escenarios del §14 y el primero del §15 lo prueban
  con listas en las que el desorden es el único hecho relevante.
- **El vencimiento es un hecho que se acredita** (ADR 044 §3). `prescription_expiry_date` `Absent` ya no
  significa «plazo vivo»: el Estado es `AwaitingExpiryAccreditation` y no se publica fecha. Por eso
  **todos** los escenarios que esperan `prescription_restart_date = Present content |…|` declaran un
  vencimiento acreditado **posterior al último acto**: en este fichero, el último acto de la lista más
  los cuatro años del art. 66 (dato sintético del *Oracle*, que el módulo no compone —lo aporta el
  llamador— y que deja el acto holgadamente dentro del plazo). El escenario del §15 y los dos de
  frontera del §14 son la excepción declarada: el del §15 no tiene vencimiento y los dos de frontera
  lo llevan anterior o igual al acto para probar `PrescriptionAlreadyExpired` y el día del vencimiento.
- **La causa elige su hito, y no se elige entre dos fechas** (ADR 044 §2). La clase agrupada
  `CriminalReferralOrProsecutorComplaint` desaparece: `CriminalReferralToCriminalJurisdiction` (remisión
  del tanto de culpa, art. 68.1.b) espera la notificación de la resolución firme y
  `ProsecutorComplaintFiled` (denuncia ante el Ministerio Fiscal) espera la notificación del Ministerio
  Fiscal devolviendo el expediente. Cada escenario usa la clase que describe su causa y afirma que la
  fecha de la **otra** causa, aunque conste, no se usa.
- **Un hito anterior al acto no reinicia** (ADR 044 §2): `MilestoneBeforeAccreditedAct`, sin fecha.
- **El recurso contencioso-administrativo tiene clase propia** (ADR 044 §5). El párrafo primero del
  68.7 empieza por «la interposición del recurso ante la jurisdicción contencioso-administrativa», y esa
  causa no es «la interposición de reclamaciones o recursos de cualquier clase» del 68.1.b): se modela
  con `ContentiousAdministrativeAppealFiled`, que difiere el reinicio a la resolución firme, mientras
  `ClaimOrAppealFiled` sigue reiniciando al día siguiente por el 68.6. Los tres escenarios del §6 lo
  contrastan.

El contrato que se prueba es la `catala_metadata` del ticket con
`catala_metadata_sha256 = 83189addd110379d3f74342ea42dfc262f18d774313fe452ddfb24d13fd205af`
(16 clases de acto).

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
`interruptive_acts_count`. La tabla siguiente es la deducción de las 16 clases congeladas contra las 4
listas; la cita es la que manda cuando una clase aparece en dos derechos. Las dos causas del 68.1.b
—remisión del tanto de culpa y denuncia ante el Ministerio Fiscal— van en dos filas porque el ADR 044 §2
les da dos hitos distintos en el 68.7 y cada una toma solo el suyo, y el recurso ante la jurisdicción
contencioso-administrativa tiene fila propia porque el ADR 044 §5 lo separa de las reclamaciones y
recursos del primer inciso del 68.1.b). Esa clase, además, figura en **las cuatro** listas: el 68.2.b),
el 68.3.b) y el 68.4.c) dicen «reclamaciones o recursos de cualquier clase», y un recurso ante la
jurisdicción contencioso-administrativa es un recurso. Quien lo mete en la lista cerrada del apartado es
el precepto; el ADR 044 §5 solo fija su hito.

| Clase de `LgtInterruptiveActKind` | a) determinar | b) exigir el pago | c) solicitar devoluciones | d) obtener devoluciones |
| :--- | :--- | :--- | :--- | :--- |
| `AdministrationAssessmentAction` | 68.1.a | — | — | — |
| `ClaimOrAppealFiled` | 68.1.b | 68.2.b | 68.3.b | 68.4.c |
| `ActDuringClaimOrAppeal` | 68.1.b | 68.2.b | 68.3.b | 68.4.c |
| `ContentiousAdministrativeAppealFiled` | 68.1.b | 68.2.b | 68.3.b | 68.4.c |
| `CriminalReferralToCriminalJurisdiction` | 68.1.b | — | — | — |
| `ProsecutorComplaintFiled` | 68.1.b | — | — | — |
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
lista de entrada contiene las 16 clases:

| Derecho | Clases aplicables | Recuento |
| :--- | :--- | ---: |
| a) `DetermineTaxDebtByAssessment` | 8 | 8 |
| b) `EnforcePaymentOfLiquidatedDebt` | 8 | 8 |
| c) `RequestRefunds` | 5 | 5 |
| d) `ObtainRefunds` | 5 | 5 |

Dos celdas quedan **deliberadamente sin probar** porque el texto no las cierra y un test que las
afirmara sería una invención del Oracle, no una lectura del BOE (se escalan como dudas del cierre):
`TaxpayerRectificationAction` en el derecho a) —el 68.1.c habla de «cualquier actuación fehaciente del
obligado tributario conducente a la liquidación o autoliquidación», y una rectificación de la
autoliquidación puede leerse dentro o fuera— y el reparto de `MutualAssistanceAct` entre derechos, que
el 68.5 resuelve por la naturaleza del acto y no por su clase.

## 2. Derecho a) — art. 68.1: ocho clases y el día siguiente al último acto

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
reinicio. El cuarto ejercita la lista completa del 68.1 (las ocho clases, incluidas las cuatro del 68.7:
el recurso contencioso-administrativo, la remisión del tanto de culpa, la denuncia ante el Ministerio
Fiscal y la paralización judicial) y solo afirma el recuento y el hecho de la interrupción, porque el día
del reinicio de esas cuatro lo decide el 68.7 y se prueba en el §6.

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-03-31| (último acto |2026-03-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-03-31|
  assertion result.interruptive_acts_count = 2
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-04-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true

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
      -- act_date: |2026-01-27|
      -- act_kind: ContentiousAdministrativeAppealFiled
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-28|
      -- act_kind: CriminalReferralToCriminalJurisdiction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-01-29|
      -- act_kind: ProsecutorComplaintFiled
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 8
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
```

## 3. Derecho b) — art. 68.2: ocho clases, la recaudación y el pago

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
| lista completa del 68.2 | ocho clases | 8 | los cuatro actos del 68.7: el recurso, solo con suspensión |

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2029-12-31| (último acto |2025-12-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2029-12-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-01-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true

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
      -- act_date: |2026-01-22|
      -- act_kind: ContentiousAdministrativeAppealFiled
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 8
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
```

## 4. Derecho c) — art. 68.3: la actuación del obligado y las reclamaciones

El 68.3 solo enumera dos letras: la actuación fehaciente del obligado que «pretenda la devolución, el
reembolso o la rectificación de su autoliquidación» y las reclamaciones o recursos. Entre esos recursos
entra el contencioso-administrativo, que es la única clase de la lista que difiere el reinicio al hito del
68.7 (el 68.3.b habla de «reclamaciones o recursos de cualquier clase», y el párrafo tercero del 68.7 solo
exceptúa el plazo para exigir el pago del 68.2.b). La
`AdministrationRefundAction` del 68.4.a no está en la lista y por eso el tercer escenario la deja fuera
del recuento y de la fecha, aunque sea posterior.

| Escenario | Actos aplicables | Recuento | Reinicio |
| :--- | :--- | ---: | :--- |
| solicitud del obligado | `TaxpayerRefundRequest` @2026-03-31 | 1 | `2026-04-01` |
| rectificación de la autoliquidación | `TaxpayerRectificationAction` @2026-04-30 | 1 | `2026-05-01` |
| acción de devolución de la Administración (posterior) | `TaxpayerRefundRequest` @2026-01-31 | 1 | `2026-02-01` |
| lista completa del 68.3 | cinco clases | 5 | el recurso contencioso-administrativo difiere; la reclamación no |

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-03-31| (último acto |2026-03-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-03-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-04-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-05-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true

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
      -- act_date: |2026-01-22|
      -- act_kind: ContentiousAdministrativeAppealFiled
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-28| (último acto |2026-01-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-28|
  assertion result.interruptive_acts_count = 5
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
```

## 5. Derecho d) — art. 68.4: la devolución que la Administración debe y el obligado exige

El 68.4.a es la única acción de la Administración que interrumpe el derecho a **obtener** la devolución:
la manda «dirigida a efectuar la devolución o el reembolso». El 68.4.b es la actuación del obligado que
**exige** el pago de la devolución o el reembolso, que la enumeración congelada sirve con la misma clase
`TaxpayerRefundRequest` que el 68.3.a. La `TaxpayerPaymentAction` del 68.2.c es el pago de la deuda, no
la exigencia de la devolución, y queda fuera del recuento del tercer escenario. El 68.4.c admite también
«reclamaciones o recursos de cualquier clase», así que el recurso contencioso-administrativo interrumpe
este derecho y difiere su reinicio igual que en el 68.3.b).

| Escenario | Actos aplicables | Recuento | Reinicio |
| :--- | :--- | ---: | :--- |
| acción de devolución | `AdministrationRefundAction` @2026-06-30 | 1 | `2026-07-01` |
| exigencia del obligado | `TaxpayerRefundRequest` @2026-02-28 | 1 | `2026-03-01` |
| pago de la deuda (posterior) | `AdministrationRefundAction` @2026-01-31 | 1 | `2026-02-01` |
| lista completa del 68.4 | cinco clases | 5 | el recurso contencioso-administrativo difiere; la reclamación no |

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-06-30| (último acto |2026-06-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-03-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true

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
      -- act_date: |2026-01-22|
      -- act_kind: ContentiousAdministrativeAppealFiled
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-28| (último acto |2026-01-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-28|
  assertion result.interruptive_acts_count = 5
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
```

## 6. Arts. 68.6 y 68.7: el reinicio se espera cuando el acto es judicial o concursal

El 68.6 manda reiniciar el cómputo «producida la interrupción», y el 68.7 le pone cinco excepciones —el
recurso ante la jurisdicción contencioso-administrativa, el ejercicio de acciones civiles o penales, la
remisión del tanto de culpa, la denuncia ante el Ministerio Fiscal y la recepción de la comunicación
judicial de paralización— y, en el párrafo segundo, la declaración de concurso. El párrafo primero
señala **dos** hitos, no uno: la notificación de «la resolución firme que ponga fin al proceso judicial
o que levante la paralización» y la notificación «del Ministerio Fiscal devolviendo el expediente». El
ADR 044 §2 ata cada causa a su hito, y por eso el recurso contencioso-administrativo
(`ContentiousAdministrativeAppealFiled`), la remisión del tanto de culpa
(`CriminalReferralToCriminalJurisdiction`) y la paralización judicial (`JudicialStayOrder`) esperan la
resolución firme, mientras la denuncia ante el Ministerio Fiscal (`ProsecutorComplaintFiled`) espera la
devolución del expediente. El ADR 044 §5 separa además el recurso contencioso-administrativo de
`ClaimOrAppealFiled`: el primero está nombrado en el párrafo primero del 68.7 y difiere; el segundo es la
«reclamación o recurso de cualquier clase» del 68.1.b) y reinicia al día siguiente por el 68.6. El cálculo a mano de cada
fecha es el mismo del §2: el día siguiente al hecho del que depende el reinicio (ADR 003 §2.1,
aplicado aquí a la fecha de la notificación que el 68.7 convierte en disparadera del cómputo).

| Acto interruptivo | Derecho | Suspensión acordada | Fecha del hecho del 68.7 | `restart_waits_for_firm_resolution` | Reinicio esperado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CriminalReferralToCriminalJurisdiction` @2026-02-28 | a) | `false` | resolución firme `2026-05-31` | `true` | `2026-06-01` |
| `CriminalReferralToCriminalJurisdiction` @2026-05-31 | a) | `false` | resolución firme sin acreditar | `true` | ninguno (`AwaitingFirmResolutionNotice`) |
| `ProsecutorComplaintFiled` @2026-05-31 | a) | `false` | resolución firme de otro proceso `2027-03-31` (señuelo) | `true` | ninguno (`AwaitingProsecutorFileReturn`) |
| `ContentiousAdministrativeAppealFiled` @2026-04-30 | a) | `false` | resolución firme `2026-06-30` | `true` | `2026-07-01` |
| `ContentiousAdministrativeAppealFiled` @2026-04-30 | a) | `false` | resolución firme sin acreditar | `true` | ninguno (`AwaitingFirmResolutionNotice`) |
| `ClaimOrAppealFiled` @2026-04-30 | a) | `false` | resolución firme `2026-09-30` (señuelo) | `false` | `2026-05-01` |
| `ContentiousAdministrativeAppealFiled` @2026-04-30 | b) | `true` | resolución firme `2026-06-30` | `true` | `2026-07-01` |
| `ContentiousAdministrativeAppealFiled` @2026-04-30 | b) | `false` | resolución firme `2026-06-30` (no se usa) | `false` | `2026-05-01` |
| `ContentiousAdministrativeAppealFiled` @2026-04-30 | c) | `false` | resolución firme `2026-06-30` | `true` | `2026-07-01` |
| `ContentiousAdministrativeAppealFiled` @2026-04-30 | d) | `false` | resolución firme `2026-06-30` | `true` | `2026-07-01` |
| `JudicialStayOrder` @2024-01-31 | a) | `false` | resolución firme `2024-02-29` | `true` | `2024-03-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | b) | `true` | resolución firme `2026-06-30` | `true` | `2026-07-01` |
| `InsolvencyDeclaration` @2026-01-31 | b) | `true` | conclusión del concurso `2026-03-31` | `true` | `2026-04-01` |
| `AdministrationAssessmentAction` @2026-01-31 | a) | `false` | resolución firme `2026-05-31` | `false` | `2026-02-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | b) | `false` | resolución firme `2026-06-30` (señuelo) | `false` | `2026-05-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | b) | `true` | resolución firme `2026-09-30` | `true` | `2026-10-01` |
| `InsolvencyDeclaration` @2026-01-31 | b) | `false` | conclusión del concurso `2026-03-31` (señuelo) | `false` | `2026-02-01` |
| `CivilOrCriminalCollectionAction` @2026-04-30 | a) | `false` | resolución firme `2026-09-30` | `true` | `2026-10-01` |

El escenario del `AdministrationAssessmentAction` es el que prueba la excepción del 68.7 como excepción y
no como regla: la fecha de resolución firme está presente, pero el acto que interrumpió no es ninguno de
los cinco del apartado, así que el cómputo no la espera. Un módulo que usara la resolución firme siempre
devolvería `2026-06-01` y fallaría aquí. En todos los escenarios se define también la **otra** fecha
`optional` con un valor distinto y posterior al acto, para que un cruce de campos se delate sin que el
caso sea imposible en la realidad: en el del concurso la resolución firme es `2026-09-30`; en los
judiciales la conclusión del concurso es `2026-11-30`, `2024-06-30` o `2026-09-30` según el caso. Las
fechas del 68.7 no pueden ser anteriores al acto que interrumpen —una resolución firme no se notifica
antes de que empiece el proceso que la produce—, y por eso el escenario del 29 de febrero bisiesto lleva
el acto a `2024-01-31` y el inicio del cómputo a `2023-12-31`: la frontera que prueba es la de la
aritmética, no una combinación cronológicamente imposible.

Los dos escenarios cruzados del ADR 044 §2 son los que ninguna fecha compartida puede pasar: la
**denuncia** con una resolución firme de otro proceso acreditada espera al Fiscal, y la **remisión del
tanto de culpa** con la notificación del Fiscal acreditada espera a la resolución firme. Un módulo que
siguiera eligiendo entre las dos fechas acreditadas acertaría por azar en uno de los dos casos y fallaría
en el otro; los dos afirman, además, que no se publica fecha.

El recurso contencioso-administrativo interrumpe **los cuatro derechos** del art. 66, porque el 68.2.b),
el 68.3.b) y el 68.4.c) admiten «reclamaciones o recursos de cualquier clase»: los tres escenarios que le
dedica el §1 y las tres listas completas del §3, el §4 y el §5 lo incluyen por eso, y no por una elección
de modelado. Donde el apartado que gobierna cada derecho no lo admite sigue sin entrar: la acción de
recaudación no interrumpe el derecho a liquidar (68.2.a frente al 68.1.a) ni el pago de la deuda
interrumpe el derecho a obtener la devolución (68.2.c frente al 68.4).

Los tres escenarios del **recurso contencioso-administrativo en el derecho a)** (ADR 044 §5) son el
contraste del párrafo anterior y lo separan de las reclamaciones: con la resolución firme acreditada el reinicio es el día
siguiente al hito (`2026-07-01`), no al acto (`2026-05-01`); sin ella no hay fecha y el estado es
`AwaitingFirmResolutionNotice`; y la misma pareja con `ClaimOrAppealFiled` reinicia el `2026-05-01`
aunque la resolución firme conste, porque el apartado 7 no alcanza a la reclamación. Un módulo que
siguiera metiendo las dos clases en la misma rama fallaría en uno de los dos lados del contraste.

El escenario del **hito anterior al acto** está en el §15: el ADR 044 §2 le da estado propio
(`MilestoneBeforeAccreditedAct`) porque un hito acreditado no puede ser el día desde el que vuelve a
contarse un plazo que empieza después de él.

El **párrafo tercero** del 68.7 se modela con el booleano positivo
`administrative_court_suspension_agreed` que el ADR 029 §2.2 recongeló: «Lo dispuesto en este apartado
no será aplicable al plazo de prescripción del derecho de la Administración tributaria para exigir el
pago cuando no se hubiera acordado la suspensión en vía contencioso-administrativa». La excepción está
escrita para **un solo** derecho —«el derecho … para exigir el pago», el b) del art. 66— y solo opera
cuando no se acordó la suspensión. De ahí la matriz que este fichero prueba:

| Derecho | Suspensión acordada | Efecto del apartado 7 |
| :--- | :--- | :--- |
| b) exigir el pago | `true` | difiere: el reinicio es el día siguiente al hito |
| b) exigir el pago | `false` | **no** difiere: reinicia el día siguiente al acto (68.6) |
| a), c) y d) | cualquiera | difiere siempre: el párrafo tercero no los nombra |

Sobre esa matriz se apoyan ocho escenarios del fichero: los cuatro del derecho b) y del control del a)
que ya existían (dos del b) con y sin suspensión, uno del concurso sin suspensión y el control cruzado
del derecho a) con la misma terna) y los cuatro que añade esta iteración —el recurso
contencioso-administrativo en el derecho b) con y sin suspensión, y en los derechos c) y d) sin
suspensión—, que fijan el corte del párrafo tercero por los dos lados: el mismo acto, la misma fecha de
resolución firme y la única diferencia del booleano o del derecho computado.

```catala
#[test]
declaration scope Test_W6LGT07_Restart_Waits_Criminal_Referral_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Restart_Waits_Criminal_Referral_Firm_Resolution:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-02-28|
      -- act_kind: CriminalReferralToCriminalJurisdiction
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-06-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2028-01-31| (último acto |2024-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2028-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2024-03-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-04-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-05-01|
  assertion result.restart_state = Restarted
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
  assertion result.restart_state = Restarted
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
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
      -- act_kind: CriminalReferralToCriminalJurisdiction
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-10-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Prosecutor_Complaint_Ignores_Foreign_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Prosecutor_Complaint_Ignores_Foreign_Firm_Resolution:
  # ADR 044 §2, causa de la denuncia. El hito del art. 68.7 para `ProsecutorComplaintFiled` es «la
  # notificación del Ministerio Fiscal devolviendo el expediente». Hay una resolución firme acreditada
  # (31-03-2027) pero es la de otro proceso: esta clase no la usa, así que no se publica fecha y el
  # estado dice a qué se espera. Un módulo que eligiera entre las dos fechas acreditadas devolvería
  # 01-04-2027 y fallaría aquí.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-05-31| (último acto |2026-05-31| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el único motivo por el que no
  # hay reinicio es el hito que falta.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-05-31|
    -- act_kind: ProsecutorComplaintFiled }]
  definition result.firm_resolution_notice_date equals Present content |2027-03-31|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-05-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingProsecutorFileReturn
```

```catala
#[test]
declaration scope Test_W6LGT07_Criminal_Referral_Ignores_Prosecutor_File_Return:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Criminal_Referral_Ignores_Prosecutor_File_Return:
  # ADR 044 §2, causa de la remisión del tanto de culpa. Su hito es la notificación de la resolución
  # firme que ponga fin al proceso judicial; la notificación del Ministerio Fiscal (31-08-2026) está
  # acreditada pero no es el hito de esta causa, así que no hay fecha: un módulo que devolviera
  # 01-09-2026 estaría leyendo el expediente del Fiscal como si fuera la resolución del proceso penal.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-05-31| (último acto |2026-05-31| más los cuatro
  # años del art. 66), posterior al acto: el plazo no está extinguido y el único motivo de la espera es
  # el hito que falta.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-05-31|
    -- act_kind: CriminalReferralToCriminalJurisdiction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Present content |2026-08-31|
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-05-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingFirmResolutionNotice
```

```catala
#[test]
declaration scope Test_W6LGT07_Contentious_Appeal_Restarts_After_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Contentious_Appeal_Restarts_After_Firm_Resolution:
  # ADR 044 §5 y §2: el art. 68.7, párrafo primero, empieza por «la interposición del recurso ante la
  # jurisdicción contencioso-administrativa» y le da como hito «la notificación de la resolución firme
  # que ponga fin al proceso judicial». Recurso interpuesto el 30-04-2026 y resolución firme notificada
  # el 30-06-2026: el reinicio es el 01-07-2026 (día siguiente al hito), no el 01-05-2026 (día siguiente
  # al acto). La notificación del Fiscal del 30-09-2026 es señuelo: no es el hito de esta causa.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el reinicio se publica.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Present content |2026-09-30|
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted
```

```catala
#[test]
declaration scope Test_W6LGT07_Contentious_Appeal_Awaits_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Contentious_Appeal_Awaits_Firm_Resolution:
  # ADR 044 §2 y §5: el mismo recurso contencioso-administrativo sin la resolución firme acreditada no
  # publica fecha; el estado dice a qué se espera y no se cae al día siguiente al acto (01-05-2026).
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el plazo no está vencido y el único motivo de la espera es el
  # hito que falta.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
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
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingFirmResolutionNotice
```

```catala
#[test]
declaration scope Test_W6LGT07_Claim_Or_Appeal_Restarts_Next_Day_Despite_Firm_Resolution:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Claim_Or_Appeal_Restarts_Next_Day_Despite_Firm_Resolution:
  # ADR 044 §5: `ClaimOrAppealFiled` es la «reclamación o recurso de cualquier clase» del art. 68.1.b),
  # no la causa que el párrafo primero del 68.7 nombra en primer lugar. Con la reclamación del
  # 30-04-2026, el reinicio es el 01-05-2026 (art. 68.6) aunque haya una resolución firme acreditada el
  # 30-09-2026: el apartado 7 no la alcanza y la fecha no se desplaza a 01-10-2026.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el reinicio se publica.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ClaimOrAppealFiled }]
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
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-05-01|
  assertion result.restart_state = Restarted
```
```catala
#[test]
declaration scope Test_W6LGT07_Contentious_Appeal_Right_B_With_Suspension_Waits:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Contentious_Appeal_Right_B_With_Suspension_Waits:
  # Art. 68.2.b) y 68.7, párrafos primero y tercero: el recurso ante la jurisdicción
  # contencioso-administrativa interrumpe el derecho a exigir el pago y, con la suspensión acordada, el
  # apartado 7 lo difiere a la notificación de la resolución firme (30-06-2026 → reinicio 01-07-2026).
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el reinicio se publica.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals true
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
```

```catala
#[test]
declaration scope Test_W6LGT07_Contentious_Appeal_Right_B_No_Suspension_Restarts_Next_Day:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Contentious_Appeal_Right_B_No_Suspension_Restarts_Next_Day:
  # Art. 68.7, párrafo tercero: «Lo dispuesto en este apartado no será aplicable al plazo de
  # prescripción del derecho de la Administración tributaria para exigir el pago cuando no se hubiera
  # acordado la suspensión en vía contencioso-administrativa». Mismo recurso y misma resolución firme
  # que el escenario anterior, sin suspensión: el reinicio es el 01-05-2026 (art. 68.6) y la fecha del
  # hito no se usa.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el reinicio se publica.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-05-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
```

```catala
#[test]
declaration scope Test_W6LGT07_Contentious_Appeal_Right_C_Defers_Without_Suspension:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Contentious_Appeal_Right_C_Defers_Without_Suspension:
  # Art. 68.3.b) y 68.7, párrafo primero: el 68.3.b) interrumpe el derecho a solicitar las devoluciones
  # por «la interposición, tramitación o resolución de reclamaciones o recursos de cualquier clase», y el
  # recurso contencioso-administrativo es uno de ellos. Sin suspensión acordada el apartado 7 sigue
  # difiriendo, porque el párrafo tercero solo exceptúa el plazo para exigir el pago (derecho b):
  # resolución firme 30-06-2026 → reinicio 01-07-2026, no 01-05-2026.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el reinicio se publica.
  definition result.prescribed_right equals RequestRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
```

```catala
#[test]
declaration scope Test_W6LGT07_Contentious_Appeal_Right_D_Defers_Without_Suspension:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Contentious_Appeal_Right_D_Defers_Without_Suspension:
  # Art. 68.4.c) y 68.7, párrafo primero: el 68.4.c) admite igualmente «la interposición, tramitación o
  # resolución de reclamaciones o recursos de cualquier clase», de modo que el recurso
  # contencioso-administrativo interrumpe también el derecho a obtener las devoluciones y, por la misma
  # razón que en el 68.3.b), difiere sin necesidad de suspensión: reinicio 01-07-2026.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más los cuatro
  # años del art. 66), posterior al acto: el acto cae dentro del plazo y el reinicio se publica.
  definition result.prescribed_right equals ObtainRefunds
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-04-30|
    -- act_kind: ContentiousAdministrativeAppealFiled }]
  definition result.firm_resolution_notice_date equals Present content |2026-06-30|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-04-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Present content |2026-07-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = Extends
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruption_occurred = true
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
  assertion result.restart_state = Restarted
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.restart_state = Restarted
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
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
```

## 11. Las reclamaciones y recursos interrumpen los cuatro derechos

El 68.1.b, el 68.2.b, el 68.3.b y el 68.4.c abren la interrupción por «la interposición de reclamaciones
o recursos de cualquier clase» (y el 68.3.b y el 68.4.c añaden la «tramitación o resolución»). Es la
única clase que aparece en las cuatro listas, así que los cuatro escenarios la prueban aislada. Desde el
tercer recongelado se afirma también el reinicio: el ADR 044 §5 saca el recurso contencioso-administrativo
a su propia clase (`ContentiousAdministrativeAppealFiled`), de modo que `ClaimOrAppealFiled` ya no admite
dos lecturas y reinicia al día siguiente por el 68.6, con `restart_waits_for_firm_resolution` en `false`.
La duda que este §11 dejaba abierta queda cerrada contra el texto: la reclamación interrumpe y no
difiere.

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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
  assertion result.acts_chronologically_ordered = true
```

## 12. Umbrales, fronteras y clases de borde del ticket

El ticket no declara ningún umbral (`boundary_thresholds: []`) y el módulo no recibe importes: no hay
`$u-0.01`, `$u` ni `$u+0.01` que probar, ni escala, ni cuota íntegra, ni cadena de `label`/`exception`
que el texto haga prevalecer —el 68.8 y el 68.9 se resuelven con los booleanos de sus hechos, que se
prueban en los §7 y §8, y el 68.7 con las cinco fechas `optional` del §6 y del §14. La «cuota íntegra»
del BOE no existe en este artículo.

Las dos clases de borde declaradas sí tienen evidencia, y toda dentro de bloques de código `catala`:

- `empty_and_singleton_list`: la lista vacía del §10 (`interruptive_acts equals []`) y las listas de un
  solo elemento de los §2 a §6 y de los §8, §9 y §11 (una sola entrada de `LgtInterruptiveAct`, con `--`
  y sin separador `;`). Los dos extremos del recorrido quedan cubiertos: cero actos y un acto.
- `boundary_dates`: los fines de mes `2026-01-31` (§2, §3, §6), `2026-02-28` (§3, §5, §6), `2026-03-31`
  (§2, §4, §6), `2026-04-30` (§3, §6), `2026-06-30` (§5, §6), `2026-09-30` (§6), el fin de año
  `2025-12-31` (§3) y el 29 de febrero bisiesto `2024-02-29` (§6, como fecha de la resolución firme).
  Cada uno se afirma por el día siguiente que produce, que es el punto exacto donde un cómputo de plazos
  se rompe (ADR 003, divergencia D-2): un 31 de enero da 1 de febrero y un 29 de febrero da 1 de marzo,
  no el 28 de febrero. La frontera del fin de mes aparece dos veces más con el tercer recongelado: el
  `2026-06-30` es a la vez la fecha de la acción de devolución del §5 y la de la resolución firme del
  recurso contencioso-administrativo del §6, y el `2026-09-30` es la resolución firme con suspensión del
  derecho b) y el señuelo que el recurso ordinario no usa. Desde el ADR 044 §3 la clase tiene además una
  segunda frontera, la del vencimiento acreditado: `Act_On_Expiry_Day_Interrupts` prueba el día del vencimiento (`2026-08-31`) y
  `Expired_Prescription_Is_Not_Revived` el día anterior (`acto 2026-08-31` con vencimiento `2026-07-31`),
  de modo que el par señala el corte por los dos lados.

| Fecha de frontera | Día siguiente que se afirma | Escenario |
| :--- | :--- | :--- |
| `2026-01-31` | `2026-02-01` | §2 acto aislado, §3, §4, §5, §6 |
| `2026-02-28` | `2026-03-01` | §5 exigencia del obligado |
| `2026-03-31` | `2026-04-01` | §4 solicitud del obligado |
| `2026-04-30` | `2026-05-01` | §4 rectificación |
| `2026-06-30` | `2026-07-01` | §5 acción de devolución; §6 resolución firme del recurso contencioso-administrativo |
| `2026-09-30` | `2026-10-01` | §6 resolución firme con suspensión (derecho b), control del a) y señuelo del recurso ordinario |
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
  `administrative_court_suspension_agreed`, no con una deducción del tipo de acto; sus ocho casos están
  en el §6, con la matriz del apartado —b) con y sin suspensión y a), c) y d) siempre— declarada en su
  prosa. Lo que este fichero no prueba es la composición del plazo final, que no se hace en
  este ticket (ADR 018 §14, decisión 5).
- **La fecha final de prescripción** (cuatro años desde el reinicio): el fragmento publica el reinicio y
  el plazo por separado; la composición es del cierre de la oleada (ADR 018 §14, decisión 5).
- **El valor del vencimiento acreditado.** `prescription_expiry_date` lo aporta el llamador y el módulo no
  lo compone (ADR 044 §3): en este fichero es un dato del caso, fijado en el último acto más los cuatro
  años del art. 66 salvo en los dos escenarios de frontera del §14, que lo llevan antes o el mismo día del
  acto. No se prueba aquí la aritmética de ese plazo —es del §4 del ADR 043 y de `W6-LGT-05`— sino la
  guarda que lo usa.
- **La precedencia entre dos defectos simultáneos.** El ADR 044 fija cinco guardas del reinicio (sin
  acto, sin orden, sin vencimiento, vencimiento superado e hito anterior al acto) pero no dice cuál manda
  cuando coinciden dos: una lista desordenada **y** un vencimiento sin acreditar, o un hito anterior al
  acto **y** un plazo ya vencido. Por eso cada escenario de este fichero tiene un solo defecto —el
  vencimiento acreditado aísla el del orden y el del hito, y el orden correcto aísla el del
  vencimiento— y la combinación queda como duda del cierre en lugar de como aserción inventada.
- **La nota «Téngase en cuenta» de la Ley 34/2015** (disposición transitoria única.3): regula el tránsito
  a la redacción vigente y no añade acto, fecha ni cifra (ADR 018 §15).

## 14. El reinicio diferido, el orden de los actos y el plazo vencido (ADR 043 §1 y §2, ADR 044 §1 y §3)

Estos diez escenarios prueban lo que la revisión `#pullrequestreview-6355466491` exigió, lo que una
fecha no opcional no podía expresar y, desde el segundo recongelado, la guarda del vencimiento
acreditado (ADR 044 §3) y la comprobación del orden de la lista entera (ADR 044 §1). Los valores están
calculados a mano desde el texto fijado:

- **Art. 68.7, párrafo primero, segundo hito.** «… o cuando se reciba la notificación del Ministerio
  Fiscal devolviendo el expediente»: fecha propia, distinta de la resolución firme, que además puede
  llegar antes o después.
- **Art. 68.7, párrafo segundo, segunda frase.** La aprobación del convenio reinicia para las deudas
  **no** sometidas al mismo: el reinicio es el día siguiente a la aprobación, no la firmeza de la
  conclusión.
- **Art. 68.7, párrafo segundo, tercera frase.** Para las deudas sometidas al convenio, el reinicio
  es el día en que resultan exigibles: ni la aprobación ni la conclusión sirven.
- **Art. 68.6 con el orden de la lista (ADR 044 §1).** El reinicio se cuenta desde el acto más reciente,
  y solo si la lista está ordenada: ningún acto anterior al que le precede. Si el último de la lista no
  es el más reciente —o si la lista está desordenada aunque el último sea el máximo, que es el caso
  nuevo del §15—, no hay fecha y el estado es `NoChronologicalOrder`. El módulo no reordena el
  expediente.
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-04-30| (último acto |2026-04-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-04-30|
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-06-30| (último acto |2026-06-30| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-06-30|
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
    -- act_kind: ProsecutorComplaintFiled }]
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-05-31| (último acto |2026-05-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-05-31|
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
    -- act_kind: ProsecutorComplaintFiled }]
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-02-28| (último acto |2026-02-28| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-02-28|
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-08-31| (último acto |2026-08-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-08-31|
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-08-31| (último acto |2026-08-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-08-31|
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
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-01-31| (último acto |2026-01-31| más
  # los cuatro años del art. 66), posterior al acto: el acto cae dentro del plazo.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 2
  assertion result.acts_chronologically_ordered = true
  assertion result.prescription_restart_date = Present content |2026-02-01|
  assertion result.restart_state = Restarted
```

## 15. El segundo recongelado (ADR 044 §1, §2 y §3): orden completa, vencimiento acreditado e hito anterior al acto

Tres estados que la interfaz anterior no podía expresar y que el ADR 044 separa. Los tres se calculan a
mano desde el artículo 68 y el artículo 66, cada uno con **un solo** defecto para que el estado no sea
ambiguo (§13):

- **El orden se comprueba por pares consecutivos (ADR 044 §1).** La lista `2023, 2021, 2024` tiene el
  máximo en el último lugar y aun así **no está ordenada**: `2021` es anterior a `2023`. El módulo no
  reordena el expediente, así que `acts_chronologically_ordered` es `false` y no hay fecha de reinicio.
  Es el caso que el criterio anterior («ningún acto posterior al último») publicaba como ordenado; por eso
  el vencimiento va acreditado (`2024-01-31` más los cuatro años del art. 66, `2028-01-31`), para que el
  único motivo del bloqueo sea el orden y no la falta de vencimiento.
- **Sin vencimiento acreditado no se reinicia (ADR 044 §3).** Un acto del 68.1.a acreditado el
  `2026-01-31` con `prescription_expiry_date` `Absent` no publica el día siguiente: la ausencia de
  evidencia no es plazo vivo. El estado es `AwaitingExpiryAccreditation` y no hay fecha. El acto
  interrumpe (`interruption_occurred` en `true`): lo que falta es el vencimiento, no el acto.
- **Un hito acreditado anterior al acto no reinicia (ADR 044 §2).** La remisión del tanto de culpa del
  `2026-09-30` con la notificación de la resolución firme del `2026-05-31` es cronológicamente imposible
  como causa y efecto —la resolución de un proceso se notifica después de remitirse el tanto de culpa—,
  y el módulo no lo recompone: declara `MilestoneBeforeAccreditedAct` y no publica fecha, en lugar de
  contar desde un día anterior al acto. El vencimiento acreditado (`2030-09-30`) deja claro que el plazo
  no está vencido y que la espera viene del hito.

```catala
#[test]
declaration scope Test_W6LGT07_Unordered_Last_Is_Maximum_Still_Not_Ordered:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Unordered_Last_Is_Maximum_Still_Not_Ordered:
  # ADR 044 §1: la lista 2023, 2021, 2024 está desordenada aunque su último elemento sea el máximo.
  # 2021 es anterior a 2023, así que `acts_chronologically_ordered` es false y no hay fecha: el módulo
  # no reordena el expediente. Los tres actos son del 68.1.a y los tres interrumpen (recuento 3).
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2028-01-31| (último acto |2024-01-31| más los cuatro
  # años del art. 66), posterior a los tres actos: el único defecto del caso es el orden.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2023-01-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2021-01-31|
      -- act_kind: AdministrationAssessmentAction };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2024-01-31|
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
  definition result.prescription_expiry_date equals Present content |2028-01-31|
  assertion result.interruptive_acts_count = 3
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoChronologicalOrder
```

```catala
#[test]
declaration scope Test_W6LGT07_Absent_Expiry_Awaits_Accreditation:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Absent_Expiry_Awaits_Accreditation:
  # ADR 044 §3: el vencimiento del plazo en curso no consta. La ausencia de evidencia no es plazo vivo,
  # así que el módulo no reinicia el cómputo de una deuda cuya extinción no consta: estado
  # `AwaitingExpiryAccreditation` y ninguna fecha. La lista está ordenada y el acto es del 68.1.a, de
  # modo que el único defecto es el vencimiento sin acreditar.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-01-31|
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
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingExpiryAccreditation
```

```catala
#[test]
declaration scope Test_W6LGT07_Milestone_Before_Accredited_Act:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Milestone_Before_Accredited_Act:
  # ADR 044 §2: la resolución firme notificada el 31-05-2026 es anterior a la remisión del tanto de culpa
  # del 30-09-2026, de modo que no puede ser el día desde el que vuelve a contarse un plazo que empieza
  # después: estado `MilestoneBeforeAccreditedAct`, sin fecha.
  # Art. 66 y ADR 044 §3: vencimiento acreditado |2030-09-30| (último acto |2026-09-30| más los cuatro
  # años del art. 66), posterior al acto: el plazo no está vencido y la espera viene del hito.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2026-09-30|
    -- act_kind: CriminalReferralToCriminalJurisdiction }]
  definition result.firm_resolution_notice_date equals Present content |2026-05-31|
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.prescription_expiry_date equals Present content |2030-09-30|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
  assertion result.restart_waits_for_firm_resolution = true
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = MilestoneBeforeAccreditedAct
```

## 16. El tercer recongelado (ADR 054 §1 a §3): el alcance del efecto exige la interrupción acreditada

El ADR 054 no toca el filtro de actos (68.1 a 68.5), ni el reinicio (68.6 y 68.7), ni el vencimiento del
plazo: cambia el **tipo** de las dos salidas de alcance, `interruption_extends_to_other_obligors` y
`interruption_extends_to_connected_obligations`, que pasan de `boolean` a la enumeración
`LgtInterruptionExtension` (`Extends`, `DoesNotExtend` e `IndeterminateNotAccredited`), y declara el
hecho del que se deducen —`interruption_accredited`—, que exige las cuatro condiciones que el art. 66 y
el art. 68 ponen juntas: un acto aplicable al derecho computado, la lista de actos ordenada, el
vencimiento del plazo en curso acreditado y un último acto que no sea posterior a ese vencimiento. Ni
las trece entradas ni las partes del art. 68 que se citan arriba cambian; lo que cambia es el hecho del
que el 68.8 y el 68.9 sacan consecuencia. La huella del recongelado es
`39472eae3c7a250bbd042960afbaa2e0379469629dfb43fba4277ca44cecd861`.

Los cinco escenarios de este apartado son los casos adversarios que el ADR 054 pide calcular a mano
desde el BOE, uno por cada rama que el tipo nuevo distingue y con **un solo** defecto cada uno (§13):

| Escenario | Hecho que decide | Otros obligados | Conexas | `restart_state` | Fecha de reinicio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| A | último acto posterior al vencimiento acreditado | `DoesNotExtend` | `DoesNotExtend` | `PrescriptionAlreadyExpired` | `Absent` |
| B | vencimiento del plazo sin acreditar, sin tributación distinta | `IndeterminateNotAccredited` | `DoesNotExtend` | `AwaitingExpiryAccreditation` | `Absent` |
| C | mancomunada y reclamación a la parte, sin vencimiento acreditado | `DoesNotExtend` | `DoesNotExtend` | `AwaitingExpiryAccreditation` | `Absent` |
| D | lista de actos desordenada, vencimiento acreditado | `IndeterminateNotAccredited` | `IndeterminateNotAccredited` | `NoChronologicalOrder` | `Absent` |
| E | derecho b) con interrupción acreditada y tributación distinta | `Extends` | `DoesNotExtend` | `Restarted` | `Present content \|2027-02-01\|` |

Lo que el tipo nuevo separa y por qué cada escenario espera lo que espera:

**El supuesto del apartado decide antes que la acreditación (ADR 054 §2).** El hecho que abre el
art. 68.9 —derecho computado a) **y** tributación distinta en las conexas— se comprueba primero: si no
concurre, el apartado no alcanza a la obligación conexa y la salida es `DoesNotExtend` aunque el
vencimiento del plazo no conste, porque una regla que no llega no es una extensión sin prueba. Solo
**dentro** de su supuesto la falta de acreditación vuelve el resultado `IndeterminateNotAccredited`. La
excepción del 68.8 funciona igual. La consecuencia es que las dos salidas no siempre dicen lo mismo y
que la de las conexas no acompaña a la de los demás obligados: en A y en C coinciden porque en los dos
falla el supuesto del 68.9; en B los demás obligados quedan indeterminados y las conexas no; en D falla
la acreditación dentro del supuesto y las dos quedan indeterminadas; en E el 68.8 extiende y el 68.9,
que arranca solo de la letra a), no alcanza.

- **A — el plazo ya se extinguió (art. 68.1.a y art. 66.a; ADR 043 §1.3, ADR 054 §2).** El derecho a
  liquidar se extinguió al cerrar el `2030-01-31` y la acción de la Administración del `2031-01-31` no
  encuentra plazo que interrumpir: el acto no interrumpe nada. Es la fila que el ADR 054 señala como el
  defecto del contrato anterior, que publicaba `true`. El acto **sí** se cuenta
  (`interruption_occurred = true`): el booleano es el recuento de actos acreditados, no el juicio de
  interrupción (ADR 054 §1), y por eso sigue en `true` aunque el efecto no se extienda.
- **B — el vencimiento no consta (art. 68.8, párrafo primero; ADR 044 §3, ADR 054 §2).** La extensión a
  los demás obligados presupone una interrupción acreditada y el hecho del que depende no consta: un
  `DoesNotExtend` negaría lo que no se sabe y un `Extends` afirmaría lo que no se sabe, así que la
  respuesta es `IndeterminateNotAccredited`, un tercer valor y no un `false` disfrazado. La obligación
  no es mancomunada y la reclamación no se limita a una parte, de modo que la excepción del 68.8 no
  concurre. **Las conexas, en cambio, no se indeterminan**: el supuesto del 68.9 exige tributación
  distinta y aquí `connected_obligations_with_different_taxation` es `false`, así que el apartado no
  alcanza a la obligación conexa y la respuesta es `DoesNotExtend` sin mirar el vencimiento — una regla
  que no llega no es una extensión sin prueba. El escenario prueba, por tanto, la rama indeterminada del
  68.8 y, en la misma lista de hechos, la rama determinada del 68.9.
- **C — la excepción del 68.8 no se indetermina (art. 68.8, párrafo primero, segunda frase; ADR 054
  §2, último párrafo).** «Si la obligación es mancomunada **y** solo se reclama a uno de los obligados
  tributarios la parte que le corresponde, el plazo no se interrumpe para los demás»: con los dos
  hechos acreditados el precepto da una respuesta negativa, y esa respuesta es sobre el **sujeto
  reclamado**, no sobre el acto. Por eso el resultado es `DoesNotExtend` en las dos salidas aunque el
  vencimiento del plazo no conste: indeterminar aquí convertiría una regla sobre quién se reclama en una
  duda sobre cuándo prescribe. El estado del reinicio, que sí depende del vencimiento, queda en
  `AwaitingExpiryAccreditation`: son dos preguntas distintas y el contrato las publica por separado.
  Las conexas no extienden porque, siendo el derecho computado el a), la tributación distinta no consta
  (`connected_obligations_with_different_taxation = false`) y el 68.9 la exige.
- **D — el orden de los actos no consta (art. 68.6; ADR 044 §1, ADR 054 §1 y §2).** La lista trae el
  acto del `2027-06-30` y después el del `2027-01-31`, anterior al que le precede: el módulo no reordena
  el expediente —ordenar es inventar un orden que no consta— y no sabe cuál es el último acto, así que
  no hay interrupción acreditada. El vencimiento va acreditado y posterior a los dos actos (`2031-06-30`,
  ADR 044 §3) para que el único defecto sea el orden, y la tributación distinta va en `true` para
  probar que el 68.9 tampoco alcanza a un hecho que no consta: `IndeterminateNotAccredited` en las dos
  salidas, no `DoesNotExtend`.
- **E — el 68.9 propaga solo desde el derecho a) (art. 68.2.a, art. 68.8 párrafo primero, art. 68.9;
  ADR 054 §2).** El 68.8 no distingue el derecho —«interrumpido el plazo de prescripción para un
  obligado tributario, dicho efecto se extiende a todos los demás obligados»—, así que con la
  interrupción acreditada en el derecho b) el efecto se extiende a los demás obligados; el 68.9, en
  cambio, arranca de «la interrupción del plazo de prescripción del derecho a que se refiere **la letra
  a)** del artículo 66» y no alcanza a las conexas de una deuda cuyo plazo se interrumpió para exigir el
  pago, aunque la tributación distinta conste. El acto es del 68.2.a y no del 68.7, de modo que el
  cómputo se reinicia el día siguiente (art. 68.6).

```catala
#[test]
declaration scope Test_W6LGT07_Eff_Act_After_Accredited_Expiry_Does_Not_Extend:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Eff_Act_After_Accredited_Expiry_Does_Not_Extend:
  # Art. 68.1.a) con el art. 66.a) y el vencimiento acreditado: el último acto (31-01-2031) es posterior
  # al vencimiento del plazo (31-01-2030), así que el derecho ya se había extinguido y el acto no
  # interrumpe (ADR 043 §1.3, ADR 054 §2 fila «posterior al vencimiento acreditado»). El acto se cuenta
  # igual —`interruption_occurred` es el recuento de actos aplicables, no el juicio de interrupción
  # (ADR 054 §1)—, pero el efecto no se extiende ni a los demás obligados ni a las conexas.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2031-01-31|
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
  # Vencimiento acreditado anterior al acto: el plazo concluyó al cerrar el 31-01-2030.
  definition result.prescription_expiry_date equals Present content |2030-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = PrescriptionAlreadyExpired
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend

#[test]
declaration scope Test_W6LGT07_Eff_Absent_Expiry_Indeterminate_Effect:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Eff_Absent_Expiry_Indeterminate_Effect:
  # Art. 68.8, párrafo primero, con el art. 68.6 y el vencimiento sin acreditar: la extensión a los demás
  # obligados presupone una interrupción acreditada y el vencimiento del plazo en curso no consta (ADR
  # 044 §3). La ausencia de prueba no es prueba de que el plazo siguiera abierto, así que no hay
  # respuesta que afirmar ni que negar para los demás obligados: `IndeterminateNotAccredited`, que es un
  # tercer valor y no un `false` disfrazado (ADR 054 §2). La obligación no es mancomunada y la
  # reclamación no se limita a una parte, de modo que la excepción del 68.8 no concurre y no decide nada.
  # Las conexas, en cambio, son un **no determinado**: el hecho que abre el art. 68.9 —derecho computado
  # a) y tributación distinta en las conexas— se comprueba antes que la acreditación (ADR 054 §2, «El
  # supuesto del apartado decide antes que la acreditación»), y aquí la tributación distinta es `false`
  # (`connected_obligations_with_different_taxation`), así que el apartado no llega a la obligación
  # conexa y la respuesta es `DoesNotExtend` aunque el vencimiento no conste: una regla que no alcanza no
  # es una extensión sin prueba. Solo DENTRO del supuesto la falta de acreditación volvería la salida
  # indeterminada, que es el caso de D (tributación distinta en `true` y lista desordenada).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2027-06-30|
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
  # Vencimiento del plazo en curso no acreditado: no se compara y no se supone plazo vivo.
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingExpiryAccreditation
  assertion result.interruption_extends_to_other_obligors = IndeterminateNotAccredited
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend

#[test]
declaration scope Test_W6LGT07_Eff_Joint_Shared_Exception_Decides_Without_Expiry:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Eff_Joint_Shared_Exception_Decides_Without_Expiry:
  # Art. 68.8, párrafo primero, segunda frase: «si la obligación es mancomunada y solo se reclama a uno de
  # los obligados tributarios la parte que le corresponde, el plazo no se interrumpe para los demás».
  # ADR 054 §2, último párrafo: la excepción es una regla sobre el sujeto reclamado, no sobre el acto, de
  # modo que con los dos hechos acreditados el resultado es `DoesNotExtend` en los demás obligados
  # **aunque el vencimiento del plazo no conste**: no se indetermina. Las conexas tampoco extienden: el
  # derecho computado es el a) y la tributación distinta es `false`, y el art. 68.9 la exige. El estado
  # del reinicio es otra pregunta y sigue al vencimiento (ADR 044 §3): `AwaitingExpiryAccreditation`.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2027-06-30|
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
  # Vencimiento del plazo en curso no acreditado: la excepción del 68.8 decide el alcance sin él.
  definition result.prescription_expiry_date equals Absent
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = AwaitingExpiryAccreditation
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend

#[test]
declaration scope Test_W6LGT07_Eff_Unordered_Acts_Indeterminate_Effect:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Eff_Unordered_Acts_Indeterminate_Effect:
  # Art. 68.6 con el orden de la lista: el segundo acto de la lista (31-01-2027) es anterior al que le
  # precede (30-06-2027), así que el módulo no sabe cuál es el último acto y no reordena el expediente
  # (ADR 044 §1, ADR 054 §1). Sin ese hecho no hay interrupción acreditada y el efecto queda
  # indeterminado en las dos salidas (ADR 054 §2), incluso con la tributación distinta en `true`: el
  # art. 68.9 tampoco alcanza a un hecho que no consta. El vencimiento va acreditado y posterior a los
  # dos actos para que el único defecto del caso sea el orden (ADR 044 §3).
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2027-06-30|
      -- act_kind: AdministrationAssessmentAction
    };
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2027-01-31|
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
  # Vencimiento acreditado 30-06-2031 (el acto más reciente, 30-06-2027, más los cuatro años del art.
  # 66), posterior a los dos actos: el plazo no está vencido y lo que falta es el orden.
  definition result.prescription_expiry_date equals Present content |2031-06-30|
  assertion result.interruptive_acts_count = 2
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = false
  assertion result.prescription_restart_date = Absent
  assertion result.restart_state = NoChronologicalOrder
  assertion result.interruption_extends_to_other_obligors = IndeterminateNotAccredited
  assertion result.interruption_extends_to_connected_obligations = IndeterminateNotAccredited

#[test]
declaration scope Test_W6LGT07_Eff_Right_B_Extends_But_Not_Connected:
  output result scope Lgt_prescription_interruption.LgtPrescriptionInterruption

scope Test_W6LGT07_Eff_Right_B_Extends_But_Not_Connected:
  # Art. 68.2.a) con el art. 68.8, párrafo primero: la acción dirigida a la recaudación del 31-01-2027
  # interrumpe el plazo para exigir el pago y el efecto se extiende a todos los demás obligados, porque
  # el precepto no distingue el derecho. Art. 68.9: la propagación a las obligaciones conexas arranca
  # solo de «la interrupción del plazo de prescripción del derecho a que se refiere la letra a) del
  # artículo 66», y aquí el derecho computado es el b), así que no alcanza aunque la tributación distinta
  # conste (ADR 054 §2). El acto no es del art. 68.7, de modo que el cómputo se reinicia el día siguiente
  # (art. 68.6) con el vencimiento acreditado (ADR 044 §3).
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2027-01-31|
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
  # Vencimiento acreditado 31-01-2031 (acto 31-01-2027 más los cuatro años del art. 66), posterior al
  # acto: el acto cae dentro del plazo y la interrupción queda acreditada.
  definition result.prescription_expiry_date equals Present content |2031-01-31|
  assertion result.interruptive_acts_count = 1
  assertion result.interruption_occurred = true
  assertion result.acts_chronologically_ordered = true
  assertion result.restart_waits_for_firm_resolution = false
  assertion result.prescription_restart_date = Present content |2027-02-01|
  assertion result.restart_state = Restarted
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
```
