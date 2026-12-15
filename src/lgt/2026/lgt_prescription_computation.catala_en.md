> Module Lgt_prescription_computation

# W6-LGT-06 — Cómputo de los plazos de prescripción: el día inicial de cada derecho del art. 66

- Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (Ley 58/2003, General Tributaria,
  art. 67), fijada en `sources/MANIFEST.json` como entrada `LGT_58_2003`, commit
  `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`.
- Todo el texto en español de este módulo que reproduce preceptos es copia literal del BOE: no se
  resume ni se parafrasea (`AGENTS.md` §1.1). Las explicaciones propias van como viñetas y tablas
  del modelador.
- El módulo publica el **día inicial** del cómputo, no el plazo: los cuatro años del art. 66 son de
  `Lgt_prescription_periods` (W6-LGT-05) y la interrupción del art. 68 de
  `Lgt_prescription_interruption` (W6-LGT-07). Aquí solo se fija desde qué día se cuenta.
- No hay importes: la única operación con fechas es avanzar un día. No hay cadena en `decimal` ni
  conversión a `money` que redondear (ADR 003 §3.d no llega a este módulo) y no hay divisor que
  blindar.
- Se transcriben el apartado 1 con sus cinco párrafos de casos y el apartado 2 completo. Las notas
  de consolidación de 2012 y 2015 se excluyen porque modifican la redacción, no la regla de cómputo.
- El párrafo de los tributos incompatibles (art. 67.1, párrafo quinto) se transcribe y **no** se
  modela: el día inicial sería la fecha de la resolución del órgano que dirime cuál es el tributo
  procedente, un dato de un procedimiento que `sources/` no fecha y que el módulo no aproxima a
  ninguna de las ocho reglas (ADR 018 §13, ratificado por el ADR 029 §1.6).
- De las seis fechas de entrada, las cuatro que solo existen en algunos supuestos entran como
  `optional`: el devengo del tributo de cobro periódico por recibo, el plazo para solicitar o
  efectuar la devolución, la notificación de la última actuación recaudatoria y la fecha de los
  hechos del presupuesto de la responsabilidad. El llamador aporta la que su regla necesita y las
  demás son irrelevantes para el resultado.
- La rama `Absent` de esas cuatro fechas no es un supuesto regulado: es una **precondición del
  llamador** (ADR 003 §4.4). La regla que consume la fecha la exige y ninguna la sustituye. Por eso
  la salida `prescription_start_date` es `optional of date`: si la regla elegida consume una fecha
  que no consta, el día inicial **no se publica** (`Absent`) y el consumidor sabe que el hecho no
  está acreditado. Antes se escribía esa rama con `filing_deadline_date`, y eso publicaba como día
  inicial de la letra c), de la letra d) o del presupuesto de la responsabilidad una fecha que es el
  hecho del caso a) del art. 67.1: el consumidor —el art. 68 y el art. 26— habría computado un
  período de devengo sobre una fecha que la ley no le da (ADR 043 §3).

## 1. Cómputo de los plazos de prescripción (art. 67 LGT)

###### Artículo 67. Cómputo de los plazos de prescripción.

1\. El plazo de prescripción comenzará a contarse en los distintos casos a los que se refiere el artículo 66 de esta Ley conforme a las siguientes reglas:

En el caso a), desde el día siguiente a aquel en que finalice el plazo reglamentario para presentar la correspondiente declaración o autoliquidación.

En los tributos de cobro periódico por recibo, cuando para determinar la deuda tributaria mediante la oportuna liquidación no sea necesaria la presentación de declaración o autoliquidación, el plazo de prescripción comenzará el día de devengo del tributo.

En el caso b), desde el día siguiente a aquel en que finalice el plazo de pago en período voluntario, sin perjuicio de lo dispuesto en el apartado 2 de este artículo.

