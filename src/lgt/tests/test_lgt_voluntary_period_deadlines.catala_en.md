> Using Lgt_voluntary_period_deadlines

# Tests (Coder) — W6-LGT-04 Plazos de ingreso en período voluntario calculables con fechas: art. 62.1 y los dos tramos del art. 62.2

Cubre los dos `scope` del módulo: el traslado al día hábil siguiente del art. 62.1 con el art. 11.2
del RGR (`LgtSelfAssessmentDeadline`) y los dos tramos del art. 62.2, con el mismo traslado
(`LgtAssessmentLiquidationDeadline`).

Fronteras del backlog, con sus literales de calendario:

- **Día uno** — extremo inferior del tramo del art. 62.2 a): notificación el día uno y el día dos.
- **Día 15** — extremo superior del tramo a): notificación el día 14 y el día 15.
- **Día 16** — extremo inferior del tramo b): notificación el día 16, que ya no cae en el tramo a).
- **Día 20** — vencimiento del tramo a) (`|2026-04-20|`, `|2026-05-20|`, `|2024-02-20|`) y día de
  notificación del 20, que pertenece al tramo b).
- **Día cinco** — vencimiento del tramo b) (`|2026-06-05|`, `|2026-08-05|`, `|2026-03-05|`,
  `|2024-04-05|`, `|2027-02-05|`).
- **Último día del mes** — notificación el 31 de enero, el 28 de febrero, el 30 de abril y el 31 de
  diciembre de 2026, y el 29 de febrero de 2024: los cuatro finales de mes posibles y el año
  bisiesto, que es donde se rompe un cómputo de meses.
- **Sábado y domingo** — el art. 11.2 del RGR traslada el vencimiento que coincide con un sábado o
  con un día inhábil, y el domingo se deduce de la fecha igual que el sábado (ADR 029 §3.1): los
  dos detecta el scope. La semana completa queda probada con el viernes `|2026-01-30|`, que no se
  toca, y con el sábado `|2026-01-31|` y el domingo `|2026-02-01|`, que se trasladan al **mismo**
  `next_business_day_date` (`|2026-02-02|`). El traslado se prueba también sobre las dos fechas de
  vencimiento del art. 62.2: `|2026-06-20|` y `|2026-09-05|`, sábados, y `|2026-04-05|`,
  `|2026-07-05|` y `|2026-09-20|`, domingos.
- **Festivo que no es fin de semana** — lo declara el llamador, que es el único que conoce el
  calendario de fiestas: `|2026-01-06|` (martes) y `|2026-05-20|` (miércoles) solo se trasladan si
  el llamador los marca inhábiles.

```catala
#[test]
declaration scope Test_Art62_1_Vencimiento_Habil:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Vencimiento_Habil:
  # Art. 62.1: un vencimiento hábil —lunes 20 de abril de 2026— no se traslada.
  definition result.tax_deadline_date equals |2026-04-20|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-21|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_Art62_1_Vencimiento_Sabado_Fin_De_Enero:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Vencimiento_Sabado_Fin_De_Enero:
  # RGR 11.2: el 31 de enero de 2026 cae en sábado y el vencimiento se traslada al primer día
  # hábil siguiente, que aporta el llamador.
  definition result.tax_deadline_date equals |2026-01-31|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-02|
  assertion result.voluntary_period_end_date = |2026-02-02|
```

```catala
#[test]
declaration scope Test_Art62_1_Vencimiento_Sabado_Fin_De_Febrero:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Vencimiento_Sabado_Fin_De_Febrero:
  # RGR 11.2 con el último día de febrero de 2026, que también cae en sábado.
  definition result.tax_deadline_date equals |2026-02-28|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-02|
  assertion result.voluntary_period_end_date = |2026-03-02|
```

```catala
#[test]
declaration scope Test_Art62_1_Vencimiento_Domingo_Mismo_Habil_Que_El_Sabado:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Vencimiento_Domingo_Mismo_Habil_Que_El_Sabado:
  # RGR 11.2 (ADR 029 §3.1): el domingo 1 de febrero de 2026 es inhábil y se deduce de la fecha,
  # igual que el sábado anterior, sin que el llamador lo declare. Con el mismo
  # `next_business_day_date` que el sábado 31 de enero, las dos fechas dan el mismo vencimiento.
  definition result.tax_deadline_date equals |2026-02-01|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-02|
  assertion result.voluntary_period_end_date = |2026-02-02|
```

