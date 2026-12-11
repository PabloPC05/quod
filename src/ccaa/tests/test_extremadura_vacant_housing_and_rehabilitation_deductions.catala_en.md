> Using Extremadura_vacant_housing_and_rehabilitation_deductions

# Tests de frontera — W2-EX-06. Deducción para arrendadores de viviendas vacías (art. 9 bis) y por
# rehabilitación de viviendas rurales para alquiler (art. 9 ter)

Los importes esperados están calculados a mano desde el texto refundido de la Comunidad Autónoma de
Extremadura (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`), sin ejecutar el módulo.

**Art. 9 bis: el 100 % y el máximo de 1.200 euros.** La deducción es el rendimiento neto reducido, sin
producto que redondee, acotado en 1.200 euros por contribuyente. Los tres puntos del tope son
1.199,99 euros de rendimiento (queda por debajo y se deducen íntegros), 1.200,00 (el tope exacto) y
1.200,01 (lo supera y la deducción se queda en 1.200,00). El rendimiento `$0` se prueba en `$0` y en
`$0.01`, y una base negativa de −1.000,00 euros fija que la deducción nunca es negativa (ADR 003
§4.1). Sin los requisitos de las letras a) a e) y de los apartados 2 y 4 no hay deducción aunque el
rendimiento agote el tope.

**Art. 9 ter: la base máxima de cada ejercicio y la total.** El apartado 2 fija dos topes sobre la
base: 9.040 euros «en cada ejercicio, por declaración» y 180.000 euros «total ... por contribuyente y
vivienda rehabilitada, o el importe de la rehabilitación ... si este fuera menor». Los tres puntos del
tope anual —9.039,99, 9.040,00 y 9.040,01 euros de inversión— dan 1.356,00 euros de deducción: el
primero porque el 15 % de 9.039,99 es 1.355,9985 y redondea al céntimo a 1.356,00, y el tercero
porque la base se acota antes del porcentaje. Los tres puntos del tope total —179.999,99, 180.000,00 y
180.000,01 euros— dan también 1.356,00 porque el tope anual ya muerde antes.

**Art. 9 ter: el porcentaje, los días y los importes extremos.** Una inversión de 5.000,00 euros con
el período completo da 750,00 (15 % exacto). La proporción de días del apartado 1.e) se prueba con
100 días de un período de 365: 5.000,00 × 15 % × 100/365 = 205,4794…, que redondea una sola vez a
205,48. Una fracción superior a la unidad —500 días en un período de 365— se acota en 1 y da 750,00,
y una fracción de cero días da 0,00. El importe `$0` se prueba en `$0.00` y en `$0.01` (cuyo 15 % es
0,0015 y redondea a cero), y una inversión negativa de −1.000,00 euros da 0,00 (ADR 003 §4.1). Con
`period_days` cero el divisor se acota a 1 y la fracción queda en cero, sin dividir por cero.

## Art. 9 bis. Deducción autonómica para arrendadores de viviendas vacías

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Rendimiento_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Rendimiento_Cero:
  # Importe `$0`: sin rendimiento neto reducido no hay deducción. Art. 9 bis.1.
  definition result.net_reduced_rental_income equals $0.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Rendimiento_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Rendimiento_Un_Centimo:
  # El otro extremo del importe `$0`: el 100 % de un céntimo es un céntimo. Art. 9 bis.1.
  definition result.net_reduced_rental_income equals $0.01
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Rendimiento_Negativo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Rendimiento_Negativo:
  # `negative_money`: un rendimiento de −1.000,00 es un dato fuera de dominio del llamador y la
  # deducción en cuota no puede ser negativa (ADR 003 §4.1).
  definition result.net_reduced_rental_income equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Sin_Requisitos:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Sin_Requisitos:
  # Art. 9 bis.1 a) a e), 9 bis.2 y 9 bis.4: sin la vivienda en Extremadura, sin la vacancia de un
  # año, sin el destino a vivienda habitual, con un contrato de menos de tres años, con más de tres
  # viviendas o con el rendimiento declarado fuera del capital inmobiliario no hay deducción.
  definition result.net_reduced_rental_income equals $5,000.00
  definition result.requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Por_Debajo_Del_Maximo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Por_Debajo_Del_Maximo:
  # Art. 9 bis.1: con 800,00 euros de rendimiento neto reducido, el 100 % queda por debajo del tope
  # y se deducen íntegros.
  definition result.net_reduced_rental_income equals $800.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Maximo_Menos_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Maximo_Menos_Un_Centimo:
  # `u - 0,01` del máximo de 1.200 euros: 1.199,99 euros de rendimiento se deducen íntegros.
  # Art. 9 bis.1.
  definition result.net_reduced_rental_income equals $1,199.99
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Maximo_Exacto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Maximo_Exacto:
  # `u` del máximo de 1.200 euros: el tope exacto se deduce entero. Art. 9 bis.1.
  definition result.net_reduced_rental_income equals $1,200.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Maximo_Mas_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Maximo_Mas_Un_Centimo:
  # `u + 0,01` del máximo de 1.200 euros: el céntimo que supera el tope ya no se deduce.
  # Art. 9 bis.1.
  definition result.net_reduced_rental_income equals $1,200.01
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Vacias_Rendimiento_Muy_Alto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction
scope Test_W2EX06_Coder_Vacias_Rendimiento_Muy_Alto:
  # Art. 9 bis.1: un rendimiento de 20.000,00 euros se acota en el máximo de 1.200,00 por
  # contribuyente.
  definition result.net_reduced_rental_income equals $20,000.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

## Art. 9 ter. Deducción por rehabilitación de viviendas en zonas rurales para alquiler

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Inversion_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Inversion_Cero:
  # Importe `$0`: sin cantidades invertidas no hay base. Art. 9 ter.1 y 2.
  definition result.rehabilitation_investment_amounts equals $0.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Inversion_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Inversion_Un_Centimo:
  # El otro extremo del importe `$0`: el 15 % de un céntimo es 0,0015 y redondea a cero.
  # Art. 9 ter.1.
  definition result.rehabilitation_investment_amounts equals $0.01
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Inversion_Negativa:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Inversion_Negativa:
  # `negative_money`: una inversión de −1.000,00 es un dato fuera de dominio del llamador y la
  # deducción en cuota no puede ser negativa (ADR 003 §4.1).
  definition result.rehabilitation_investment_amounts equals -$1,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Periodo_Completo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Periodo_Completo:
  # Art. 9 ter.1: 15 % de 5.000,00 euros invertidos con los requisitos cumplidos los 365 días del
  # período: 750,00.
  definition result.rehabilitation_investment_amounts equals $5,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Dias_Proporcionales:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Dias_Proporcionales:
  # Art. 9 ter.1.e): 100 días de un período de 365 prorratean la deducción:
  # 5.000,00 × 15 % × 100/365 = 205,4794…, que redondea una sola vez a 205,48.
  definition result.rehabilitation_investment_amounts equals $5,000.00
  definition result.qualifying_days equals 100
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $205.48
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Dias_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Dias_Cero:
  # Art. 9 ter.1.e): sin ningún día del período en que se cumplan los requisitos la fracción es cero
  # y la deducción también.
  definition result.rehabilitation_investment_amounts equals $5,000.00
  definition result.qualifying_days equals 0
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Dias_Fuera_Del_Periodo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Dias_Fuera_Del_Periodo:
  # 500 días de cumplimiento en un período de 365 es un dato fuera de dominio: la fracción se acota
  # en 1 (ADR 003 §3.e.2) y la deducción es el 15 % íntegro.
  definition result.rehabilitation_investment_amounts equals $5,000.00
  definition result.qualifying_days equals 500
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Divisor_Periodo_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Divisor_Periodo_Cero:
  # `zero_divisor`: con `period_days` cero el divisor se acota a 1, la fracción de días resulta
  # mayor que 1 y se acota en 1, de modo que la deducción es el 15 % de la base de 9.040,00, sin
  # dividir por cero.
  definition result.rehabilitation_investment_amounts equals $10,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 0
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Ejercicio_Menos_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Ejercicio_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima de cada ejercicio: 9.039,99 euros de inversión dan
  # 9.039,99 × 15 % = 1.355,9985, que redondea al céntimo a 1.356,00. Art. 9 ter.2.
  definition result.rehabilitation_investment_amounts equals $9,039.99
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Ejercicio_Exacta:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Ejercicio_Exacta:
  # `u` de la base máxima de cada ejercicio: el 15 % de 9.040,00 es 1.356,00 exacto. Art. 9 ter.2.
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Ejercicio_Mas_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Ejercicio_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima de cada ejercicio: la base se acota antes del porcentaje, así que
  # con 9.040,01 euros la deducción sigue siendo 1.356,00. Art. 9 ter.2.
  definition result.rehabilitation_investment_amounts equals $9,040.01
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Total_Menos_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Total_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima total por contribuyente y vivienda rehabilitada: con 179.999,99
  # euros de inversión muerde antes el tope de cada ejercicio y la deducción es 1.356,00.
  # Art. 9 ter.2.
  definition result.rehabilitation_investment_amounts equals $179,999.99
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Total_Exacta:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Total_Exacta:
  # `u` de la base máxima total: 180.000,00 euros de inversión quedan en la base de cada ejercicio
  # de 9.040,00 y dan 1.356,00. Art. 9 ter.2.
  definition result.rehabilitation_investment_amounts equals $180,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Total_Mas_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction
scope Test_W2EX06_Coder_Rehabilitacion_Base_Maxima_Total_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima total: el céntimo que supera los 180.000,00 euros no entra en la
  # base y, con el tope de cada ejercicio, la deducción sigue siendo 1.356,00. Art. 9 ter.2.
  definition result.rehabilitation_investment_amounts equals $180,000.01
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```
