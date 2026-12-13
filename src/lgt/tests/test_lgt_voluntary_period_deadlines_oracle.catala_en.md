> Using Lgt_voluntary_period_deadlines

# Tests (Oracle) — W6-LGT-04 Plazos de ingreso en período voluntario calculables con fechas: art. 62.1 y los dos tramos del art. 62.2

Oracle ciego: cada fecha esperada de este fichero está deducida a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuentes únicas: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`) para los arts. 62.1, 62.2 y 62.3, y
`sources/lgt_58_2003/2026/BOE-A-2005-14803.md` (BOE-A-2005-14803, commit
`29f6c742991b269ffbfb6d301a3172d0ed9f8a10`) para el art. 11.2 del RGR.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`c3b5bc69ecbe91093f6adf90a82ee4194b542537399bd282b62bd4c821e868a1` (la del ADR 029 §«Consecuencias»,
que sustituye a `3767c1d0…`). Los dos *scopes* del ticket son `LgtSelfAssessmentDeadline` (art. 62.1)
y `LgtAssessmentLiquidationDeadline` (art. 62.2), y todos los escenarios de este fichero se declaran
con el prefijo `Test_W6LGT04_`.

El módulo no calcula importes: no hay `money` ni `decimal` en el contrato, así que no hay redondeos,
suelos ni divisores que probar. Toda la frontera del ticket es de fechas, y la evidencia de la clase
`boundary_dates` son los finales de mes (`2026-01-31`, `2026-02-28` y `2026-06-30`) y los 29 de
febrero bisiestos (`2024-02-29` y `2028-02-29`).

**El fin de semana entero se traslada, no solo el sábado.** El RGR 11.2 dice «un sábado **o un día
inhábil**» y el art. 62.2 dice «si éste no fuera hábil, hasta el inmediato hábil siguiente»; el
domingo es inhábil y se deduce de la fecha, igual que el sábado, sin ningún calendario externo
(ADR 029 §3.1, que enmienda el ADR 018 §11.3). Por eso **ningún escenario de este fichero admite un
domingo como fecha final del período voluntario**: los tres vencimientos en domingo que el intento
anterior daba por buenos (`2026-04-05`, `2026-09-20` y `2026-04-19`) esperan ahora el primer día
hábil siguiente que entrega el llamador en `next_business_day_date` (ADR 029 §3.5). El interno que
lo resuelve se llama `deadline_falls_on_weekend` en los dos *scopes*.

Aritmética de días de la semana usada en todo el fichero (calendario gregoriano, año natural):

| Fecha | Día |
| :--- | :--- |
| `2026-01-01`, `2026-01-15` | jueves |
| `2024-03-01`, `2024-04-05`, `2026-01-16`, `2026-02-20`, `2026-03-06`, `2026-03-20`, `2026-04-17`, `2026-05-01`, `2027-02-05` | viernes |
| `2026-01-31`, `2026-02-28`, `2026-04-18`, `2026-05-16`, `2026-06-20`, `2026-08-15`, `2026-09-05`, `2026-10-31`, `2026-12-05` | sábado |
| `2026-02-01`, `2026-03-15`, `2026-04-05`, `2026-04-19`, `2026-07-05`, `2026-09-20` | domingo |
| `2024-04-08`, `2026-02-02`, `2026-02-23`, `2026-03-23`, `2026-04-06`, `2026-04-20`, `2026-06-22`, `2026-07-06`, `2026-07-20`, `2026-09-07`, `2026-09-21`, `2026-12-07`, `2027-02-08` | lunes |
| `2024-02-29`, `2026-03-05`, `2026-07-16`, `2026-08-06`, `2027-01-21`, `2028-04-06` | jueves |
| `2026-06-30`, `2026-10-20`, `2026-12-15`, `2028-02-29` | martes |
| `2026-04-22`, `2026-08-05`, `2026-10-21`, `2026-12-16`, `2027-01-20`, `2028-04-05` | miércoles |

Las fechas que fijan la frontera de la semana completa son del mismo año y de la misma semana: el
viernes `2026-04-17`, el sábado `2026-04-18` y el domingo `2026-04-19`, con el lunes `2026-04-20`
como primer día hábil de los dos últimos.

## 0. Texto fijado que se aplica

```text
1\. Las deudas tributarias resultantes de una autoliquidación deberán pagarse en los plazos que establezca la normativa de cada tributo.
```

```text
2\. En el caso de deudas tributarias resultantes de liquidaciones practicadas por la Administración, el pago en período voluntario deberá hacerse en los siguientes plazos:

