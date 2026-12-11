> Using CastileAndLeon_electric_vehicle_deduction
> Using Fiscal_types

# Tests de frontera — W2-CL-14. Deducción por adquisición de vehículo eléctrico (art. 9.g) de Castilla y León)

Los umbrales del ticket son el valor de adquisición de 40.000 euros, el mantenimiento de cuatro
años, los 40 kilómetros de autonomía en modo eléctrico y el 15 % del art. 9. Los dos umbrales
monetarios se prueban en `u-0.01`, `u` y `u+0.01`, y el `$0` en `$0` y `$0.01` (ADR 003 §1.2). «No
podrá superar los 40.000 euros» es `<=` (ADR 003 §1.1), así que el valor exacto del límite todavía
tiene derecho.

Los 40 kilómetros y los cuatro años no son magnitudes que el `scope` reciba como número: el
mantenimiento durante cuatro años entra como el booleano `vehicle_held_for_four_years` de la
`catala-metadata` congelada y se prueba en sus dos estados, y la autonomía en modo eléctrico no
tiene entrada en el contrato congelado —el art. 10.2.j) remite su determinación al procedimiento
WLTP y el vehículo llega ya calificado por el llamador (decisión 4 del módulo)—. El 15 % se prueba
sobre importes cuya base es múltiplo de 20 euros, de modo que el producto sea exacto al céntimo, más
un caso con fracción de céntimo para fijar el redondeo único.

Los importes esperados están calculados a mano desde el texto legal, sin ejecutar el módulo: 15 % de
la cantidad destinada, cortado en 4.000 euros por vehículo y minorado por la deducción estatal de la
DA 58.ª (art. 9.g), párrafo final). El prorrateo «entre los adquirentes» no se modela: el contrato
congelado no lleva número de adquirentes y la cuota entra ya aplicada en `vehicle_acquisition_amount`
(decisión 7 del módulo). La clase de entrada del ticket es `negative_money`, que se cubre con una
cantidad destinada negativa y con una deducción estatal negativa: en los dos casos el suelo en `$0`
(ADR 003 §4.1) impide una deducción negativa o un tope inflado.

