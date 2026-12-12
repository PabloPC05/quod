> Module Lgt_voluntary_period_deadlines

# W6-LGT-04 — Plazos de ingreso en período voluntario calculables con fechas: art. 62.1 y los dos tramos del art. 62.2

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-04`; artículos: LGT 62.1, LGT 62.2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3767c1d0147207b2445ac30c8651804c2599b655283d4c7f5efbe420a5243bcd`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LgtSelfAssessmentDeadline:
  # Art. 62.1: el plazo de las deudas resultantes de una autoliquidación es el que fija la normativa
  # de cada tributo, y RGR 11.2 traslada el vencimiento en sábado o día inhábil al primer día hábil
  # siguiente. El calendario de días inhábiles no está en `sources/`: lo resuelve el llamador.
  input tax_deadline_date content date
  input deadline_is_statutory_holiday content boolean
  input next_business_day_date content date
  internal deadline_falls_on_saturday content boolean
  output voluntary_period_end_date content date

declaration scope LgtAssessmentLiquidationDeadline:
  # Art. 62.2 a) y b): hasta el día 20 del mes posterior si la notificación cae entre los días uno y
  # 15, y hasta el día cinco del segundo mes posterior si cae entre el 16 y el último del mes, con el
  # traslado al día hábil siguiente de RGR 11.2.
  input notification_received_date content date
  input deadline_is_statutory_holiday content boolean
  input next_business_day_date content date
  internal notification_day content integer
  internal calendar_deadline_date content date
  internal deadline_falls_on_saturday content boolean
  output first_half_of_month_notification content boolean
  output voluntary_period_end_date content date
```