a) Si la notificación de la liquidación se realiza entre los días uno y 15 de cada mes, desde la fecha de recepción de la notificación hasta el día 20 del mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

b) Si la notificación de la liquidación se realiza entre los días 16 y último de cada mes, desde la fecha de recepción de la notificación hasta el día cinco del segundo mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.
```

```text
2\. Si el vencimiento de cualquier plazo coincide con un sábado o un día inhábil, quedará trasladado al primer día hábil siguiente.
```

```text
3\. El pago en período voluntario de las deudas de notificación colectiva y periódica que no tengan establecido otro plazo en sus normas reguladoras deberá efectuarse en el período comprendido entre el día uno de septiembre y el 20 de noviembre o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

La Administración tributaria competente podrá modificar el plazo señalado en el párrafo anterior siempre que dicho plazo no sea inferior a dos meses.
```

El art. 62.3 se transcribe aquí solo para dejar constancia de que está **fuera** de la interfaz
congelada: sus dos párrafos no tienen entrada ni salida en ninguno de los dos *scopes* de este ticket
y ningún escenario de este fichero los ejerce.

## 1. `LgtSelfAssessmentDeadline` — art. 62.1 con el traslado del RGR 11.2

El art. 62.1 no fija ninguna fecha: «deberán pagarse en los plazos que establezca la normativa de cada
tributo». La LGT, por tanto, no aporta ningún umbral propio y el *scope* recibe la fecha que fija esa
otra normativa en `tax_deadline_date`. Lo único que añade el derecho positivo es el art. 11.2 del
RGR: «si el vencimiento de cualquier plazo coincide con un sábado o un día inhábil, quedará trasladado
al primer día hábil siguiente». De los dos supuestos que nombra ese inciso, el módulo deduce por sí
mismo el fin de semana completo —sábado y domingo, `deadline_falls_on_weekend`—, porque la posición de
un día en la semana es aritmética de fechas; le quedan al llamador el resto de días inhábiles, que son
los festivos (`deadline_is_statutory_holiday`), y la fecha del primer día hábil siguiente
(`next_business_day_date`), que es un dato del calendario administrativo (ADR 029 §3.1).

De ahí, la tabla completa de resultados para el *scope*:

| `tax_deadline_date` | día | `deadline_is_statutory_holiday` | `next_business_day_date` | `voluntary_period_end_date` esperado | lectura |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-04-17` | viernes | `false` | `2026-04-20` | `2026-04-17` | viernes hábil: RGR 11.2 no actúa |
| `2026-04-18` | sábado | `false` | `2026-04-20` | `2026-04-20` | «coincide con un sábado»: se traslada |
| `2026-04-19` | domingo | `false` | `2026-04-20` | `2026-04-20` | «o un día inhábil»: el domingo se deduce de la fecha |
| `2026-04-20` | lunes | `false` | `2026-04-21` | `2026-04-20` | ni sábado ni domingo ni festivo: no actúa |
| `2026-04-20` | lunes | `true` | `2026-04-21` | `2026-04-21` | festivo: se traslada aunque sea lunes |
| `2026-04-18` | sábado | `true` | `2026-04-20` | `2026-04-20` | dos causas, un solo traslado: no se suman días |
| `2026-04-19` | domingo | `true` | `2026-04-20` | `2026-04-20` | dos causas, un solo traslado |
| `2026-04-18` | sábado | `false` | `2026-04-22` | `2026-04-22` | el «primer día hábil siguiente» lo pone el llamador tal cual |
| `2026-12-15` | martes | `false` | `2026-12-16` | `2026-12-15` | martes hábil: el booleano del festivo no inventa traslados |
| `2026-12-15` | martes | `true` | `2026-12-16` | `2026-12-16` | festivo declarado en martes: lo traslada el llamador |
| `2026-01-31` | sábado | `false` | `2026-02-02` | `2026-02-02` | fin de mes: el 1 de febrero es domingo, el hábil es el 2 |
| `2024-02-29` | jueves | `false` | `2024-03-01` | `2024-02-29` | 29 de febrero bisiesto hábil: no se toca |
| `2024-02-29` | jueves | `true` | `2024-03-01` | `2024-03-01` | 29 de febrero bisiesto inhábil: se traslada |
| `2028-02-29` | martes | `false` | `2028-03-01` | `2028-02-29` | segundo bisiesto: el 29 existe y es hábil |

