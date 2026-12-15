> Module Lgt_late_payment_interest

# W6-LGT-01 — Interés de demora: supuestos de exigencia, período de cómputo con sus exclusiones, el tipo del período y el cálculo por días

Modela el art. 26 completo: los supuestos en que se exige el interés de demora (26.2), la base y el
tiempo de devengo (26.3), las dilaciones imputables a la Administración (26.4), la nueva liquidación
tras la anulación de otra (26.5) y el tipo del período con su cálculo por tramos (26.6). El art. 25.1
solo se cita: el interés de demora es una obligación accesoria y esa calificación no añade un hecho ni
una cifra.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), entrada `LGT_58_2003` del
`sources/MANIFEST.json`. Se omiten las notas `<small>` de consolidación; las dos que acompañan al
apartado 6 fijan tipos históricos —4,0625 por ciento hasta 2023 y 3,75 por ciento hasta 2022— y se
citan en la sección 7 para excluirlas como cifras del módulo.

## Alcance del módulo

- `LgtDefaultInterestAccrual` — arts. 26.1, 26.2 y 26.3: si el supuesto devenga interés y sobre qué
  importe se calcula.
- `LgtDefaultInterestRate` — art. 26.6: interés legal incrementado en el 25 por ciento, salvo el tipo
  de la Ley de Presupuestos y salvo el interés legal de las deudas garantizadas.
- `LgtDefaultInterestPeriod` — arts. 26.3 y 26.4: días de devengo una vez descontadas las dilaciones
  imputables a la Administración, con la salvedad del párrafo segundo del apartado 4.
- `LgtDefaultInterestNewLiquidation` — art. 26.5: la ventana de la nueva liquidación, con el tope del
  plazo máximo para ejecutar la resolución.
- `LgtDefaultInterestAmount` — arts. 26.3 y 26.6: el interés por días con el tipo de cada tramo.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 25.1, párrafos primero y segundo: la calificación de obligación accesoria y la exclusión de las
  sanciones se transcriben en la sección 1 y no añaden un hecho: el interés de demora ya entra como
  prestación accesoria por el art. 26.1, y la sanción no es un supuesto de este artículo.
- Art. 26.1, párrafo segundo («no requiere la previa intimación … ni la concurrencia de un retraso
  culpable»): es una regla sobre lo que la Administración no tiene que probar, no un hecho del
  llamador ni una magnitud. Se transcribe y no se modela.
- Art. 26.2.e) in fine («salvo que dicha normativa establezca otra cosa»): la salvedad remite a la
  normativa de la asistencia mutua, que no está en `sources/`. Queda como duda del cierre con
  severidad `media`; el módulo exige el interés del supuesto y no inventa la excepción.
- Art. 26.4, párrafo segundo, segunda frase y apartado 5, inciso sobre los actos no afectados por la
  anulación: son reglas de conservación de actos, no de cuantificación.

## 1. La prestación accesoria y los supuestos de exigencia (arts. 25.1 y 26.1 y 26.2)

###### Artículo 26. Interés de demora.

1\. El interés de demora es una prestación accesoria que se exigirá a los obligados tributarios y a los sujetos infractores como consecuencia de la realización de un pago fuera de plazo o de la presentación de una autoliquidación o declaración de la que resulte una cantidad a ingresar una vez finalizado el plazo establecido al efecto en la normativa tributaria, del cobro de una devolución improcedente o en el resto de casos previstos en la normativa tributaria.

La exigencia del interés de demora tributario no requiere la previa intimación de la Administración ni la concurrencia de un retraso culpable en el obligado.

2\. El interés de demora se exigirá, entre otros, en los siguientes supuestos:

a) Cuando finalice el plazo establecido para el pago en período voluntario de una deuda resultante de una liquidación practicada por la Administración o del importe de una sanción, sin que el ingreso se hubiera efectuado.

