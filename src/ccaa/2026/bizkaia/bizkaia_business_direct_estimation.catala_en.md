> Module Bizkaia_business_direct_estimation
> Using Fiscal_types

# W2-BI-06 — Estimación directa normal y simplificada: gastos con cuantía, vehículos y porcentaje único (arts. 27 y 28)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-06`; artículos: Bizkaia 27, Bizkaia 28). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2e0521d4eb702dda9097d50b06cb7f1d87aebe9aac3539dd69d7984087dc9c3a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaSimplifiedDirectEstimation:
  # Art. 28.b): porcentaje único sobre la diferencia entre ingresos y gastos del año anterior
  # (20 %, 15 % o 10 % según los tramos de 35.000 y 85.000 euros de magnitud). Es un decimal en
  # [0, 1] que se aplica al tramo completo, nunca una escala progresiva.
  input previous_year_income_minus_expenses content money
  input income_and_expenses_before_simplified_deduction content money
  # Art. 28.c): ganancias y pérdidas de elementos afectos del art. 25.3.
  input affected_assets_gains_and_losses content money
  output simplified_percentage content decimal
  output simplified_net_income content money

declaration scope BizkaiaDeductibleExpensesWithAmount:
  # Art. 27 regla 4.ª: 50 % de los gastos de restauración, hostelería, viajes y desplazamientos,
  # con el límite del 5 % del volumen de ingresos de cada actividad; regalos hasta 300 euros.
  input hospitality_expenses content money
  input activity_volume_of_income content money
  input gifts_per_recipient content money
  output hospitality_and_gifts_expense content money

declaration scope BizkaiaVehicleExpenseLimits:
  # Art. 27 regla 5.ª: límites por vehículo según relevancia notoria y habitual o afectación
  # exclusiva, con la base de 30.000 euros (40.000 si es eléctrico) y prorrateo por tiempo.
  input vehicle_acquisition_cost content money
  input amortization_percentage_applied content decimal
  input exclusive_use_proven content boolean
  input electric_vehicle content boolean
  input months_of_use_in_the_year content integer
  output deductible_vehicle_expense content money
```