Ningún caso de este *scope* produce un importe, así que la frontera `$0`/`$0.01` de `AGENTS.md` §3 no
tiene aquí referente: la frontera es de fechas y son los finales de mes y los 29 de febrero.

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Business_Day:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Business_Day:
  # Art. 62.1 + RGR 11.2: vencimiento del lunes 20 de abril de 2026, día hábil y no sábado.
  definition result.tax_deadline_date equals |2026-04-20|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-21|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Friday_Not_Moved:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Friday_Not_Moved:
  # Frontera inferior de la semana, extremo que no se traslada: el viernes 17 de abril de 2026 es
  # hábil y no es fin de semana, así que RGR 11.2 no actúa aunque next_business_day_date venga
  # rellena con el lunes 20.
  definition result.tax_deadline_date equals |2026-04-17|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-20|
  assertion result.voluntary_period_end_date = |2026-04-17|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Saturday:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Saturday:
  # RGR 11.2 «coincide con un sábado»: el 18 de abril de 2026 es sábado, el 20 es lunes. Comparte
  # next_business_day_date con el domingo siguiente: misma semana, mismo día hábil, mismo resultado.
  definition result.tax_deadline_date equals |2026-04-18|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-20|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Sunday_Weekend:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Sunday_Weekend:
  # RGR 11.2 «o un día inhábil» y ADR 029 §3.1: el domingo 19 de abril de 2026 no necesita que el
  # llamador lo declare, porque el módulo lo deduce de la fecha con Date.day_of_week. Un domingo no
  # puede ser la fecha final del período voluntario. Mismo next_business_day_date que el sábado 18.
  definition result.tax_deadline_date equals |2026-04-19|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-20|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Statutory_Holiday_On_Monday:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Statutory_Holiday_On_Monday:
  # RGR 11.2 «o un día inhábil»: el lunes 20 de abril de 2026 es inhábil por calendario.
  definition result.tax_deadline_date equals |2026-04-20|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-04-21|
  assertion result.voluntary_period_end_date = |2026-04-21|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Saturday_And_Holiday:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Saturday_And_Holiday:
  # Sábado e inhábil a la vez: el traslado es uno solo, no dos.
  definition result.tax_deadline_date equals |2026-04-18|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-04-20|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Next_Business_Day_Is_Verbatim:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Next_Business_Day_Is_Verbatim:
  # «el primer día hábil siguiente» es un dato del calendario administrativo: el módulo no
  # calcula días, copia la fecha que le da el llamador (aquí, el miércoles 22).
  definition result.tax_deadline_date equals |2026-04-18|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-22|
  assertion result.voluntary_period_end_date = |2026-04-22|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Sunday_Flagged:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Sunday_Flagged:
  # Dos causas para el mismo traslado: el domingo 19 de abril de 2026 es fin de semana y además el
  # llamador lo declara inhábil por calendario. RGR 11.2 traslada una vez, no dos.
  definition result.tax_deadline_date equals |2026-04-19|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-04-20|
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Tuesday_Business_Day:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Tuesday_Business_Day:
  # Control del par anterior: el martes 15 de diciembre de 2026 es hábil y el booleano del festivo
  # está a falso, así que la fecha se publica tal cual aunque next_business_day_date venga rellena.
  definition result.tax_deadline_date equals |2026-12-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-12-16|
  assertion result.voluntary_period_end_date = |2026-12-15|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Tuesday_Statutory_Holiday:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Tuesday_Statutory_Holiday:
  # ADR 029 §3.5: el traslado por festivo sigue siendo del llamador. El martes 15 de diciembre de
  # 2026 no es fin de semana y el módulo no puede deducir que sea inhábil: lo declara el llamador
  # con deadline_is_statutory_holiday y la fecha final pasa a ser el miércoles 16 que él entrega.
  # Es la prueba de que el campo no se ha quedado vacío de sentido al detectar ya el domingo.
  definition result.tax_deadline_date equals |2026-12-15|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-12-16|
  assertion result.voluntary_period_end_date = |2026-12-16|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_End_Of_Month_Saturday:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_End_Of_Month_Saturday:
  # Fin de mes en sábado: 31 de enero de 2026. El domingo 1 de febrero de 2026 tampoco es hábil,
  # así que el primer día hábil siguiente es el lunes 2 de febrero (lo aporta el llamador).
  definition result.tax_deadline_date equals |2026-01-31|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-02|
  assertion result.voluntary_period_end_date = |2026-02-02|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Leap_Day_Business_Day:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Leap_Day_Business_Day:
  # 29 de febrero de 2024 (bisiesto) es jueves: hábil, sin traslado.
  definition result.tax_deadline_date equals |2024-02-29|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2024-03-01|
  assertion result.voluntary_period_end_date = |2024-02-29|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Leap_Day_Statutory_Holiday:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Leap_Day_Statutory_Holiday:
  # 29 de febrero de 2024 declarado inhábil: se traslada al viernes 1 de marzo de 2024.
  definition result.tax_deadline_date equals |2024-02-29|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2024-03-01|
  assertion result.voluntary_period_end_date = |2024-03-01|