b) Cuando finalice el plazo establecido para la presentación de una autoliquidación o declaración sin que hubiera sido presentada o hubiera sido presentada incorrectamente, salvo lo dispuesto en el apartado 2 del artículo 27 de esta ley relativo a la presentación de declaraciones extemporáneas sin requerimiento previo.

c) Cuando se suspenda la ejecución del acto, salvo en el supuesto de recursos y reclamaciones contra sanciones durante el tiempo que transcurra hasta la finalización del plazo de pago en período voluntario abierto por la notificación de la resolución que ponga fin a la vía administrativa.

d) Cuando se inicie el período ejecutivo, salvo lo dispuesto en el apartado 5 del artículo 28 de esta ley respecto a los intereses de demora cuando sea exigible el recargo ejecutivo o el recargo de apremio reducido.

e) Cuando se reciba una petición de cobro de deudas de titularidad de otros Estados o de entidades internacionales o supranacionales conforme a la normativa sobre asistencia mutua, salvo que dicha normativa establezca otra cosa.

f) Cuando el obligado tributario haya obtenido una devolución improcedente, salvo que voluntariamente regularice su situación tributaria sin perjuicio de lo dispuesto en el apartado 2 del artículo 27 de esta Ley relativo a la presentación de declaraciones extemporáneas sin requerimiento previo.

- **Modelado.** Los seis supuestos de las letras a) a f) son una enumeración cerrada,
  `LgtDefaultInterestTrigger`, con un séptimo constructor `NoStatutoryTrigger` que deja el interés en
  falso sin inventar un supuesto: la letra del precepto que se elige no se reinterpreta.
- Las tres salvedades del texto entran como hechos **ya calificados** por el módulo que los produce y
  el interés no los vuelve a juzgar:
  - Art. 26.2.b) y 26.2.f): «salvo lo dispuesto en el apartado 2 del artículo 27» es
    `late_filing_surcharge_regime_applies`, la salida `late_filing_surcharge_applies` de
    `LgtLateFilingSurchargeApplicability` (W6-LGT-02, `auditado`). Es la conexión del art. 26 con el
    art. 27: cuando la presentación extemporánea sin requerimiento previo entra en el régimen del
    recargo del 27.2, el interés no se exige.
  - Art. 26.2.d): «cuando sea exigible el recargo ejecutivo o el recargo de apremio reducido» es
    `executive_or_reduced_enforcement_surcharge_chargeable`, el tipo
    `enforcement_surcharge_type` de `LgtEnforcementSurcharge` (W6-LGT-03, `auditado`) comparado con
    esos dos constructores. El contrato del fragmento lo declara `mismatch`: el productor publica un
    tipo y el consumidor pide un booleano, así que el valor lo aporta el llamador con el tipo del
    productor.
  - Art. 26.2.c): «salvo en el supuesto de recursos y reclamaciones contra sanciones durante el
    tiempo que transcurra hasta la finalización del plazo de pago en período voluntario abierto por
    la notificación de la resolución que ponga fin a la vía administrativa» entra como el booleano
    positivo `sanction_suspension_before_voluntary_period_end`, que es lo que la salvedad enuncia en
    negativo. La recongela el ADR 043 §4 porque el hecho no estaba en la spec y sin él la suspensión
    de una sanción devengaría interés contra el texto.
- El supuesto de la letra a) incluye «el importe de una sanción», y el módulo no distingue el origen
  del importe: la base es la misma y el interés se calcula igual.

## 2. La base y el tiempo de devengo (art. 26.3)

3\. El interés de demora se calculará sobre el importe no ingresado en plazo o sobre la cuantía de la devolución cobrada improcedentemente, y resultará exigible durante el tiempo al que se extienda el retraso del obligado, salvo lo dispuesto en el apartado siguiente.