```catala
#[test]
declaration scope Test_W2CL14_Coder_01_Todas_Las_Condiciones:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_01_Todas_Las_Condiciones:
  # Art. 9.g): las cuatro condiciones cumplidas y sin deducción estatal de la DA 58.ª. El 15 % de
  # 10.000,00 euros son 1.500,00, muy por debajo del tope de 4.000 euros por vehículo.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_02_Valor_De_Adquisicion_U_Menos_Un_Centimo:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_02_Valor_De_Adquisicion_U_Menos_Un_Centimo:
  # Art. 9.g), primera condición: 39.999,99 euros con impuestos incluidos no superan los 40.000
  # euros, así que el derecho se mantiene y la deducción sigue siendo 1.500,00.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $39,999.99
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_03_Valor_De_Adquisicion_En_El_Limite:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_03_Valor_De_Adquisicion_En_El_Limite:
  # Art. 9.g), primera condición: «no podrá superar los 40.000 euros» es `<=`, de modo que el valor
  # exacto de 40.000,00 euros todavía cumple y la deducción es 1.500,00 (ADR 003 §1.1).
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $40,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_04_Valor_De_Adquisicion_U_Mas_Un_Centimo:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_04_Valor_De_Adquisicion_U_Mas_Un_Centimo:
  # Art. 9.g), primera condición: 40.000,01 euros ya superan el límite y el vehículo no da derecho a
  # la deducción, aunque el resto de condiciones se cumplan: 0,00.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $40,000.01
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_05_Cantidad_Destinada_Cero:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_05_Cantidad_Destinada_Cero:
  # Frontera del `$0` en `$0`: el 15 % de una cantidad destinada nula es 0,00, aunque se cumplan
  # todas las condiciones y el tope de 4.000 euros esté intacto.
  definition result.vehicle_acquisition_amount equals $0.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_06_Cantidad_Destinada_Un_Centimo:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_06_Cantidad_Destinada_Un_Centimo:
  # Frontera del `$0` en `$0.01`: el 15 % de un céntimo es 0,0015 euros, que redondeado al céntimo
  # en la única conversión a `money` de la cadena da 0,00 (ADR 003 §3.d.1).
  definition result.vehicle_acquisition_amount equals $0.01
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_07_Vehiculo_Afecto_A_Actividad_Profesional:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_07_Vehiculo_Afecto_A_Actividad_Profesional:
  # Art. 9.g), segunda condición: «El vehículo adquirido no podrá estar afecto a actividades
  # profesionales o empresariales, cualquiera que sea el titular de estas actividades». El llamador
  # entrega el hecho positivo y el módulo lo niega literalmente: 0,00.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals true
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_08_Vehiculo_No_Matriculado_En_El_Periodo:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_08_Vehiculo_No_Matriculado_En_El_Periodo:
  # Art. 9.g), tercera condición: «La deducción solamente será de aplicación en el periodo
  # impositivo en el cual se matricule el vehículo». Matriculado en otro período, 0,00.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals false
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_09_Vehiculo_No_Mantenido_Cuatro_Anios:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_09_Vehiculo_No_Mantenido_Cuatro_Anios:
  # Art. 9.g), cuarta condición: «El vehículo adquirido deberá mantenerse en el patrimonio del
  # contribuyente al menos durante cuatro años desde su adquisición». Es la frontera de los cuatro
  # años, que la `catala-metadata` congelada recibe como booleano: con el bien ya transmitido antes
  # del plazo, 0,00 (y el art. 10.3.d) obliga a regularizar lo deducido en el ejercicio del
  # incumplimiento, que es del ticket de cierre).
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals false
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_10_Tope_De_Cuatro_Mil_Euros:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_10_Tope_De_Cuatro_Mil_Euros:
  # Art. 9.g), párrafo primero: «El importe máximo de la deducción … será de 4.000 euros por
  # vehículo». El 15 % de 30.000,00 euros son 4.500,00 y el tope corta el exceso: 4.000,00.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $40,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_11_Justo_Por_Debajo_Del_Tope:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_11_Justo_Por_Debajo_Del_Tope:
  # Art. 9.g): 15 % de 26.666,00 euros son 3.999,90, que no llegan al tope de 4.000 euros y por
  # tanto se deducen íntegros. Fija el lado del tope que no corta.
  definition result.vehicle_acquisition_amount equals $26,666.00
  definition result.vehicle_value_including_taxes equals $40,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $3,999.90
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_12_Redondeo_Unico_Un_Centimo_De_Base:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_12_Redondeo_Unico_Un_Centimo_De_Base:
  # Art. 9.g) y ADR 003 §3.d.1: el 15 % de 1.000,05 euros es 150,0075, que se convierte a 150,01 en
  # la única conversión a `money` de la cadena. Es el caso que la frontera del 15 % necesita para
  # fijar unidades y redondeo.
  definition result.vehicle_acquisition_amount equals $1,000.05
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $150.01
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_13_Minoracion_Por_La_Deduccion_Estatal:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_13_Minoracion_Por_La_Deduccion_Estatal:
  # Art. 9.g), párrafo final: «la cuantía de la misma minorará el importe máximo de deducción de
  # 4.000 euros». Con 1.000,00 euros de deducción de la DA 58.ª el tope baja a 3.000,00 y el 15 % de
  # 30.000,00 euros (4.500,00) queda cortado en 3.000,00.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $40,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $1,000.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_14_Deduccion_Estatal_Superior_Al_Tope:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_14_Deduccion_Estatal_Superior_Al_Tope:
  # Art. 9.g), párrafo final, con el suelo en `$0` del tope (ADR 003 §4.1): si la deducción de la DA
  # 58.ª (5.000,00) supera los 4.000 euros, el importe máximo aplicable es 0,00 y no un tope
  # negativo que pudiera sumar al resultado.
  definition result.vehicle_acquisition_amount equals $30,000.00
  definition result.vehicle_value_including_taxes equals $40,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $5,000.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_15_Clase_Negative_Money_Cantidad_Negativa:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_15_Clase_Negative_Money_Cantidad_Negativa:
  # Clase `negative_money`: una cantidad destinada negativa es un dato fuera de dominio del
  # llamador (ADR 003 §4.4) y el suelo en `$0` del importe impide que genere una deducción negativa
  # o que venza al tope positivo del artículo (ADR 003 §4.1): 0,00.
  definition result.vehicle_acquisition_amount equals -$5,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL14_Coder_16_Clase_Negative_Money_Deduccion_Estatal_Negativa:
  output result scope CastileAndLeon_electric_vehicle_deduction.CastileAndLeonElectricVehicleDeduction
scope Test_W2CL14_Coder_16_Clase_Negative_Money_Deduccion_Estatal_Negativa:
  # Clase `negative_money`: una deducción estatal negativa no puede inflar el tope por encima de los
  # 4.000 euros del art. 9.g), porque el importe de la deducción se corta con `Money.min` contra el
  # tope minorado. Con la base de 1.500,00 euros de 10.000,00 el resultado es 1.500,00.
  definition result.vehicle_acquisition_amount equals $10,000.00
  definition result.vehicle_value_including_taxes equals $30,000.00
  definition result.vehicle_affected_to_professional_activity equals false
  definition result.vehicle_registered_in_tax_period equals true
  definition result.vehicle_held_for_four_years equals true
  definition result.state_electric_vehicle_deduction equals -$1,000.00
  assertion result.electric_vehicle_deduction = $1,500.00
```
