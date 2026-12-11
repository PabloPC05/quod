> Using Valencia_electric_vehicle_deduction

# Tests de frontera — W2-CV-19. Deducción por adquisición de vehículos eléctricos nuevos (art. 4.Uno.y de la Ley 13/1997)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

La deducción es el 10 por 100 de las cantidades destinadas a la adquisición, con la base acotada por la
base máxima legal: el importe máximo subvencionable de cada tipo de vehículo incrementado en un 10 por
100 y minorado en la parte financiada con subvenciones o ayudas públicas. La frontera del 10 por 100 se
prueba por los dos lados que el texto permite: el tipo exacto (10 por 100 de lo destinado) y el
incremento del 10 por 100 sobre el importe subvencionable, con la base en `$1,099.99`, `$1,100.00` y
`$1,100.01` cuando el máximo subvencionable es de `$1,000.00` y la subvención nula. El `$0` se prueba en
`$0` y en `$0.01`: el 10 por 100 de un céntimo son 0,001 euros, que redondean a `$0`, y la salida nunca
es negativa.

La clase de entrada del ticket, `negative_money`, se cubre con un importe destinado negativo, un máximo
subvencionable negativo y un coeficiente negativo, todos fuera de dominio, más las cotas `> -$0.01`
sobre la salida: el céntimo negativo más próximo a cero que admite `money` con dos decimales, de modo
que «> -$0.01» es exactamente «no es negativo» (ADR 003 §4.1).

## 1. El 10 por 100 del importe destinado

```catala
#[test]
declaration scope Test_W2CV19_Coder_Diez_Por_Ciento_Exacto:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Diez_Por_Ciento_Exacto:
  # Art. 4.Uno.y): «El 10 % de las cantidades destinadas ... a la adquisición de vehículos nuevos».
  # Con 20.000,00 euros destinados y una base máxima de 27.500,00 euros (25.000,00 incrementados en
  # un 10 por 100) el mínimo es el importe destinado y la deducción, 2.000,00 euros.
  definition result.vehicle_amount equals $20,000.00
  definition result.maximum_subsidised_amount equals $25,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Redondeo_Unico_Al_Centimo:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Redondeo_Unico_Al_Centimo:
  # El 10 por 100 de 1.234,57 euros son 123,457, que redondean a 123,46 con el único redondeo de la
  # cadena (ADR 003 §3.d.1). La base máxima de 11.000,00 euros no llega a recortar.
  definition result.vehicle_amount equals $1,234.57
  definition result.maximum_subsidised_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $123.46
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Coeficiente_Mitad:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Coeficiente_Mitad:
  # ADR 005 §12: la letra y) es una deducción de cuantía fija a efectos de la minoración, así que el
  # coeficiente del art. 4.Cinco multiplica el importe del 10 por 100. Con coeficiente 0,5 la
  # deducción de 2.000,00 euros baja a 1.000,00.
  definition result.vehicle_amount equals $20,000.00
  definition result.maximum_subsidised_amount equals $25,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.electric_vehicle_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Coeficiente_Fraccionario:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Coeficiente_Fraccionario:
  # El coeficiente puede ser una fracción: 10 por 100 de 1.000,00 euros por 0,33333 son 33,333, que
  # redondean a 33,33 con el único redondeo de la cadena (ADR 003 §3.d.1).
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.33333
  assertion result.electric_vehicle_deduction = $33.33
```

## 2. La base máxima: incremento del 10 por 100 y frontera de la base