- **Modelado.** La base es **uno** de los dos importes que el precepto nombra, elegido por el supuesto:
  `improperly_refunded_amount` cuando el supuesto es la devolución improcedente (letra f) y
  `unpaid_in_time_amount` en los demás. Los dos importes son entradas y no se suman ni se recalculan.
- Si el supuesto no devenga interés, la base publicada es `$0`: no hay cantidad sobre la que
  calcular. Es un cero literal, no un importe inventado.
- «Durante el tiempo al que se extienda el retraso del obligado» no fija una cifra de días y Catala
  1.3.2 no resta fechas en días (ADR 018 §3): los días los cuenta el llamador y el módulo los recibe
  en `delay_days` y en `segment_days`, con la ventana de fechas publicada para que la composición sea
  auditable.

## 3. Las dilaciones imputables a la Administración (art. 26.4)

4\. No se exigirán intereses de demora desde el momento en que la Administración tributaria incumpla por causa imputable a la misma alguno de los plazos fijados en esta ley para resolver hasta que se dicte dicha resolución o se interponga recurso contra la resolución presunta. Entre otros supuestos, no se exigirán intereses de demora a partir del momento en que se incumplan los plazos máximos para notificar la resolución de las solicitudes de compensación, el acto de liquidación o la resolución de los recursos administrativos, siempre que, en este último caso, se haya acordado la suspensión del acto recurrido.

Lo dispuesto en este apartado no se aplicará al incumplimiento del plazo para resolver las solicitudes de aplazamiento o fraccionamiento del pago.

- **Modelado.** Cada dilación entra como `LgtAdministrationDelay`: su ventana de fechas, sus días y su
  clase. Las cuatro clases que el precepto nombra —plazo general para resolver, compensación,
  liquidación y recursos administrativos— descuentan sus días; la clase
  `DeferralOrInstalmentResolutionDeadline` no descuenta ninguno, porque el párrafo segundo excluye
  expresamente el incumplimiento del plazo para resolver aplazamientos y fraccionamientos. La
  exclusión se escribe enumerando las cuatro clases que **sí** descuentan, no con una condición
  negativa sobre la quinta (AGENTS.md §1.2).
- «Siempre que … se haya acordado la suspensión del acto recurrido» es un requisito del hecho, no un
  dato del módulo: el llamador solo entrega la dilación cuando concurre, y el módulo no vuelve a
  juzgarlo (misma regla que el conocimiento formal en el art. 68.1.a).
- `interest_excluded_days` es la suma de los días de las dilaciones que descuentan e
  `interest_accrual_days` es `delay_days` menos esa suma, con suelo `0`: unos días excluidos mayores
  que el retraso son una incoherencia del llamador y el suelo evita publicar un período negativo, que
  además rompería el divisor del tipo medio.

## 4. La nueva liquidación (art. 26.5)

5\. En los casos en que resulte necesaria la práctica de una nueva liquidación como consecuencia de haber sido anulada otra liquidación por una resolución administrativa o judicial, se conservarán íntegramente los actos y trámites no afectados por la causa de anulación, con mantenimiento íntegro de su contenido, y exigencia del interés de demora sobre el importe de la nueva liquidación. En estos casos, la fecha de inicio del cómputo del interés de demora será la misma que, de acuerdo con lo establecido en el apartado 2 de este artículo, hubiera correspondido a la liquidación anulada y el interés se devengará hasta el momento en que se haya dictado la nueva liquidación, sin que el final del cómputo pueda ser posterior al plazo máximo para ejecutar la resolución.

- **Modelado.** La fecha de inicio no se recompone: es la que correspondió a la liquidación anulada y
  entra como `annulled_liquidation_interest_start_date`. Es lo único que el módulo devuelve sin
  tocar.
- La fecha de fin es la de la nueva liquidación
  (`new_liquidation_date`) **acotada** por el plazo máximo para ejecutar la resolución
  (`resolution_execution_deadline`), es decir, la anterior de las dos fechas. Si la nueva
  liquidación se dicta después del tope, el interés se devenga hasta el tope, que es lo que el
  precepto manda.
