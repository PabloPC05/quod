> Module Pf_objective_estimation_installment

# W4-PF-01 — Pago fraccionado trimestral en estimación objetiva (Modelo 131)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-01`; artículos: RIRPF 110.1.b), RIRPF 110.3.b), RIRPF 110.3.c)). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8fc9e4a7b31ff730194a752eced28f5951e71a41702562339f79e2a0455eafbf`) al implementar el bloque `catala`.

```catala-metadata
declaration scope PfObjectiveEstimationInstallment:
  # Art. 110.1.b) RIRPF: 4 por ciento de los rendimientos netos de la estimación objetiva, 3 por
  # ciento cuando la actividad tenga una única persona asalariada y 2 por ciento cuando no disponga
  # de personal asalariado. Si no puede determinarse ningún dato-base, el pago fraccionado consiste
  # en el 2 por ciento del volumen de ventas o ingresos del trimestre (párrafo tercero).
  input objective_estimation_net_income content money
  input objective_estimation_data_base_available content boolean
  input salaried_workers_count content integer
  input quarter_sales_or_income_volume content money
  # Art. 110.2: los porcentajes del apartado 1 se reducen en un 60 por ciento para las actividades
  # que tengan derecho a la deducción de la cuota del art. 68.4 LIRPF.
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  # Art. 110.4: porcentajes superiores a los indicados.
  input voluntary_higher_percentage content optional of decimal
  # Art. 110.3.b).1.º: retenciones e ingresos a cuenta soportados en el trimestre.
  input retentions_and_payments_on_account_for_quarter content money
  # Art. 110.3.c): cuantía de los rendimientos netos de actividades económicas del ejercicio anterior.
  input prior_year_net_income content money
  internal installment_base content money
  internal staff_based_percentage content decimal
  internal statutory_percentage content decimal
  internal percentage_after_ceuta_or_melilla_reduction content decimal
  internal applicable_percentage content decimal
  internal installment_before_deductions content money
  internal retentions_deduction content money
  internal prior_year_income_minoracion content money
  internal deduction_ceiling content money
  internal prior_year_minoracion_deduction content money
  output applicable_installment_percentage content decimal
  output installment_payment content money
  output retentions_excess_carried_forward content money
  output prior_year_minoracion_carried_forward content money
```