```

```catala
#[test]
declaration scope Test_W6LGT04_Self_Deadline_Leap_Day_2028_Business_Day:
  output result scope Lgt_voluntary_period_deadlines.LgtSelfAssessmentDeadline

scope Test_W6LGT04_Self_Deadline_Leap_Day_2028_Business_Day:
  # 2028 también es bisiesto: el 29 de febrero de 2028 es martes y hábil.
  definition result.tax_deadline_date equals |2028-02-29|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2028-03-01|
  assertion result.voluntary_period_end_date = |2028-02-29|
```

## 2. `LgtAssessmentLiquidationDeadline` — los dos tramos del art. 62.2

El art. 62.2 parte por el **día de la notificación** y no por el de la deuda: los días uno a 15 son el
primer tramo y los días 16 al último del mes el segundo. Los dos tramos son excluyentes y se tocan en
la frontera 15/16, que es donde se prueba la partición:

| Tramo | Día de la notificación | Vencimiento |
| :--- | :--- | :--- |
| a) | entre los días uno y 15, ambos incluidos | día 20 del mes posterior |
| b) | entre los días 16 y el último del mes, ambos incluidos | día cinco del segundo mes posterior |

El traslado del segundo inciso de cada letra («o, si éste no fuera hábil, hasta el inmediato hábil
siguiente») se aplica **al vencimiento calculado**, no a la notificación: si el 20 del mes posterior o
el 5 del segundo mes posterior caen en sábado, en domingo o en un festivo, la fecha se traslada. En
este *scope* el módulo deduce por sí mismo el fin de semana completo —sábado y domingo, sobre la fecha
que él mismo compone— y el llamador declara los festivos y el primer día hábil siguiente, igual que en
el art. 62.1 (ADR 029 §3.1 y §3.4).

El «último día del mes» del tramo b) es el que tenga el mes de la notificación: 31 en enero, 30 en
junio, 28 en febrero de 2026 y 29 en febrero de 2024 y de 2028. Se prueban los cuatro.

| `notification_received_date` | día | tramo | mes de vencimiento | día de vencimiento | día de la semana | `deadline_is_statutory_holiday` | `next_business_day_date` | `first_half_of_month_notification` | `voluntary_period_end_date` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-01-01` | 1 | a | febrero de 2026 | 20 | viernes | `false` | `2026-02-23` | `true` | `2026-02-20` |
| `2026-01-15` | 15 | a | febrero de 2026 | 20 | viernes | `false` | `2026-02-23` | `true` | `2026-02-20` |
| `2026-01-16` | 16 | b | marzo de 2026 | 5 | jueves | `false` | `2026-03-06` | `false` | `2026-03-05` |
| `2026-01-31` | 31 (último) | b | marzo de 2026 | 5 | jueves | `false` | `2026-03-06` | `false` | `2026-03-05` |
| `2026-02-15` | 15 | a | marzo de 2026 | 20 | viernes | `false` | `2026-03-23` | `true` | `2026-03-20` |
| `2026-02-28` | 28 (último, no bisiesto) | b | abril de 2026 | 5 | domingo | `false` | `2026-04-06` | `false` | `2026-04-06` |
| `2026-03-15` | 15 | a | abril de 2026 | 20 | lunes | `false` | `2026-04-21` | `true` | `2026-04-20` |
| `2026-05-01` | 1 | a | junio de 2026 | 20 | sábado | `false` | `2026-06-22` | `true` | `2026-06-22` |
| `2026-05-16` | 16 | b | julio de 2026 | 5 | domingo | `true` | `2026-07-06` | `false` | `2026-07-06` |
| `2026-06-30` | 30 (último) | b | agosto de 2026 | 5 | miércoles | `false` | `2026-08-06` | `false` | `2026-08-05` |
| `2026-07-16` | 16 | b | septiembre de 2026 | 5 | sábado | `false` | `2026-09-07` | `false` | `2026-09-07` |
| `2026-08-01` | 1 | a | septiembre de 2026 | 20 | domingo | `false` | `2026-09-21` | `true` | `2026-09-21` |
| `2026-08-15` | 15 | a | septiembre de 2026 | 20 | domingo | `true` | `2026-09-21` | `true` | `2026-09-21` |
| `2026-09-01` | 1 | a | octubre de 2026 | 20 | martes | `false` | `2026-10-21` | `true` | `2026-10-20` |
| `2026-09-01` | 1 | a | octubre de 2026 | 20 | martes | `true` | `2026-10-21` | `true` | `2026-10-21` |
| `2026-10-20` | 20 | b | diciembre de 2026 | 5 | sábado | `false` | `2026-12-07` | `false` | `2026-12-07` |
| `2026-12-15` | 15 | a | enero de 2027 | 20 | miércoles | `false` | `2027-01-21` | `true` | `2027-01-20` |
| `2026-12-16` | 16 | b | febrero de 2027 | 5 | viernes | `false` | `2027-02-08` | `false` | `2027-02-05` |
| `2024-02-29` | 29 (último, bisiesto) | b | abril de 2024 | 5 | viernes | `false` | `2024-04-08` | `false` | `2024-04-05` |
| `2028-02-29` | 29 (último, bisiesto) | b | abril de 2028 | 5 | miércoles | `false` | `2028-04-06` | `false` | `2028-04-05` |