- El importe sobre el que se calcula es «el importe de la nueva liquidación», que entra por
  `default_interest_base` de `LgtDefaultInterestAmount`: este *scope* publica la ventana, no la base.

## 5. El tipo del período (art. 26.6)

6\. El interés de demora será el interés legal del dinero vigente a lo largo del período en el que aquél resulte exigible, incrementado en un 25 por ciento, salvo que la Ley de Presupuestos Generales del Estado establezca otro diferente.

No obstante, en los supuestos de aplazamiento, fraccionamiento o suspensión de deudas garantizadas en su totalidad mediante aval solidario de entidad de crédito o sociedad de garantía recíproca o mediante certificado de seguro de caución, el interés de demora exigible será el interés legal.

- **Modelado.** Las tres ramas se encadenan por el texto y no por preferencia del modelador: el tipo
  base es el interés legal incrementado en el 25 por ciento; la Ley de Presupuestos lo sustituye
  («salvo que … establezca otro diferente») y el párrafo segundo devuelve el interés legal puro para
  las deudas garantizadas con aval solidario o certificado de seguro de caución («No obstante»), que
  es la excepción de las dos.
- **Las cifras no se inventan.** Ni el interés legal del dinero ni el tipo de la Ley de Presupuestos
  están en `sources/`: entran como `legal_interest_rate`, `budget_act_sets_default_interest_rate` y
  `budget_act_default_interest_rate`, con su tipo declarado (ADR 018 §4). El módulo no escribe el
  4,0625 ni el 3,75 por ciento de las notas históricas.
- **El 25 por ciento es un incremento del tipo**, no un recargo del importe: `decimal × 1.25`. Nunca
  se calcula un interés y se le suma su 25 por ciento (ADR 003 §3.d y la nota de redondeo del
  fragmento).

## 6. El cálculo por días (arts. 26.3 y 26.6)

- **Modelado.** `LgtDefaultInterestAmount` recibe el importe y la lista de tramos
  `LgtInterestRateSegment` —cada uno con sus dos fechas, sus días y su tipo—, y compone
  `Σ (tipo_i × días_i) × importe ÷ 365` en `decimal`, con **una sola** conversión a `money` al final
  (ADR 003 §3.d). El RGR 191.3 confirma la forma: los actos de liquidación «deberán especificar las
  bases de cálculo sobre las que se aplican los tipos de interés de demora, los tipos de interés y
  las fechas de comienzo y finalización de los períodos de devengo».
- **El divisor es 365** y es una lectura, no texto: ni el art. 26 ni el RGR 72.1 lo fijan (ADR 018
  §2). Es el mismo divisor para todo el módulo.
- `accrual_days` es la suma de los días de los tramos. Con la lista vacía vale `0` y el interés es
  `$0.00`: el cero es literal —no hay retraso— y no un cociente inventado.
- `weighted_average_interest_rate` es un tipo y se queda en `decimal`; con `accrual_days` a `0` el
  cociente no está definido y la salida es `Absent`, nunca `0.0` (ADR 003 §3.e.4).

## 7. Contrato de las entradas y de las salidas

`LgtDefaultInterestAccrual`

- `interest_trigger` — el supuesto del art. 26.2 que concurre, u `NoStatutoryTrigger`.
- `late_filing_surcharge_regime_applies` — que la presentación extemporánea sin requerimiento previo
  entra en el régimen del art. 27.2 (salida de W6-LGT-02).
- `executive_or_reduced_enforcement_surcharge_chargeable` — que es exigible el recargo ejecutivo o el
  de apremio reducido (tipo de W6-LGT-03, ya calificado por el llamador).
- `sanction_suspension_before_voluntary_period_end` — que la suspensión es de un recurso o
  reclamación contra una sanción y no ha terminado el plazo de pago en período voluntario abierto por
  la resolución que pone fin a la vía administrativa (art. 26.2.c, ADR 043 §4).