```catala
#[test]
declaration scope Test_Art62_1_Festivo_Declarado_Por_El_Llamador:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Festivo_Declarado_Por_El_Llamador:
  # RGR 11.2: el 6 de enero de 2026 es martes y solo se traslada si el llamador declara que es
  # inhábil, porque el calendario de fiestas no está en `sources/`.
  definition result.tax_deadline_date equals |2026-01-06|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-01-07|
  assertion result.voluntary_period_end_date = |2026-01-07|
```

```catala
#[test]
declaration scope Test_Art62_1_Viernes_Habil_Previo_Al_Sabado:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Viernes_Habil_Previo_Al_Sabado:
  # RGR 11.2: el viernes 30 de enero de 2026 no coincide con sábado ni con domingo y el llamador
  # no lo declara inhábil, así que la fecha no se toca.
  definition result.tax_deadline_date equals |2026-01-30|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-02|
  assertion result.voluntary_period_end_date = |2026-01-30|
```

```catala
#[test]
declaration scope Test_Art62_1_Domingo_Detectado_Por_El_Scope:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Domingo_Detectado_Por_El_Scope:
  # RGR 11.2 (ADR 029 §3.1): el domingo 5 de abril de 2026 no puede ser la fecha final del
  # período voluntario y se traslada aunque el llamador no lo declare inhábil.
  definition result.tax_deadline_date equals |2026-04-05|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-06|
  assertion result.voluntary_period_end_date = |2026-04-06|
```

```catala
#[test]
declaration scope Test_Art62_1_Domingo_De_Abril:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_Art62_1_Domingo_De_Abril:
  # RGR 11.2: segundo domingo del art. 62.1, el 19 de abril de 2026, que se traslada al lunes 20.
  definition result.tax_deadline_date equals |2026-04-19|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-20|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Uno_Notificacion:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Uno_Notificacion:
  # Art. 62.2 a): «entre los días uno y 15 de cada mes». Notificación el día uno: el
  # vencimiento es el día 20 del mes posterior.
  definition result.notification_received_date equals |2026-03-01|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-02|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Dos_Notificacion:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Dos_Notificacion:
  # Art. 62.2 a) un día por encima del extremo inferior: la notificación del día dos sigue en
  # el primer tramo.
  definition result.notification_received_date equals |2026-03-02|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-03|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Catorce_Notificacion:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Catorce_Notificacion:
  # Art. 62.2 a) un día por debajo del extremo superior: la notificación del día 14 sigue en
  # el primer tramo.
  definition result.notification_received_date equals |2026-03-14|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-16|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Quince_Notificacion:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Quince_Notificacion:
  # Art. 62.2 a): el día 15 es el último del primer tramo y el vencimiento es el día 20 del
  # mes posterior.
  definition result.notification_received_date equals |2026-04-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-16|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-05-20|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Dieciseis_Notificacion:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Dieciseis_Notificacion:
  # Art. 62.2 b): «entre los días 16 y último de cada mes». La notificación del día 16 ya no
  # cae en el tramo a) y el vencimiento es el día cinco del segundo mes posterior.
  definition result.notification_received_date equals |2026-04-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-17|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-06-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Veinte_Notificacion:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Veinte_Notificacion:
  # Art. 62.2 b): el día 20 de la notificación pertenece al segundo tramo, aunque sea el día
  # de vencimiento del tramo a).
  definition result.notification_received_date equals |2026-06-20|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-06-22|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-08-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Ultimo_Dia_Enero:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Ultimo_Dia_Enero:
  # Art. 62.2 b): notificación el último día de enero de 2026; el vencimiento es el día cinco
  # de marzo.
  definition result.notification_received_date equals |2026-01-31|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-02|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-03-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Ultimo_Dia_Febrero:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Ultimo_Dia_Febrero:
  # Art. 62.2 b): el último día de febrero de 2026 es el 28 y no el 30; el vencimiento es el
  # día cinco del segundo mes posterior, el 5 de abril de 2026. Es domingo, así que se traslada
  # al inmediato hábil siguiente aunque el llamador no lo declare inhábil (ADR 029 §3.1).
  definition result.notification_received_date equals |2026-02-28|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-04-06|
```