Cómo se calcula cada fecha, a mano:

1. `2026-01-01` → día 1, tramo a) → mes posterior febrero de 2026 → día 20, que es viernes: `2026-02-20`.
2. `2026-01-15` → día 15, todavía tramo a) → `2026-02-20`. El 15 es el último día del primer tramo.
3. `2026-01-16` → día 16, ya tramo b) → segundo mes posterior marzo de 2026 → día 5, jueves: `2026-03-05`.
4. `2026-01-31` → último día de enero, tramo b) → marzo → `2026-03-05`.
5. `2026-02-15` → tramo a) → marzo de 2026, día 20 viernes: `2026-03-20`.
6. `2026-02-28` → último día de febrero de 2026 (no bisiesto), tramo b) → abril de 2026, día 5, que es
   domingo: el módulo lo deduce del calendario y el primer día hábil que da el llamador es el lunes
   `2026-04-06`. El booleano del festivo está a `false` a propósito: el domingo solo ya traslada.
7. `2026-03-15` → tramo a) → abril de 2026, día 20 lunes: `2026-04-20`.
8. `2026-05-01` → tramo a) → junio de 2026, día 20 sábado: el módulo lo detecta y el primer día hábil
   siguiente es el lunes `2026-06-22`.
9. `2026-05-16` → tramo b) → julio de 2026, día 5 domingo: fin de semana y además declarado inhábil,
   un solo traslado, lunes `2026-07-06`.
10. `2026-06-30` → último día de junio, tramo b) → agosto de 2026, día 5 miércoles: `2026-08-05`.
11. `2026-07-16` → tramo b) → septiembre de 2026, día 5 sábado: lunes `2026-09-07`.
12. `2026-08-01` → tramo a) → septiembre de 2026, día 20 domingo, sin declarar inhábil: el domingo es
    inhábil por sí mismo, así que el esperado es el lunes `2026-09-21` y no el propio día 20 (ADR 029
    §3.1; es el escenario que el intento anterior daba por bueno).
13. `2026-08-15` → día 15, tramo a) → `2026-09-20`, que es domingo, aquí además declarado inhábil:
    lunes `2026-09-21`, un solo traslado.
14. `2026-09-01` → tramo a) → octubre de 2026, día 20 martes. Con el booleano a `false` el martes es
    hábil y la fecha final es `2026-10-20`; con el booleano a `true` el llamador declara el festivo y
    el esperado es el miércoles `2026-10-21` que él entrega. El módulo no deduce festivos.
15. `2026-10-20` → día 20, tramo b) → segundo mes posterior diciembre de 2026, día 5 sábado: lunes
    `2026-12-07`.
16. `2026-12-15` → tramo a) → enero de 2027, día 20 miércoles: `2027-01-20` (el plazo cruza el año).
17. `2026-12-16` → tramo b) → febrero de 2027, día 5 viernes: `2027-02-05`.
18. `2024-02-29` → último día de febrero de 2024 (bisiesto), tramo b) → abril de 2024, día 5 viernes:
    `2024-04-05`.