- `unpaid_in_time_amount` e `improperly_refunded_amount` — los dos importes que el art. 26.3 nombra.

Salidas: `default_interest_due` (si el supuesto devenga interés) y `default_interest_base` (la base,
`$0` cuando no se devenga).

`LgtDefaultInterestRate`

- `legal_interest_rate` — interés legal del dinero vigente, entrada del llamador (ADR 018 §4).
- `budget_act_sets_default_interest_rate` y `budget_act_default_interest_rate` — si la Ley de
  Presupuestos fija otro tipo y cuál.
- `debt_secured_by_guarantee_or_insurance_certificate` — que la deuda está garantizada en su
  totalidad con aval solidario de entidad de crédito o sociedad de garantía recíproca, o con
  certificado de seguro de caución (art. 26.6, párrafo segundo).

Salida: `applicable_default_interest_rate` (el tipo del período, en `decimal`).

`LgtDefaultInterestPeriod`

- `delay_start_date` y `delay_end_date` — la ventana del retraso, publicada tal como entra.
- `delay_days` — los días del retraso, contados por el llamador (ADR 018 §3).
- `administration_delays` — las dilaciones imputables a la Administración, con su clase.

Salidas: `interest_accrual_days` y `interest_excluded_days`.

`LgtDefaultInterestNewLiquidation`

- `annulled_liquidation_interest_start_date` — la fecha de inicio que correspondió a la liquidación
  anulada; el módulo no la recompone.
- `new_liquidation_date` — la fecha de la nueva liquidación.
- `resolution_execution_deadline` — el plazo máximo para ejecutar la resolución.

Salidas: `new_liquidation_interest_start_date` (la de la anulada, sin cambios) y
`new_liquidation_interest_end_date` (la anterior entre la nueva liquidación y el tope).

`LgtDefaultInterestAmount`

- `default_interest_base` — la base del art. 26.3.
- `interest_rate_segments` — los tramos de tipo del período, cada uno con sus fechas, sus días y su
  tipo.

Salidas: `default_interest_amount` (el interés, en `money`) y `weighted_average_interest_rate`
(`optional of decimal`; `Absent` si no hay días).

## 8. Notas de modelado

- **Redondeo único.** El interés se compone entero en `decimal` —`(tipo × días)` por tramo, sumado y
  multiplicado por la base, dividido por 365— y se convierte a `money` una sola vez (ADR 003 §3.d).
  Prohibido encadenar `money × decimal` por tramo y sumar importes redondeados.
- **Divisor blindado.** El único cociente del módulo es el tipo medio, y su denominador
  (`accrual_days`) se comprueba antes de dividir: `Absent` cuando vale `0`, nunca `0.0` (ADR 003
  §3.e.4). `zero_divisor_fields` lo declara.
- **Umbrales.** El fragmento declara `$0` y `25 %`. El `$0` se prueba en `$0.00` y `$0.01`; el 25 por
  ciento se prueba en el incremento del tipo —el tipo base incrementado, el de la Ley de Presupuestos
  por debajo y por encima del resultado del 25 por ciento y el interés legal puro de la deuda
  garantizada—, que es la magnitud en la que el texto fija el porcentaje.
- **Fronteras de fecha.** Las ventanas de los tramos y de las dilaciones se prueban en fin de mes, en
  28 de febrero de un año común y en 29 de febrero bisiesto, y en el día del tope de la nueva
  liquidación.
- **Sin cálculo decisional.** El módulo no decide si hay retraso ni cuántos días dura: eso son hechos
  del expediente. Publica lo que la ley hace con ellos.

## 9. La `catala-metadata` recongelada por el ADR 043 §4

