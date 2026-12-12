> Module Navarre_business_income

# W2-NA-14 — Actividades económicas: rendimiento íntegro, neto y reducciones por irregularidad (arts. 33 y 34)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-14`; artículos: CCAA_NAVARRA 33, CCAA_NAVARRA 34). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0ad713b0e262a2217dbb16bf5fbc59a9e3d3cd86ced2504ff0f4eb7945c155bd`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreBusinessIncome:
  # Art. 33.1 y 33.2: calificación como rendimiento de actividad económica, incluido el
  # arrendamiento con persona empleada con contrato laboral y jornada completa.
  input business_income_amount content money
  input rental_with_full_time_employee content boolean
  input employee_is_spouse_or_third_degree_relative content boolean
  # Art. 34: rendimiento neto por estimación directa, con las reducciones del apartado 6.
  input deductible_expenses content money
  input generation_period_years content decimal
  input gross_income_of_irregular_income content money
  input activity_regularly_obtains_irregular_income content boolean
  input income_collected_in_installments content boolean
  # Art. 34.6.b): actividades forestales, 55 % y 65 % según el periodo de corte.
  input forest_cutting_period_years content integer
  input is_forestry_activity content boolean
  internal irregular_reduction_rate content decimal
  internal net_amount content decimal
  output business_income_before_reduction content money
  output net_business_income content money
```