En el caso c), desde el día siguiente a aquel en que finalice el plazo para solicitar la correspondiente devolución derivada de la normativa de cada tributo o, en defecto de plazo, desde el día siguiente a aquel en que dicha devolución pudo solicitarse; desde el día siguiente a aquel en que se realizó el ingreso indebido o desde el día siguiente a la finalización del plazo para presentar la autoliquidación si el ingreso indebido se realizó dentro de dicho plazo; o desde el día siguiente a aquel en que adquiera firmeza la sentencia o resolución administrativa que declare total o parcialmente improcedente el acto impugnado.

En el supuesto de tributos que graven una misma operación y que sean incompatibles entre sí, el plazo de prescripción para solicitar la devolución del ingreso indebido del tributo improcedente comenzará a contarse desde la resolución del órgano específicamente previsto para dirimir cuál es el tributo procedente.

En el caso d), desde el día siguiente a aquel en que finalicen los plazos establecidos para efectuar las devoluciones derivadas de la normativa de cada tributo o desde el día siguiente a la fecha de notificación del acuerdo donde se reconozca el derecho a percibir la devolución o el reembolso del coste de las garantías.

2\. El plazo de prescripción para exigir la obligación de pago a los responsables solidarios comenzará a contarse desde el día siguiente a la finalización del plazo de pago en periodo voluntario del deudor principal.

No obstante, en el caso de que los hechos que constituyan el presupuesto de la responsabilidad se produzcan con posterioridad al plazo fijado en el párrafo anterior, dicho plazo de prescripción se iniciará a partir del momento en que tales hechos hubieran tenido lugar.

Tratándose de responsables subsidiarios, el plazo de prescripción comenzará a computarse desde la notificación de la última actuación recaudatoria practicada al deudor principal o a cualquiera de los responsables solidarios.

