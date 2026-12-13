> Module Pf_professional_activity_withholding

# W4-PF-03 — Retención sobre rendimientos de actividades profesionales: 15 por ciento y 7 por ciento de inicio (Modelo 111)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-03`; artículos: RIRPF 75.1.c), RIRPF 95.1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f5fed69e1d08c84bd781ba5a99bc530e33d362f05ce9f22f112a14f8d396a9fe`) al implementar el bloque `catala`.

```catala-metadata
declaration scope PfProfessionalActivityWithholding:
  # Art. 95.1, párrafo primero RIRPF: 15 por ciento sobre los ingresos íntegros satisfechos. El
  # tipo llega como entrada de Withholdings.FixedWithholdings (W1-18), que ya aplica la
  # reducción del 60 por ciento del párrafo final al tipo que entrega. Este scope aplica esa
  # misma reducción al 7 por ciento de inicio (0,028), porque «estos porcentajes» alcanza a
  # todos los del artículo (ADR 028 §5.3), y el párrafo primero no contiene cláusula de no
  # negatividad: `withholding_base` es `gross_income_paid` con su signo (ADR 003 §4.1;
  # ADR 028 §0).
  input gross_income_paid content money
  input withholding_rate content decimal
  # Art. 95.1, párrafo segundo: 7 por ciento en el período impositivo de inicio de la actividad y
  # en los dos siguientes, siempre que no se hubiera ejercido actividad profesional alguna en el
  # año anterior a la fecha de inicio y que la circunstancia se comunique al pagador.
  input tax_periods_since_activity_start content integer
  input professional_activity_exercised_in_year_before_start content boolean
  input start_up_conditions_communicated_to_payer content boolean
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  internal start_up_period_applies content boolean
  internal start_up_seven_percent_applies content boolean
  internal start_up_rate content decimal
  output applicable_withholding_rate content decimal
  output withholding_base content money
  output withholding_amount content money
```