19. `2028-02-29` → último día de febrero de 2028 (bisiesto), tramo b) → abril de 2028, día 5 miércoles:
    `2028-04-05`.

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_1_First_Tramo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_1_First_Tramo:
  # Art. 62.2 a) con la notificación en el extremo inferior del tramo, día 1: hasta el día 20
  # del mes posterior, 20 de febrero de 2026, que es viernes y hábil.
  definition result.notification_received_date equals |2026-01-01|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-23|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-02-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_15_Last_Of_First_Tramo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_15_Last_Of_First_Tramo:
  # Art. 62.2 a) «entre los días uno y 15»: el 15 sigue en el primer tramo, día 20 de febrero.
  definition result.notification_received_date equals |2026-01-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-02-23|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-02-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_16_First_Of_Second_Tramo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_16_First_Of_Second_Tramo:
  # Art. 62.2 b) «entre los días 16 y último»: el 16 ya es segundo tramo, día cinco del segundo
  # mes posterior, 5 de marzo de 2026, jueves.
  definition result.notification_received_date equals |2026-01-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-03-05|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Last_Day_Of_31_Day_Month:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Last_Day_Of_31_Day_Month:
  # «último de cada mes»: 31 de enero de 2026 (sábado, y da igual el día de la notificación),
  # segundo mes posterior marzo, día 5 jueves.
  definition result.notification_received_date equals |2026-01-31|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-03-05|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_15_February:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_15_February:
  # Notificación el 15 de febrero de 2026, tramo a): día 20 del mes posterior, marzo, viernes.
  definition result.notification_received_date equals |2026-02-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-03-23|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-03-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Last_Day_Of_February_Non_Leap_Sunday:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Last_Day_Of_February_Non_Leap_Sunday:
  # Último día de febrero de 2026 (28, no bisiesto), tramo b) → 5 de abril de 2026, domingo: el
  # módulo compone la fecha con Date.of_year_month_day y ve que es domingo, así que se traslada al
  # lunes 6 de abril aunque el llamador no lo declare inhábil (el booleano está a false). Es el
  # tercer domingo que el intento anterior daba por bueno.
  definition result.notification_received_date equals |2026-02-28|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-04-06|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_15_March:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_15_March:
  # Tramo a) con el día 20 del mes posterior en lunes: 20 de abril de 2026.
  definition result.notification_received_date equals |2026-03-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-04-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-04-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_20_On_Saturday:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_20_On_Saturday:
  # Notificación el 1 de mayo de 2026, tramo a) → 20 de junio de 2026, sábado: el módulo lo
  # detecta y el primer día hábil siguiente es el lunes 22 de junio.
  definition result.notification_received_date equals |2026-05-01|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-06-22|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-06-22|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_5_On_Sunday_Holiday:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_5_On_Sunday_Holiday:
  # Notificación el 16 de mayo de 2026, tramo b) → 5 de julio de 2026, domingo: inhábil
  # declarado, se traslada al lunes 6 de julio.
  definition result.notification_received_date equals |2026-05-16|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-07-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-07-06|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Last_Day_Of_June:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Last_Day_Of_June:
  # Fin de mes de 30 días: 30 de junio de 2026, tramo b) → 5 de agosto de 2026, miércoles.
  definition result.notification_received_date equals |2026-06-30|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-08-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-08-05|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_5_On_Saturday:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_5_On_Saturday:
  # Notificación el 16 de julio de 2026, tramo b) → 5 de septiembre de 2026, sábado: el domingo 6
  # tampoco es hábil, así que el primer día hábil siguiente es el lunes 7 de septiembre.
  definition result.notification_received_date equals |2026-07-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-09-07|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-09-07|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_20_On_Sunday_Weekend:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_20_On_Sunday_Weekend:
  # Notificación el 1 de agosto de 2026, tramo a) → 20 de septiembre de 2026, domingo. ADR 029
  # §3.1: el domingo es inhábil y se deduce de la fecha, así que no puede ser la fecha final del
  # período voluntario aunque el llamador no lo declare; el esperado es el lunes 21 que él entrega
  # por next_business_day_date. Es el domingo que el intento anterior daba por bueno.
  definition result.notification_received_date equals |2026-08-01|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-09-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-09-21|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_20_On_Sunday_Holiday:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_20_On_Sunday_Holiday:
  # El mismo 20 de septiembre de 2026, ahora declarado además inhábil: dos causas, un solo traslado,
  # lunes 21.
  definition result.notification_received_date equals |2026-08-15|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-09-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-09-21|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Tuesday_Business_Day:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Tuesday_Business_Day:
  # Notificación el 1 de septiembre de 2026, tramo a) → día 20 del mes posterior, octubre, que es
  # martes. Hábil y sin declarar festivo: la fecha se publica tal cual aunque next_business_day_date
  # venga rellena.
  definition result.notification_received_date equals |2026-09-01|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-10-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-10-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Tuesday_Statutory_Holiday:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Tuesday_Statutory_Holiday:
  # El mismo martes 20 de octubre de 2026, declarado inhábil por el llamador: el módulo no deduce
  # festivos y el traslado lo aporta él (miércoles 21). Es la prueba de que el booleano no se ha
  # quedado vacío de sentido al detectar ya el módulo el domingo (ADR 029 §3.5).
  definition result.notification_received_date equals |2026-09-01|
  definition result.deadline_is_statutory_holiday equals true
  definition result.next_business_day_date equals |2026-10-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2026-10-21|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Day_20_Second_Tramo_To_December:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Day_20_Second_Tramo_To_December:
  # Notificación el día 20 (ya segundo tramo) de octubre de 2026 → 5 de diciembre de 2026,
  # sábado: se traslada al lunes 7 de diciembre.
  definition result.notification_received_date equals |2026-10-20|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2026-12-07|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2026-12-07|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Year_Rollover_First_Tramo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Year_Rollover_First_Tramo:
  # Notificación el 15 de diciembre de 2026, tramo a) → 20 de enero de 2027, miércoles.
  definition result.notification_received_date equals |2026-12-15|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2027-01-21|
  assertion result.first_half_of_month_notification = true
  assertion result.voluntary_period_end_date = |2027-01-20|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Year_Rollover_Second_Tramo:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Year_Rollover_Second_Tramo:
  # Notificación el 16 de diciembre de 2026, tramo b) → el segundo mes posterior es febrero de
  # 2027: día 5, viernes.
  definition result.notification_received_date equals |2026-12-16|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2027-02-08|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2027-02-05|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Leap_Day_2024_Last_Of_Month:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Leap_Day_2024_Last_Of_Month:
  # 29 de febrero de 2024 es el último día de ese febrero bisiesto: tramo b) → 5 de abril de
  # 2024, viernes, hábil.
  definition result.notification_received_date equals |2024-02-29|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2024-04-08|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2024-04-05|