La spec congelada del ticket (`docs/wave6_backlog/lgt_deuda.json`) se recongela una sola vez para
añadir `sanction_suspension_before_voluntary_period_end` al scope de exigencia (art. 26.2.c, ADR 043
§4). Los demás nombres, tipos y salidas no cambian. El texto se pega completo y sin cambios; la
huella que declara el fragmento es la de este bloque.

```catala-metadata
declaration enumeration LgtDefaultInterestTrigger:
  # Art. 26.2: supuestos en que se exige el interés de demora. Las salvedades de las letras b), c),
  # d) y f) son los regímenes de los arts. 27.2 y 28.5 y el de las sanciones recurridas, y entran
  # como hechos ya calificados por sus módulos.
  -- VoluntaryPeriodExpiredWithoutPayment
  -- SelfAssessmentLateOrIncorrect
  -- ActExecutionSuspended
  -- EnforcementPeriodStarted
  -- MutualAssistanceCollectionRequest
  -- ImproperRefundObtained
  -- NoStatutoryTrigger

declaration scope LgtDefaultInterestAccrual:
  # Arts. 26.1, 26.2 y 26.3: prestación accesoria, supuestos de exigencia y base de cálculo.
  input interest_trigger content LgtDefaultInterestTrigger
  input late_filing_surcharge_regime_applies content boolean
  input sanction_suspension_before_voluntary_period_end content boolean
  input executive_or_reduced_enforcement_surcharge_chargeable content boolean
  input unpaid_in_time_amount content money
  input improperly_refunded_amount content money
  internal trigger_excludes_interest content boolean
  output default_interest_due content boolean
  output default_interest_base content money

declaration scope LgtDefaultInterestRate:
  # Art. 26.6, párrafos primero y segundo: interés legal incrementado en el 25 por ciento, salvo el
  # tipo que fije la Ley de Presupuestos Generales del Estado y salvo el interés legal de las deudas
  # garantizadas. Ni el interés legal del dinero ni el tipo de la Ley de Presupuestos están en
  # `sources/`: son entradas del llamador con su tipo declarado (ADR 018 §4).
  input legal_interest_rate content decimal
  input budget_act_sets_default_interest_rate content boolean
  input budget_act_default_interest_rate content decimal
  input debt_secured_by_guarantee_or_insurance_certificate content boolean
  internal statutory_increase content decimal
  internal increased_legal_interest_rate content decimal
  output applicable_default_interest_rate content decimal

declaration enumeration LgtAdministrationDelayKind:
  # Art. 26.4: plazos de resolución cuyo incumplimiento no devenga intereses de demora.
  -- GeneralResolutionDeadline
  -- CompensationResolutionDeadline
  -- AssessmentDeadline
  -- AdministrativeAppealResolutionDeadline
  -- DeferralOrInstalmentResolutionDeadline

declaration structure LgtAdministrationDelay:
  # Art. 26.4: tramo de retraso imputable a la Administración tributaria.
  data delay_start_date content date
  data delay_end_date content date
  data delay_days content integer
  data delay_kind content LgtAdministrationDelayKind

declaration scope LgtDefaultInterestPeriod:
  # Arts. 26.3, 26.4 y 26.5: días del período de devengo una vez descontadas las dilaciones
  # imputables a la Administración, con la salvedad del párrafo segundo del apartado 4.
  input delay_start_date content date
  input delay_end_date content date
  input delay_days content integer
  input administration_delays content list of LgtAdministrationDelay
  output interest_accrual_days content integer
  output interest_excluded_days content integer

declaration scope LgtDefaultInterestNewLiquidation:
  # Art. 26.5: nueva liquidación tras la anulación de otra, con la fecha de inicio de la liquidación
  # anulada y el tope del plazo máximo para ejecutar la resolución.
  input annulled_liquidation_interest_start_date content date
  input new_liquidation_date content date
  input resolution_execution_deadline content date
  internal interest_end_date content date
  output new_liquidation_interest_start_date content date
  output new_liquidation_interest_end_date content date

declaration structure LgtInterestRateSegment:
  # Art. 26.6: cada tipo vigente «a lo largo del período» en el que el interés resulte exigible.
  data segment_start_date content date
  data segment_end_date content date
  data segment_days content integer
  data applicable_interest_rate content decimal

declaration scope LgtDefaultInterestAmount:
  # Arts. 26.3 y 26.6: interés calculado por días con el tipo de cada tramo del período.
  input default_interest_base content money
  input interest_rate_segments content list of LgtInterestRateSegment
  internal weighted_rate_days content decimal
  internal accrual_days content integer
  output default_interest_amount content money
  output weighted_average_interest_rate content optional of decimal
```