- Art. 67.1, párrafo segundo: es la **única** regla del artículo que no dice «desde el día
  siguiente». Donde el texto escribe «el plazo de prescripción comenzará el día de devengo del
  tributo» (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1348`), el día inicial es el propio día
  de devengo, sin sumar: `prescription_start_date = accrual_date` (ADR 029 §1.1, que recoge la
  decisión del ADR 018 §13). La diferencia con las otras siete redacciones es deliberada: el art. 5.1
  del Código Civil excluye el día de partida de un plazo «a contar», pero aquí la ley no cuenta
  desde un hecho, sino que nombra el día.
- Las otras siete reglas dicen «desde el día siguiente a aquel en que…» y se obtienen sumando un día
  a la fecha del hecho que la letra señala: caso a) `:1346`, caso b) `:1350`, caso c) `:1352`, caso
  d) `:1356`, responsables solidarios en el plazo del deudor principal `:1358`, hechos del
  presupuesto de la responsabilidad `:1360` y responsables subsidiarios `:1362`.
- La suma de un día es exacta con `Date.add_round_down`: un día no tiene la ambigüedad de fin de mes
  de los meses y los años, así que no hay día inexistente que recortar (ADR 003 §2.2). El 31 de
  diciembre pasa al 1 de enero y el 29 de febrero bisiesto al 1 de marzo.
- Art. 67.1, caso c): el precepto enumera cuatro días iniciales alternativos —el plazo para
  solicitar la devolución, en su defecto el día en que pudo solicitarse, el del ingreso indebido y
  el de la firmeza de la sentencia o resolución—, y todos entran por la misma fecha ya calificada
  por el llamador, porque el contrato admite una sola fecha por regla y la rama aplicable la elige
  quien llama (ADR 029 §1.3). El caso d) hace lo mismo con las dos suyas: el plazo para efectuar la
  devolución o la notificación del acuerdo que reconoce el derecho.
- Art. 67.2, párrafo segundo: el texto dice «se iniciará a partir del momento en que tales hechos
  hubieran tenido lugar». Nombra el hecho del que se cuenta, no el día del cómputo, así que rige el
  art. 5.1 del Código Civil y el día inicial es el siguiente al de los hechos (ADR 029 §1.2), igual
  que en el párrafo tercero del mismo apartado. La fecha entra por su propio campo,
  `responsibility_facts_date`, y no por el devengo del art. 67.1: el devengo es la fecha en que nace
  la obligación tributaria (ADR 003 §2.4) y queda reservado a la regla del cobro periódico por
  recibo.

### 1.1. Las ocho reglas y el día que cada una publica

| Regla (`LgtPrescriptionStartRule`) | Precepto | Día inicial |
| :--- | :--- | :--- |
| `AssessmentFromFilingDeadline` | 67.1, caso a) | `filing_deadline_date` + 1 día |
| `AssessmentFromAccrualForPeriodicReceiptTaxes` | 67.1, párrafo segundo | `accrual_date`, sin sumar |
| `EnforcementFromVoluntaryPeriodEnd` | 67.1, caso b) | `voluntary_period_end_date` + 1 día |
| `RequestRefundFromRefundDeadline` | 67.1, caso c) | `refund_deadline_date` + 1 día |
| `ObtainRefundFromRefundDeadline` | 67.1, caso d) | `refund_deadline_date` + 1 día |
| `SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd` | 67.2, párrafo primero | `voluntary_period_end_date` + 1 día |
| `SecondaryLiabilityFromResponsibilityFacts` | 67.2, párrafo segundo | `responsibility_facts_date` + 1 día |
| `SecondaryLiabilityFromLatestCollectionAction` | 67.2, párrafo tercero | `latest_collection_action_notice_date` + 1 día |

## 2. Modelo

```catala-metadata
declaration enumeration LgtPrescriptionStartRule:
  # Arts. 67.1 y 67.2: regla de cómputo del día inicial según el derecho de que se trate.
  -- AssessmentFromFilingDeadline
  -- AssessmentFromAccrualForPeriodicReceiptTaxes
  -- EnforcementFromVoluntaryPeriodEnd
  -- RequestRefundFromRefundDeadline
  -- ObtainRefundFromRefundDeadline
  -- SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd
  -- SecondaryLiabilityFromResponsibilityFacts
  -- SecondaryLiabilityFromLatestCollectionAction

declaration scope LgtPrescriptionStartDate:
  # Arts. 67.1 y 67.2: el plazo empieza a contarse el día siguiente al hecho que el precepto señala
  # para cada derecho, salvo en los tributos de cobro periódico por recibo, que empieza «el día de
  # devengo del tributo» (art. 67.1, párrafo segundo). De las fechas de entrada, cada regla usa la
  # suya y las demás son irrelevantes; las cuatro que solo existen en algunos supuestos son
  # opcionales y, si la regla elegida consume una que no consta, no se publica día inicial.
  input start_rule content LgtPrescriptionStartRule
  input filing_deadline_date content date
  input voluntary_period_end_date content date
  input accrual_date content optional of date
  input refund_deadline_date content optional of date
  input latest_collection_action_notice_date content optional of date
  input responsibility_facts_date content optional of date
  output prescription_start_date content optional of date
```

```catala
scope LgtPrescriptionStartDate:
  # Art. 67.1, párrafo primero: «El plazo de prescripción comenzará a contarse en los distintos
  # casos a los que se refiere el artículo 66 de esta Ley conforme a las siguientes reglas». El
  # llamador elige la regla que corresponde a su derecho con `start_rule`; las ocho son
  # alternativas entre sí, no una jerarquía, así que no hay prelación que resolver con
  # `label`/`exception` (AGENTS.md §1.2).
  #
  # La salida es `optional of date`. Las cuatro fechas que solo existen en algunos supuestos no se
  # sustituyen por ninguna otra: la rama `Absent` de la fecha que la regla consume devuelve `Absent`
  # y el día inicial no se publica (ADR 043 §3). Publicarlo con `filing_deadline_date` sería
  # publicar el hecho del caso a) del art. 67.1 como día inicial de la letra c), de la letra d) o del
  # presupuesto de la responsabilidad, que es un hecho distinto.
  definition prescription_start_date equals
    # Art. 67.1, caso a) (`:1346`): «desde el día siguiente a aquel en que finalice el plazo
    # reglamentario para presentar la correspondiente declaración o autoliquidación».
    let day_after_filing_deadline equals
      Present content (Date.add_round_down of filing_deadline_date, 1 day) in
    # Art. 67.1, párrafo segundo (`:1348`): «el plazo de prescripción comenzará el día de devengo
    # del tributo». Es la única regla que no suma el día: el día inicial es el propio devengo, que
    # es la fecha de devengo del período impositivo (`Fiscal_types.TaxPeriod.accrual_date`) ya
    # calculada por el llamador.
    let periodic_receipt_accrual_start equals
      match accrual_date with pattern
      -- Absent: Absent
      -- Present content accrual: Present content accrual
    in
    # Art. 67.1, caso b) (`:1350`) y art. 67.2, párrafo primero (`:1358`): «desde el día siguiente
    # a aquel en que finalice el plazo de pago en período voluntario».
    let day_after_voluntary_period_end equals
      Present content (Date.add_round_down of voluntary_period_end_date, 1 day) in
    # Art. 67.1, casos c) (`:1352`) y d) (`:1356`): el llamador entrega por `refund_deadline_date`
    # la fecha de la rama que le corresponda, ya calificada (ADR 029 §1.3).
    let day_after_refund_deadline equals
      match refund_deadline_date with pattern
      -- Absent: Absent
      -- Present content refund_deadline:
         Present content (Date.add_round_down of refund_deadline, 1 day)
    in
    # Art. 67.2, párrafo segundo (`:1360`): «dicho plazo de prescripción se iniciará a partir del
    # momento en que tales hechos hubieran tenido lugar». El día inicial es el siguiente al de los
    # hechos (ADR 029 §1.2) y la fecha entra por su propio campo, que no es el devengo del
    # apartado 1.
    let day_after_responsibility_facts equals
      match responsibility_facts_date with pattern
      -- Absent: Absent
      -- Present content responsibility_facts:
         Present content (Date.add_round_down of responsibility_facts, 1 day)
    in
    # Art. 67.2, párrafo tercero (`:1362`): para los responsables subsidiarios, «desde la
    # notificación de la última actuación recaudatoria practicada al deudor principal o a
    # cualquiera de los responsables solidarios».
    let day_after_latest_collection_action equals
      match latest_collection_action_notice_date with pattern
      -- Absent: Absent
      -- Present content notice_date:
         Present content (Date.add_round_down of notice_date, 1 day)
    in
    match start_rule with pattern
    -- AssessmentFromFilingDeadline: day_after_filing_deadline
    -- AssessmentFromAccrualForPeriodicReceiptTaxes: periodic_receipt_accrual_start
    -- EnforcementFromVoluntaryPeriodEnd: day_after_voluntary_period_end
    -- RequestRefundFromRefundDeadline: day_after_refund_deadline
    -- ObtainRefundFromRefundDeadline: day_after_refund_deadline
    -- SecondaryLiabilityFromMainDebtorVoluntaryPeriodEnd: day_after_voluntary_period_end
    -- SecondaryLiabilityFromResponsibilityFacts: day_after_responsibility_facts
    -- SecondaryLiabilityFromLatestCollectionAction: day_after_latest_collection_action
```

## 3. Contrato de las entradas

`LgtPrescriptionStartDate`

- `start_rule` — la regla de cómputo del art. 67 que corresponde al derecho del art. 66 cuyo plazo
  se computa: la letra a) y el párrafo segundo del apartado 1, las letras b), c) y d) del mismo
  apartado, y los tres párrafos del apartado 2. El llamador la elige; el scope no la deduce.
- `filing_deadline_date` — último día del plazo reglamentario para presentar la declaración o
  autoliquidación del tributo (art. 67.1, caso a); lo fija la normativa de cada tributo y no está en
  `sources/`. Es obligatoria porque es la fecha que el llamador siempre conoce (ADR 029 §1.6).
- `voluntary_period_end_date` — último día del plazo de pago en período voluntario del deudor
  principal (art. 67.1, caso b, y art. 67.2, párrafo primero); la publica `W6-LGT-04`
  (`LgtAssessmentLiquidationDeadline.voluntary_period_end_date`). Obligatoria por el mismo motivo.
- `accrual_date` — fecha de devengo del tributo de cobro periódico por recibo, cuando para
  determinar la deuda no hace falta declaración ni autoliquidación (art. 67.1, párrafo segundo). Es
  la fecha de devengo del período impositivo (`Fiscal_types.TaxPeriod.accrual_date`, ADR 003 §2.4) y
  el llamador la aporta ya calculada. Opcional: solo la usa esa regla.
- `refund_deadline_date` — fecha del hecho del que se cuenta el plazo en los casos c) y d): el
  último día para solicitar la devolución, o para efectuarla, o la notificación del acuerdo que
  reconoce el derecho, según la rama que corresponda (art. 67.1, casos c y d). Ninguna de esas fechas
  está en `sources/`: las califica el llamador (ADR 029 §1.3).
- `latest_collection_action_notice_date` — fecha de notificación de la última actuación recaudatoria
  practicada al deudor principal o a cualquiera de los responsables solidarios, para los
  responsables subsidiarios (art. 67.2, párrafo tercero).
- `responsibility_facts_date` — fecha en que se producen los hechos que constituyen el presupuesto
  de la responsabilidad, cuando son posteriores al plazo del párrafo primero del art. 67.2. Es un
  hecho distinto del devengo del tributo y por eso tiene campo propio (ADR 029 §1.2).

Las cuatro últimas son `optional` porque solo existen en algunos supuestos, y su rama `Absent` no es
un supuesto regulado: la regla que consume la fecha la exige y su `Absent` es una precondición
incumplida del llamador (ADR 003 §4.4). La salida es `optional of date` por eso: si la regla elegida
consume una fecha que no consta, no se publica día inicial. La rama no se rellena con
`filing_deadline_date`, que es el hecho del caso a) del art. 67.1 y no el de las otras reglas
(ADR 043 §3).

## 4. Contrato de la salida

`prescription_start_date` — `optional of date`: el día en que empieza a contarse el plazo de
prescripción del derecho de que se trate, según la regla que el llamador haya elegido en `start_rule`
(§1.1), y `Absent` cuando la fecha que esa regla consume no consta. No es el día de vencimiento: el
plazo de cuatro años lo pone `Lgt_prescription_periods` y la interrupción del art. 68
`Lgt_prescription_interruption`. Un consumidor que reciba `Absent` no tiene día inicial que usar y no
debe componer uno: el hecho no está acreditado (ADR 043 §3).

## 5. Notas de modelado

- **Redondeo.** No hay importes ni cocientes: la única operación es sumar un día a una fecha, de modo
  que no hay cadena en `decimal` que convertir a `money` una sola vez (ADR 003 §3.d) ni divisor que
  blindar con `Integer.max`.
- **Umbrales de frontera.** El ticket no declara `boundary_thresholds`: el art. 67 no fija ninguna
  cifra de dinero ni de edad, fija días iniciales. Las fronteras que sí existen son las de calendario
  —último día de mes de 31 y de 30 días, 28 de febrero de un año común y 29 de febrero bisiesto— y
  las del día inicial de cada regla, y los tests del módulo las prueban una por una.
- **Precedencia.** Las ocho reglas son alternativas que elige el llamador, no supuestos que puedan
  concurrir sobre la misma definición: no hay `label`/`exception` que encadenar y no hay condición
  negativa que silencie ningún `Conflict` (AGENTS.md §1.2).
- **La ausencia de fecha no es un día inicial.** Desde el ADR 043 §3 la salida es `optional` y la
  rama `Absent` devuelve `Absent`, no `filing_deadline_date`. Los dos casos del cierre del fichero de
  tests prueban las dos ramas que antes se rellenaban (la letra c) y el devengo).