```

```catala
#[test]
declaration scope Test_W6LGT04_Liquidation_Leap_Day_2028_Last_Of_Month:
  output result scope Lgt_voluntary_period_deadlines.LgtAssessmentLiquidationDeadline

scope Test_W6LGT04_Liquidation_Leap_Day_2028_Last_Of_Month:
  # 29 de febrero de 2028, también último día de febrero → 5 de abril de 2028, miércoles.
  definition result.notification_received_date equals |2028-02-29|
  definition result.deadline_is_statutory_holiday equals false
  definition result.next_business_day_date equals |2028-04-06|
  assertion result.first_half_of_month_notification = false
  assertion result.voluntary_period_end_date = |2028-04-05|
```

## 3. Umbrales del ticket y su evidencia

Los seis umbrales del backlog, con el escenario que los fija y el artículo del que salen:

| Umbral | Escenarios | Artículo |
| :--- | :--- | :--- |
| día uno | `Test_W6LGT04_Liquidation_Day_1_First_Tramo`, `Test_W6LGT04_Liquidation_Day_20_On_Saturday`, `Test_W6LGT04_Liquidation_Tuesday_Business_Day` | 62.2 a) «entre los días uno y 15 de cada mes» |
| día 15 | `Test_W6LGT04_Liquidation_Day_15_Last_Of_First_Tramo`, `Test_W6LGT04_Liquidation_Day_15_February`, `Test_W6LGT04_Liquidation_Day_15_March`, `Test_W6LGT04_Liquidation_Day_20_On_Sunday_Holiday` | 62.2 a) último día del primer tramo |
| día 16 | `Test_W6LGT04_Liquidation_Day_16_First_Of_Second_Tramo`, `Test_W6LGT04_Liquidation_Day_5_On_Sunday_Holiday`, `Test_W6LGT04_Liquidation_Day_5_On_Saturday`, `Test_W6LGT04_Liquidation_Year_Rollover_Second_Tramo` | 62.2 b) primer día del segundo tramo |
| día 20 | `Test_W6LGT04_Liquidation_Day_20_On_Saturday`, `Test_W6LGT04_Liquidation_Day_20_On_Sunday_Weekend`, `Test_W6LGT04_Liquidation_Day_20_On_Sunday_Holiday`, `Test_W6LGT04_Liquidation_Tuesday_Business_Day`, `Test_W6LGT04_Liquidation_Tuesday_Statutory_Holiday`, `Test_W6LGT04_Liquidation_Year_Rollover_First_Tramo` | 62.2 a) «hasta el día 20 del mes posterior» |
| día cinco | `Test_W6LGT04_Liquidation_Day_16_First_Of_Second_Tramo`, `Test_W6LGT04_Liquidation_Day_5_On_Sunday_Holiday`, `Test_W6LGT04_Liquidation_Day_5_On_Saturday`, `Test_W6LGT04_Liquidation_Day_20_Second_Tramo_To_December` | 62.2 b) «hasta el día cinco del segundo mes posterior» |
| último día del mes | `Test_W6LGT04_Liquidation_Last_Day_Of_31_Day_Month` (31), `Test_W6LGT04_Liquidation_Last_Day_Of_June` (30), `Test_W6LGT04_Liquidation_Last_Day_Of_February_Non_Leap_Sunday` (28), `Test_W6LGT04_Liquidation_Leap_Day_2024_Last_Of_Month` (29), `Test_W6LGT04_Liquidation_Leap_Day_2028_Last_Of_Month` (29) | 62.2 b) «y último de cada mes» |

Los umbrales de este ticket son días del calendario, no importes, así que la frontera
`u-0.01`/`u`/`u+0.01` de `AGENTS.md` §3 no tiene aquí un importe al que aplicarse y se traduce al día
anterior y al día siguiente del umbral que la ley nombra. La partición que la ley sí gradúa es la del
día de la notificación, y su frontera es **15/16**, probada con los dos literales en el mismo enero de
2026; los otros dos umbrales —el día 20 y el día cinco— los fija la ley como fecha de vencimiento y lo
que varía en los escenarios es el día de la semana en que caen, no el número del día. El último día
del mes se prueba en sus cuatro largos posibles: 31, 30, 28 y 29.

La única clase de entrada declarada es `boundary_dates`, y su evidencia son los finales de mes
(`2026-01-31`, `2026-02-28` y `2026-06-30`) y los 29 de febrero de año bisiesto (`2024-02-29` y
`2028-02-29`, ambos usados dos veces, en el art. 62.1 y en el art. 62.2). El ticket no declara
`negative_money`, `zero_divisor` ni `empty_and_singleton_list` y el contrato no tiene ni importes, ni
listas, ni divisores: no hay entrada donde esas clases se puedan dar.

## 4. Excepciones y prelación

El texto de los arts. 62.1 y 62.2 no tiene ninguna excepción con nombre: no hay «salvo», ni «no
obstante», ni remisión que haga prevalecer un apartado sobre otro, así que la implementación no debe
tener ningún `label` ni ninguna cadena de `exception` y estos tests no los ejercen. La única
prelación que el texto sí contiene es la partición del art. 62.2 por el día de la notificación: los
dos tramos son excluyentes y se tocan en la frontera 15/16, probada en
`Test_W6LGT04_Liquidation_Day_15_Last_Of_First_Tramo` y
`Test_W6LGT04_Liquidation_Day_16_First_Of_Second_Tramo`, con `first_half_of_month_notification` como
testigo de la rama aplicada.

La segunda prelación es la del art. 62.1 frente al RGR 11.2: la LGT no fija plazo y el reglamento
solo añade el traslado, de modo que el módulo nunca puede inventar una fecha para una autoliquidación.
`Test_W6LGT04_Self_Deadline_Next_Business_Day_Is_Verbatim` lo fija: la fecha de traslado se copia,
no se calcula.

## 5. Dudas que este fichero deja abiertas

D1. El nombre de `deadline_is_statutory_holiday` sigue hablando de «festivo» y no de «día inhábil»,
aunque ya no cubra el fin de semana: desde el ADR 029 §3.1 el campo es exactamente eso, el inhábil
que no es sábado ni domingo, y el módulo deduce el fin de semana completo con
`deadline_falls_on_weekend`. Queda como duda documental (`baja`): una entrada del glosario que fije
esa lectura, o un nombre como `deadline_is_non_weekend_holiday`, evitaría la lectura vieja. No cambia
ningún resultado y no necesita ADR.

D2. El art. 62.2 a) y b) dicen «si éste no fuera hábil» y el art. 62.1 no dice nada sobre el traslado:
la interfaz aplica el RGR 11.2 también al 62.1 por decisión del Planner. Los escenarios del art. 62.1
prueban esa lectura; si se prefiere la lectura estricta (solo el 62.2 traslada), el art. 62.1 de este
fichero habría que rehacerlo entero.

D3. `next_business_day_date` es una fecha que aporta el llamador y el módulo no la valida: si llega
igual o anterior al vencimiento, la fecha final sale sin trasladar o hacia atrás y la interfaz no
tiene entrada para detectarlo. Es una precondición del contrato (ADR 003 §4.4), no un supuesto
regulado, y por eso ningún escenario la ejercita.
