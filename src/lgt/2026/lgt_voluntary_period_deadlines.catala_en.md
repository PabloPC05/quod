> Module Lgt_voluntary_period_deadlines

# W6-LGT-04 — Plazos de ingreso en período voluntario calculables con fechas: art. 62.1 y los dos tramos del art. 62.2

Fija la fecha final del período voluntario de ingreso en los dos supuestos del art. 62 de la Ley
58/2003 en los que el plazo se calcula sobre una fecha: las deudas resultantes de una
autoliquidación (art. 62.1) y las resultantes de una liquidación practicada por la Administración
(art. 62.2). En los dos, el traslado del vencimiento que coincide con un sábado o un día inhábil al
primer día hábil siguiente lo manda el art. 11.2 del Reglamento general de recaudación
(`sources/lgt_58_2003/2026/BOE-A-2005-14803.md:334`), y el art. 62.2 lo repite en sus dos letras:
«si éste no fuera hábil, hasta el inmediato hábil siguiente»
(`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1218` y `:1220`).

## Alcance del módulo

- `LgtSelfAssessmentDeadline` — plazo de las deudas resultantes de una autoliquidación: la LGT no
  lo fija y remite a la normativa de cada tributo, así que el scope recibe la fecha de vencimiento
  que esa normativa establece y publica la fecha final del período voluntario con el traslado del
  art. 11.2 del RGR (art. 62.1).
- `LgtAssessmentLiquidationDeadline` — plazo de las deudas resultantes de una liquidación
  practicada por la Administración: el tramo del día de la notificación —entre los días uno y 15, o
  entre el 16 y el último del mes— decide si el vencimiento es el día 20 del mes posterior o el día
  cinco del segundo mes posterior, también con el traslado del art. 11.2 del RGR (art. 62.2).

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 62.3: las deudas de notificación colectiva y periódica tienen un plazo propio —del día uno
  de septiembre al 20 de noviembre, modificable por la Administración— que no es el de este
  ticket; se transcribe literal en el apartado 4 y es candidato a un ticket posterior.
- Art. 62.4: el pago mediante efectos timbrados se transcribe literal en el apartado 4; vence en el
  momento de realizarse el hecho imponible salvo que la normativa específica disponga otro plazo,
  y este módulo no lo modela.
- Arts. 62.5 a 62.9: los plazos del período ejecutivo y de la asistencia mutua son otro tramo del
  precepto y otro ticket.
- Art. 11.1 del RGR: la remisión general al capítulo de ingresos de la gestión recaudatoria no
  añade una regla de cálculo. Del art. 11 solo se modela el apartado 2.

## 1. Plazo de las deudas resultantes de una autoliquidación (art. 62.1)

###### Artículo 62. Plazos para el pago.

1\. Las deudas tributarias resultantes de una autoliquidación deberán pagarse en los plazos que establezca la normativa de cada tributo.

- **Modelado.** El precepto no contiene ninguna regla de cómputo: remite a «la normativa de cada
  tributo». El plazo de cada tributo no está en `sources/`, así que `tax_deadline_date` es un dato
  del llamador y el scope no lo recalcula ni lo anticipa (ADR 018 §11).
- Lo único que la LGT y el RGR añaden sobre esa fecha es el traslado al día hábil siguiente del
  apartado 2 del art. 11 del RGR, que se aplica aquí y también al art. 62.2.

###### Artículo 11. Ingresos de la gestión recaudatoria.

2\. Si el vencimiento de cualquier plazo coincide con un sábado o un día inhábil, quedará trasladado al primer día hábil siguiente.

- **Modelado.** El precepto da dos causas de traslado —sábado y día inhábil— y una sola
  consecuencia, «el primer día hábil siguiente». El sábado y el domingo se deducen de la propia
  fecha con `Date.day_of_week` y no necesitan ningún calendario externo (ADR 003 §2.5.3, ADR 029
  §3.1); el resto de días inhábiles —los festivos— y la fecha del primer día hábil siguiente son
  datos del calendario administrativo, que no está en `sources/`, y los aporta el llamador
  (ADR 018 §11).
- El apartado 1 del art. 11 del RGR solo dice que los ingresos se rigen por ese capítulo; no fija
  ningún cómputo y no se modela.

## 2. Plazos de las liquidaciones practicadas por la Administración (art. 62.2)

2\. En el caso de deudas tributarias resultantes de liquidaciones practicadas por la Administración, el pago en período voluntario deberá hacerse en los siguientes plazos:

a) Si la notificación de la liquidación se realiza entre los días uno y 15 de cada mes, desde la fecha de recepción de la notificación hasta el día 20 del mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