```catala
#[test]
declaration scope Test_Art62_2_Ultimo_Dia_Febrero_Domingo_Y_Festivo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Ultimo_Dia_Febrero_Domingo_Y_Festivo:
  # Art. 62.2 b) con el art. 11.2 del RGR: el mismo vencimiento del domingo 5 de abril de 2026,
  # con el lunes 6 declarado festivo por el llamador. Las dos causas de traslado llevan a la
  # fecha que entrega el llamador, que es la única que conoce el calendario de fiestas.
  definition result.notification_received_date equals |2026-02-28|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-04-07|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-04-07|
```

```catala
#[test]
declaration scope Test_Art62_2_Ultimo_Dia_Abril:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Ultimo_Dia_Abril:
  # Art. 62.2 b): el último día de abril es el 30 y el segundo mes posterior es junio.
  definition result.notification_received_date equals |2026-04-30|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-05-04|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-06-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Ultimo_Dia_Diciembre:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Ultimo_Dia_Diciembre:
  # Art. 62.2 b): la notificación del último día de 2026 vence el día cinco de febrero de
  # 2027; el cambio de año lo resuelve el calendario.
  definition result.notification_received_date equals |2026-12-31|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2027-01-04|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2027-02-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Veintinueve_Febrero_Bisiesto:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Veintinueve_Febrero_Bisiesto:
  # Art. 62.2 b) en año bisiesto: el último día de febrero de 2024 es el 29 y el segundo mes
  # posterior es abril.
  definition result.notification_received_date equals |2024-02-29|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2024-03-01|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2024-04-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Mes_Posterior_Febrero_Bisiesto:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Mes_Posterior_Febrero_Bisiesto:
  # Art. 62.2 a): el día 20 del mes posterior existe también cuando el mes posterior es el
  # febrero bisiesto de 2024.
  definition result.notification_received_date equals |2024-01-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2024-01-16|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2024-02-20|
```

```catala
#[test]
declaration scope Test_Art62_2_Cambio_De_Anio:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Cambio_De_Anio:
  # Art. 62.2 b): la notificación del día 16 de diciembre de 2026 vence el día cinco de
  # febrero de 2027.
  definition result.notification_received_date equals |2026-12-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-12-17|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2027-02-05|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Veinte_Sabado:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Veinte_Sabado:
  # Art. 62.2 a) con el art. 11.2 del RGR: la notificación del día cuatro de mayo de 2026
  # vence el día 20 de junio, que cae en sábado, y se traslada al inmediato hábil siguiente.
  definition result.notification_received_date equals |2026-05-04|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-06-22|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-06-22|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Veinte_Domingo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Veinte_Domingo:
  # Art. 62.2 a) con el art. 11.2 del RGR (ADR 029 §3.1): el día 20 del mes posterior es el
  # domingo 20 de septiembre de 2026 y se traslada al lunes, porque el domingo también es un día
  # inhábil que el scope deduce de la fecha compuesta.
  definition result.notification_received_date equals |2026-08-05|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-09-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-09-21|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Cinco_Sabado:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Cinco_Sabado:
  # Art. 62.2 b) con el art. 11.2 del RGR: la notificación del día 16 de julio de 2026 vence
  # el día cinco de septiembre, que cae en sábado, y se traslada.
  definition result.notification_received_date equals |2026-07-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-09-07|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-09-07|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Cinco_Domingo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Cinco_Domingo:
  # Art. 62.2 b): la notificación del día 16 de mayo de 2026 vence el cinco de julio, que es
  # domingo, y se traslada al inmediato hábil siguiente sin que el llamador lo declare inhábil.
  definition result.notification_received_date equals |2026-05-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-07-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-07-06|
```

```catala
#[test]
declaration scope Test_Art62_2_Dia_Veinte_Festivo_Declarado:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_Art62_2_Dia_Veinte_Festivo_Declarado:
  # Art. 62.2 a): «si éste no fuera hábil, hasta el inmediato hábil siguiente». El veinte de
  # mayo de 2026 es miércoles y se traslada porque el llamador lo declara inhábil: el traslado
  # por festivo sigue siendo suyo y el módulo no lo deduce.
  definition result.notification_received_date equals |2026-04-01|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-05-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-05-21|
```