```catala
#[test]
declaration scope Test_W2CV19_Coder_Base_Maxima_Incremento_Diez_Por_Ciento:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Base_Maxima_Incremento_Diez_Por_Ciento:
  # «La base máxima de la deducción estará constituida por el importe máximo subvencionable ...
  # incrementado en un 10 %»: 1.000,00 euros de máximo subvencionable dan una base máxima de
  # 1.100,00 euros, y el 10 por 100 de ella son 110,00 euros aunque el vehículo cueste 5.000,00.
  definition result.vehicle_amount equals $5,000.00
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Frontera_Base_Menos_Un_Centimo:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Frontera_Base_Menos_Un_Centimo:
  # Un céntimo por debajo de la base máxima de 1.100,00 euros: el importe destinado manda y el 10 por
  # 100 de 1.099,99 euros son 109,999, que redondean a 110,00. El céntimo superior de la base no se
  # deduce nunca por encima de la base máxima.
  definition result.vehicle_amount equals $1,099.99
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Frontera_Base_Exacta:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Frontera_Base_Exacta:
  # El punto exacto de la base máxima: 10 por 100 de 1.100,00 euros son 110,00.
  definition result.vehicle_amount equals $1,100.00
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $110.00
  assertion result.electric_vehicle_deduction > $109.99
  assertion result.electric_vehicle_deduction < $110.01
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Frontera_Base_Mas_Un_Centimo:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Frontera_Base_Mas_Un_Centimo:
  # Un céntimo por encima de la base máxima: el importe destinado (1.100,01) queda recortado por la
  # base máxima (1.100,00) y la deducción no supera los 110,00 euros.
  definition result.vehicle_amount equals $1,100.01
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $110.00
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Subvencion_Publica_Se_Excluye:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Subvencion_Publica_Se_Excluye:
  # «Del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas»:
  # 1.000,00 euros de máximo subvencionable incrementados en un 10 por 100 dan 1.100,00, menos 500,00
  # de subvención quedan 600,00 de base máxima, y el 10 por 100 son 60,00 euros.
  definition result.vehicle_amount equals $5,000.00
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Subvencion_Igual_ALa_Base:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Subvencion_Igual_ALa_Base:
  # Una subvención que agota la base máxima deja la base en cero y la deducción en `$0`.
  definition result.vehicle_amount equals $5,000.00
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $1,100.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Subvencion_Mayor_Que_La_Base:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Subvencion_Mayor_Que_La_Base:
  # Una subvención mayor que la base máxima incrementada es un dato fuera de dominio por exceso de
  # subvención: la base se acota en cero y no hay deducción negativa (ADR 003 §4.1).
  definition result.vehicle_amount equals $5,000.00
  definition result.maximum_subsidised_amount equals $100.00
  definition result.public_subsidy_amount equals $200.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
  assertion result.electric_vehicle_deduction > -$0.01
```

## 3. Supuestos sin deducción y frontera del cero

```catala
#[test]
declaration scope Test_W2CV19_Coder_Limite_De_Renta_No_Cumplido:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Limite_De_Renta_No_Cumplido:
  # Art. 4.Uno.y), párrafo primero, que remite al párrafo primero del apartado cuatro: superados los
  # límites de renta no hay deducción por vehículo eléctrico, por mucha adquisición que haya.
  definition result.vehicle_amount equals $20,000.00
  definition result.maximum_subsidised_amount equals $25,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Cero_Euros_Destinados:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Cero_Euros_Destinados:
  # Frontera inferior del importe destinado: sin cantidad destinada a la adquisición el 10 por 100 es
  # cero y la deducción es `$0`.
  definition result.vehicle_amount equals $0.00
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
  assertion result.electric_vehicle_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Un_Centimo_Destinado:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Un_Centimo_Destinado:
  # El `$0.01` de `AGENTS.md` §3: el 10 por 100 de un céntimo son 0,001 euros, que redondean a cero.
  # La deducción es `$0` y nunca negativa.
  definition result.vehicle_amount equals $0.01
  definition result.maximum_subsidised_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
  assertion result.electric_vehicle_deduction > -$0.01
```

## 4. Clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_W2CV19_Coder_Importe_Destinado_Negativo_Fuera_De_Dominio:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Importe_Destinado_Negativo_Fuera_De_Dominio:
  # Clase `negative_money`: un importe destinado negativo es un dato fuera de dominio. Una deducción
  # en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1): la salida se acota en
  # `$0`. `-$0.01` es el importe negativo más próximo a cero que admite `money` con dos decimales.
  definition result.vehicle_amount equals -$1,234.56
  definition result.maximum_subsidised_amount equals $25,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
  assertion result.electric_vehicle_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Maximo_Subvencionable_Negativo_Fuera_De_Dominio:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Maximo_Subvencionable_Negativo_Fuera_De_Dominio:
  # Clase `negative_money`: un importe máximo subvencionable negativo está fuera de dominio; la base
  # máxima se acota en cero y la deducción también (ADR 003 §4.1).
  definition result.vehicle_amount equals $20,000.00
  definition result.maximum_subsidised_amount equals -$100.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0
  assertion result.electric_vehicle_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CV19_Coder_Coeficiente_Negativo_Fuera_De_Dominio:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_W2CV19_Coder_Coeficiente_Negativo_Fuera_De_Dominio:
  # Clase `negative_money`: el coeficiente del art. 4.Cinco está en [0, 1] y uno negativo es un dato
  # fuera de dominio; el importe minorado sería negativo y la deducción se acota en cero (ADR 003
  # §4.1).
  definition result.vehicle_amount equals $20,000.00
  definition result.maximum_subsidised_amount equals $25,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.electric_vehicle_deduction = $0
  assertion result.electric_vehicle_deduction > -$0.01
```