```catala
scope LgtDefaultInterestAccrual:
  # Art. 26.2: la salvedad de cada letra la publica el módulo que la califica. Para
  # `NoStatutoryTrigger` la respuesta es la misma que la de un supuesto excluido —no se exige
  # interés—, y por eso se documenta aquí en vez de añadir un segundo campo de estado.
  definition trigger_excludes_interest equals
    match interest_trigger with pattern
    # Art. 26.2.b) y 26.2.f): «salvo lo dispuesto en el apartado 2 del artículo 27 … relativo a la
    # presentación de declaraciones extemporáneas sin requerimiento previo».
    -- SelfAssessmentLateOrIncorrect: late_filing_surcharge_regime_applies
    -- ImproperRefundObtained: late_filing_surcharge_regime_applies
    # Art. 26.2.d): «salvo lo dispuesto en el apartado 5 del artículo 28 … cuando sea exigible el
    # recargo ejecutivo o el recargo de apremio reducido».
    -- EnforcementPeriodStarted: executive_or_reduced_enforcement_surcharge_chargeable
    # Art. 26.2.c): «salvo en el supuesto de recursos y reclamaciones contra sanciones durante el
    # tiempo que transcurra hasta la finalización del plazo de pago en período voluntario abierto por
    # la notificación de la resolución que ponga fin a la vía administrativa».
    -- ActExecutionSuspended: sanction_suspension_before_voluntary_period_end
    # Art. 26.2.a): el texto no pone salvedad.
    -- VoluntaryPeriodExpiredWithoutPayment: false
    # Art. 26.2.e): la salvedad es «salvo que dicha normativa establezca otra cosa», norma de otro
    # ordenamiento que no está en `sources/` (duda del cierre).
    -- MutualAssistanceCollectionRequest: false
    # Sin supuesto del texto no hay interés que exigir.
    -- NoStatutoryTrigger: true

  # Art. 26.1 y 26.2: el interés se exige en los seis supuestos del precepto y no en el séptimo.
  definition default_interest_due equals not trigger_excludes_interest

  # Art. 26.3: «sobre el importe no ingresado en plazo o sobre la cuantía de la devolución cobrada
  # improcedentemente». Un solo importe, elegido por el supuesto, y `$0` cuando no se devenga
  # interés: el cero es literal y no un importe inventado.
  definition default_interest_base equals
    let selected_base equals
      match interest_trigger with pattern
      -- ImproperRefundObtained: improperly_refunded_amount
      -- VoluntaryPeriodExpiredWithoutPayment: unpaid_in_time_amount
      -- SelfAssessmentLateOrIncorrect: unpaid_in_time_amount
      -- ActExecutionSuspended: unpaid_in_time_amount
      -- EnforcementPeriodStarted: unpaid_in_time_amount
      -- MutualAssistanceCollectionRequest: unpaid_in_time_amount
      -- NoStatutoryTrigger: unpaid_in_time_amount
    in
    if default_interest_due then selected_base else $0

scope LgtDefaultInterestRate:
  # Art. 26.6, párrafo primero: «incrementado en un 25 por ciento». Es un incremento del tipo, no un
  # recargo del importe.
  definition statutory_increase equals 25%
  definition increased_legal_interest_rate equals
    legal_interest_rate * (1.0 + statutory_increase)

  # Art. 26.6: la rama base es el interés legal incrementado; la Ley de Presupuestos lo sustituye
  # («salvo que … establezca otro diferente») y el párrafo segundo devuelve el interés legal puro de
  # las deudas garantizadas («No obstante»), que es la excepción de las dos.
  label art_26_6_interes_legal_incrementado
  definition applicable_default_interest_rate equals increased_legal_interest_rate

  label art_26_6_ley_de_presupuestos
  exception art_26_6_interes_legal_incrementado
  definition applicable_default_interest_rate
  under condition budget_act_sets_default_interest_rate
  consequence equals budget_act_default_interest_rate

  label art_26_6_deudas_garantizadas
  exception art_26_6_ley_de_presupuestos
  definition applicable_default_interest_rate
  under condition debt_secured_by_guarantee_or_insurance_certificate
  consequence equals legal_interest_rate

scope LgtDefaultInterestPeriod:
  # Art. 26.4: descuentan los días las cuatro clases de plazo que el párrafo primero nombra. El
  # párrafo segundo excluye el plazo para resolver aplazamientos y fraccionamientos, y por eso esa
  # quinta clase no está en la lista: se enumera lo que descuenta, no se niega lo que no descuenta
  # (AGENTS.md §1.2).
  definition interest_excluded_days equals
    Integer.sum of (map each delay among
      (list of delay among administration_delays such that
         delay.delay_kind = GeneralResolutionDeadline
         or delay.delay_kind = CompensationResolutionDeadline
         or delay.delay_kind = AssessmentDeadline
         or delay.delay_kind = AdministrativeAppealResolutionDeadline)
      to delay.delay_days)

  # Art. 26.3 y 26.4: los días del retraso menos los días no devengados. El suelo `0` es una
  # precondición del llamador —unos días excluidos mayores que el retraso son incoherentes— y evita
  # publicar un período negativo que rompería el divisor del tipo medio.
  definition interest_accrual_days equals
    Integer.max of (delay_days - interest_excluded_days, 0)

scope LgtDefaultInterestNewLiquidation:
  # Art. 26.5: «el interés se devengará hasta el momento en que se haya dictado la nueva liquidación,
  # sin que el final del cómputo pueda ser posterior al plazo máximo para ejecutar la resolución».
  # La fecha de fin es la anterior de las dos; la de inicio es la de la liquidación anulada y no se
  # recompone.
  definition interest_end_date equals
    if new_liquidation_date <= resolution_execution_deadline then new_liquidation_date
    else resolution_execution_deadline

  definition new_liquidation_interest_start_date equals annulled_liquidation_interest_start_date
  definition new_liquidation_interest_end_date equals interest_end_date

scope LgtDefaultInterestAmount:
  # Art. 26.6: el tipo vigente «a lo largo del período» se aplica tramo a tramo, con los días de cada
  # tramo contados por el llamador. La suma se hace en `decimal` y solo el último paso es `money`
  # (ADR 003 §3.d).
  definition accrual_days equals
    Integer.sum of (map each segment among interest_rate_segments to segment.segment_days)

  definition weighted_rate_days equals
    Decimal.sum of (map each segment among interest_rate_segments to
      (decimal of segment.segment_days) * segment.applicable_interest_rate)

  # Art. 26.3 con el divisor de 365 días del ADR 018 §2: una sola conversión a `money`.
  definition default_interest_amount equals
    money of ((decimal of default_interest_base) * weighted_rate_days / 365.0)

  # El tipo medio es un cociente con denominador `accrual_days`: sin días no está definido y la
  # salida es `Absent`, nunca `0.0` (ADR 003 §3.e.4).
  definition weighted_average_interest_rate equals
    if accrual_days = 0 then Absent
    else Present content (weighted_rate_days / (decimal of accrual_days))
```
