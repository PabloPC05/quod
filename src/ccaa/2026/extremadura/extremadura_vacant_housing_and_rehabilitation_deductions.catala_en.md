> Module Extremadura_vacant_housing_and_rehabilitation_deductions
> Using Fiscal_types

# W2-EX-06 — Deducciones para arrendadores de viviendas vacías y por rehabilitación de viviendas rurales para alquiler

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-06`; artículos: Extremadura 9 bis, Extremadura 9 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b398b3ebe4d6816720f108558fbe3134dfc9cd38e0f51b0abfa0fd3ae2549f45`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraVacantHousingLeaseDeduction:
  # Art. 9 bis.1: 100 % del rendimiento neto reducido obtenido por el arrendamiento de viviendas
  # que hayan estado en desuso, con un máximo de 1.200 euros por contribuyente.
  input net_reduced_rental_income content money
  # Art. 9 bis.1 a) a e) y 9 bis.2: vivienda situada en Extremadura, vacía y en desuso al menos
  # un año antes del contrato, destino a vivienda habitual del arrendatario, duración igual o
  # superior a tres años, no más de tres viviendas y rendimiento declarado como rendimientos del
  # capital inmobiliario.
  input requirements_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output vacant_housing_lease_deduction content money

declaration scope ExtremaduraRuralRehabilitationForLeaseDeduction:
  # Art. 9 ter.1: 15 % de las cantidades invertidas en el período impositivo en actuaciones de
  # rehabilitación de viviendas en zonas rurales para destinarlas a su alquiler.
  input rehabilitation_investment_amounts content money
  # Art. 9 ter.1.e): la deducción se calcula de forma proporcional al número de días del período
  # impositivo en el que se cumplen los requisitos.
  input qualifying_days content integer
  input period_days content integer
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal day_share content decimal
  output rural_rehabilitation_for_lease_deduction content money
```