b) Si la notificación de la liquidación se realiza entre los días 16 y último de cada mes, desde la fecha de recepción de la notificación hasta el día cinco del segundo mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

- **Modelado.** Las dos letras se reparten el mes de la notificación sin hueco ni solape: la letra
  a) alcanza «entre los días uno y 15» y la b) «entre los días 16 y último de cada mes». El día de
  la notificación sale de la fecha que entrega el llamador y `first_half_of_month_notification`
  publica el tramo aplicado, que es la condición de la que cuelga la fecha de vencimiento.
- El «último día del mes» de la letra b) es el que tenga el mes de la notificación —28, 29, 30 o
  31—, no un 30 fijo: el día de la notificación nunca excede el último día de su mes y el tramo se
  cierra sobre esa realidad del calendario, sin ninguna constante.
- El mes posterior de la letra a) y el segundo mes posterior de la letra b) se cuentan sobre el mes
  de la notificación y no sobre su día, de modo que el salto de año y la distinta longitud de los
  meses los resuelve el calendario y no una aritmética de meses.
- «Si éste no fuera hábil, hasta el inmediato hábil siguiente» es el mismo traslado del art. 11.2
  del RGR: el sábado y el domingo los detecta el scope sobre el vencimiento ya calculado y los
  festivos los declara el llamador con la fecha hábil que los sustituye.

## 3. Contrato de las entradas

`LgtSelfAssessmentDeadline`

- `tax_deadline_date` — fecha de vencimiento del plazo que establece la normativa del tributo de
  que se trate (art. 62.1). No está en `sources/`: la aporta el llamador.
- `deadline_is_statutory_holiday` — la fecha de vencimiento es inhábil por causa distinta del
  sábado y del domingo, que el scope ya detecta por su cuenta: es el festivo del calendario
  administrativo (art. 11.2 del RGR).
- `next_business_day_date` — primer día hábil siguiente a la fecha de vencimiento, del calendario
  administrativo (art. 11.2 del RGR). Es la fecha que se publica cuando hay traslado, así que el
  llamador nunca debe entregar un sábado, un domingo ni un festivo.

`LgtAssessmentLiquidationDeadline`

- `notification_received_date` — fecha de recepción de la notificación de la liquidación, que es
  desde la que se cuenta el plazo de las dos letras del art. 62.2.
- `deadline_is_statutory_holiday` — la fecha de vencimiento resultante es inhábil por causa
  distinta del sábado y del domingo, que el scope ya detecta: es el festivo (art. 62.2, letras a)
  y b), y art. 11.2 del RGR).
- `next_business_day_date` — «el inmediato hábil siguiente» a la fecha de vencimiento (art. 62.2,
  letras a) y b)). Es la fecha que se publica cuando hay traslado, así que tampoco aquí puede ser
  un día inhábil.

## 4. Los arts. 62.3 y 62.4, fuera del alcance de este ticket

3\. El pago en período voluntario de las deudas de notificación colectiva y periódica que no tengan establecido otro plazo en sus normas reguladoras deberá efectuarse en el período comprendido entre el día uno de septiembre y el 20 de noviembre o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

La Administración tributaria competente podrá modificar el plazo señalado en el párrafo anterior siempre que dicho plazo no sea inferior a dos meses.

- **No modelado.** El plazo de las deudas de notificación colectiva y periódica es un supuesto
  distinto de los dos que fija el ticket y su plazo ni siquiera es un plazo de vencimiento único
  —va de una fecha a otra y admite modificación administrativa—, así que este módulo no lo calcula.

4\. Las deudas que deban abonarse mediante efectos timbrados se pagarán en el momento de la realización del hecho imponible, si no se dispone otro plazo en su normativa específica.

- **No modelado.** El pago mediante efectos timbrados no es un plazo calculable sobre una fecha:
  vence en el momento de realizarse el hecho imponible salvo que su normativa específica disponga
  otro plazo, que no está en `sources/`. Se transcribe literal y no se modela (ADR 029 §3.2).

```catala-metadata
declaration scope LgtSelfAssessmentDeadline:
  # Art. 62.1: el plazo de las deudas resultantes de una autoliquidación es el que fija la normativa
  # de cada tributo, y RGR 11.2 traslada el vencimiento que coincide con un sábado o un día inhábil
  # al primer día hábil siguiente. El sábado y el domingo los detecta el scope; el resto de días
  # inhábiles y el primer día hábil siguiente los aporta el llamador, porque el calendario de
  # fiestas no está en `sources/`.
  input tax_deadline_date content date
  input deadline_is_statutory_holiday content boolean
  input next_business_day_date content date
  internal deadline_falls_on_weekend content boolean
  output voluntary_period_end_date content date

declaration scope LgtAssessmentLiquidationDeadline:
  # Art. 62.2 a) y b): hasta el día 20 del mes posterior si la notificación cae entre los días uno y
  # 15, y hasta el día cinco del segundo mes posterior si cae entre el 16 y el último del mes, con el
  # traslado al día hábil siguiente de RGR 11.2 para el sábado, el domingo y los festivos que declara
  # el llamador.
  input notification_received_date content date
  input deadline_is_statutory_holiday content boolean
  input next_business_day_date content date
  internal notification_day content integer
  internal calendar_deadline_date content date
  internal deadline_falls_on_weekend content boolean
  output first_half_of_month_notification content boolean
  output voluntary_period_end_date content date
```

```catala
scope LgtSelfAssessmentDeadline:
  # RGR 11.2 (`sources/lgt_58_2003/2026/BOE-A-2005-14803.md:334`): «Si el vencimiento de
  # cualquier plazo coincide con un sábado o un día inhábil, quedará trasladado al primer día
  # hábil siguiente». El sábado y el domingo se deducen de la propia fecha con `Date.day_of_week`
  # y no necesitan ningún calendario externo; los demás días inhábiles —los festivos— y la fecha
  # del primer día hábil siguiente los aporta el llamador
  # (ADR 003 §2.5.3 y ADR 018 §11, enmendados por ADR 029 §3.1).
  definition deadline_falls_on_weekend equals
    let weekday equals Date.day_of_week of tax_deadline_date in
    weekday = Date.Day_of_week.Saturday or weekday = Date.Day_of_week.Sunday

  # Art. 62.1 con RGR 11.2: el plazo lo fija la normativa del tributo y lo único que añade la
  # norma fijada es el traslado al primer día hábil siguiente cuando el vencimiento cae en
  # sábado, en domingo o en un festivo declarado por el llamador. Con un vencimiento hábil la
  # fecha no se toca.
  definition voluntary_period_end_date equals
    if deadline_falls_on_weekend or deadline_is_statutory_holiday
    then next_business_day_date
    else tax_deadline_date
```

```catala
scope LgtAssessmentLiquidationDeadline:
  # Art. 62.2: el tramo se decide por el día del mes de la notificación.
  definition notification_day equals
    Date.get_day of notification_received_date

  # Art. 62.2 a): «Si la notificación de la liquidación se realiza entre los días uno y 15 de
  # cada mes». Los dos extremos entran en el tramo y el día 16 ya no.
  definition first_half_of_month_notification equals
    notification_day >= 1 and notification_day <= 15

  # Art. 62.2 a) y b): «hasta el día 20 del mes posterior» o «hasta el día cinco del segundo
  # mes posterior». Los dos meses se cuentan sobre el primer día del mes de la notificación
  # para que el cambio de año y la longitud de cada mes los resuelva el calendario: el día 20
  # y el día 5 existen en todos los meses y no hace falta recortar el resultado.
  definition calendar_deadline_date equals
    let month_start equals Date.first_day_of_month of notification_received_date in
    if first_half_of_month_notification
    then
      let following_month_end equals Date.add_round_down of month_start, 1 month in
      let following_month_year equals Date.get_year of following_month_end in
      let following_month_number equals Date.get_month of following_month_end in
      Date.of_year_month_day of (following_month_year, following_month_number, 20)
    else
      let second_month_end equals Date.add_round_down of month_start, 2 month in
      let second_month_year equals Date.get_year of second_month_end in
      let second_month_number equals Date.get_month of second_month_end in
      Date.of_year_month_day of (second_month_year, second_month_number, 5)

  # RGR 11.2 (`sources/lgt_58_2003/2026/BOE-A-2005-14803.md:334`) y art. 62.2, letras a) y b)
  # (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1218` y `:1220`): mismo traslado que en el
  # art. 62.1, ahora sobre la fecha de vencimiento que resulta del tramo. El sábado y el domingo
  # se deducen de la fecha compuesta con `Date.of_year_month_day`; el festivo lo declara el
  # llamador.
  definition deadline_falls_on_weekend equals
    let weekday equals Date.day_of_week of calendar_deadline_date in
    weekday = Date.Day_of_week.Saturday or weekday = Date.Day_of_week.Sunday

  # Art. 62.2, letras a) y b): «o, si éste no fuera hábil, hasta el inmediato hábil siguiente».
  # La fecha hábil siguiente la aporta el llamador porque el calendario de festivos no está en
  # `sources/`; el sábado y el domingo los detecta el scope, así que un vencimiento en fin de
  # semana nunca se publica como fecha final del período voluntario.
  definition voluntary_period_end_date equals
    if deadline_falls_on_weekend or deadline_is_statutory_holiday
    then next_business_day_date
    else calendar_deadline_date
```
