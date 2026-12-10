> Using Galicia_heritage_and_village_deductions

# Tests de frontera — W2-GA-11. Deducción por rehabilitación de inmuebles en centros históricos
# (art. 5.Catorce) y por viviendas en los proyectos de aldeas modelo (art. 5.Veinte)

Los importes esperados están calculados a mano desde el Decreto Legislativo 1/2011, sin ejecutar
el módulo.

**Art. 5.Catorce (centros históricos).** El límite de 9.000 euros acota la deducción y no la base,
de modo que la frontera está donde el 15 % de las cantidades invertidas llega al tope: 60.000 euros
de base dan 9.000,00 euros de deducción. Se prueban 59.999,93 euros (el 15 % es 8.999,9895, que
redondea a 8.999,99 y queda por debajo del tope), 60.000,00 euros (el tope exacto) y 60.000,01 euros
(ya acotado), y el caso que separa el tope de su ausencia es la base de 66.666,66 euros, que sin
límite daría 10.000,00 euros y con el límite de la letra da 9.000,00. El producto con fracción de
céntimo se fija con 12.345,67 euros, cuyo 15 % es 1.851,8505 y redondea a 1.851,85 una sola vez. El
importe `$0` se prueba en `$0` y en `$0.01`, y los requisitos de las letras a) y b) se prueban en
falso con una base muy superior al tope: sin ellos la deducción es `$0`.

**Art. 5.Veinte (aldeas modelo).** La base máxima de 9.000 euros de la vivienda habitual se prueba
en 8.999,99, 9.000,00 y 9.000,01 euros, y la de 4.500 euros del «otro caso» en 4.499,99, 4.500,00 y
4.500,01 euros; el caso que separa la base acotada de la no acotada es 60.000,00 euros en el
supuesto de vivienda habitual (1.350,00 euros con tope frente a 9.000,00 sin él) y 30.000,00 euros
en el otro (675,00 frente a 4.500,00). El producto con fracción de céntimo se fija con 12.345,67
euros, y la base negativa de −1.000,00 euros fija que la deducción, que es una minoración de la
cuota, se acota en `$0` (ADR 003 §4.1).

**Umbrales sin frontera de céntimos.** El 15 % de los dos epígrafes es un coeficiente que el texto
fija y se prueba por el importe que produce. El 25 % del coste global de las obras frente al precio
de adquisición o al valor de mercado y los dos años inmediatamente anteriores al inicio de las obras
—art. 5.Catorce.b) y art. 5.Veinte.2.b)— son requisitos de cualificación de las obras, no
magnitudes de la cuota: la spec congelada los agrega en `requirements_met`, el módulo no los compara
y no pueden llevar frontera propia, así que quedan cubiertos por la acreditación del llamador.

**Clase de entrada `zero_divisor`.** Las dos bases de deducción del ticket se llevan a `$0`: la base
cero no es un supuesto con resultado propio, sino un importe que el texto permite y que da una
deducción nula, y con él se comprueban sin división el producto del 15 % y los dos topes de la base.

## Art. 5.Catorce. Deducción por rehabilitación de bienes inmuebles situados en centros históricos

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Base_Cero:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Base_Cero:
  # Importe `$0`: sin cantidades invertidas no hay deducción. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $0
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Base_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Base_Un_Centimo:
  # El otro extremo del importe `$0`: un céntimo invertido da 0,0015 euros de deducción, que
  # redondea a cero. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $0.01
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Sin_Requisitos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Sin_Requisitos:
  # Art. 5.Catorce: sin los permisos de la letra a) y sin que el coste global de las obras exceda
  # del 25 % del precio de adquisición o del valor de mercado de la letra b), no hay deducción
  # aunque la inversión supere con creces el tope de 9.000 euros.
  definition result.rehabilitation_deduction_base equals $100,000.00
  definition result.requirements_met equals false
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Tope_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Tope_Menos_Un_Centimo:
  # `u - 0,01` de la deducción máxima: el 15 % de 59.999,93 euros es 8.999,9895, que redondea a
  # 8.999,99 y todavía no alcanza el límite de 9.000 euros. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $59,999.93
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Tope_Exacto:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Tope_Exacto:
  # `u` de la deducción máxima: 60.000,00 euros de base dan el 15 % exacto, 9.000,00 euros, que es
  # el límite de la letra. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $60,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Tope_Mas_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Tope_Mas_Un_Centimo:
  # `u + 0,01` de la deducción máxima: el 15 % de 60.000,01 euros es 9.000,0015, que ya excede el
  # límite de 9.000 euros y se acota en él. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $60,000.01
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Tope_Aplica:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Tope_Aplica:
  # La base que separa el tope de su ausencia: el 15 % de 66.666,66 euros es 9.999,9990, que
  # redondea a 10.000,00 y la letra acota en 9.000,00. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $66,666.66
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Catorce_Fraccion_De_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_W2GA11_Coder_Catorce_Fraccion_De_Centimo:
  # Redondeo único (ADR 003 §3.d.1): el 15 % de 12.345,67 euros es 1.851,8505, que redondea una
  # sola vez al céntimo, 1.851,85. Art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $12,345.67
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $1,851.85
```

## Art. 5.Veinte. Deducción por adquisición y rehabilitación de viviendas en los proyectos de aldeas modelo

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Cero_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Cero_Habitual:
  # Importe `$0` con la vivienda habitual: sin cantidades satisfechas no hay deducción. Art.
  # 5.Veinte.1.
  definition result.acquisition_deduction_base equals $0
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Un_Centimo_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Un_Centimo_Habitual:
  # El otro extremo del importe `$0`: un céntimo satisfecho da 0,0015 euros, que redondea a cero.
  # Art. 5.Veinte.1.
  definition result.acquisition_deduction_base equals $0.01
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Sin_Requisitos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Sin_Requisitos:
  # Art. 5.Veinte.1.a) y b) y número 2: sin terreno integrado en el proyecto de aldea modelo, sin
  # destino a residencia o sin los requisitos de las obras de rehabilitación no hay deducción.
  definition result.acquisition_deduction_base equals $100,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals false
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima de la vivienda habitual: el 15 % de 8.999,99 euros es 1.349,9985,
  # que redondea a 1.350,00. Art. 5.Veinte.1, párrafo tercero.
  definition result.acquisition_deduction_base equals $8,999.99
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Exacta:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Exacta:
  # `u` de la base máxima de la vivienda habitual: 9.000,00 euros de base dan el 15 % exacto,
  # 1.350,00 euros. Art. 5.Veinte.1, párrafo tercero.
  definition result.acquisition_deduction_base equals $9,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Mas_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima de la vivienda habitual: 9.000,01 euros exceden la base y el 15 %
  # se aplica sobre los 9.000,00 euros del tope. Art. 5.Veinte.1, párrafo tercero.
  definition result.acquisition_deduction_base equals $9,000.01
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Aplica:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Habitual_Aplica:
  # La base que separa el tope de la vivienda habitual de su ausencia: 60.000,00 euros darían
  # 9.000,00 euros de deducción sin el límite y dan 1.350,00 con él. Art. 5.Veinte.1.
  definition result.acquisition_deduction_base equals $60,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Menos_Un_Centimo:
  # `u - 0,01` de la base máxima del «otro caso»: el 15 % de 4.499,99 euros es 674,9985, que
  # redondea a 675,00. Art. 5.Veinte.1, párrafo tercero.
  definition result.acquisition_deduction_base equals $4,499.99
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Exacta:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Exacta:
  # `u` de la base máxima del «otro caso»: 4.500,00 euros de base dan el 15 % exacto, 675,00 euros.
  # Art. 5.Veinte.1, párrafo tercero.
  definition result.acquisition_deduction_base equals $4,500.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Mas_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Mas_Un_Centimo:
  # `u + 0,01` de la base máxima del «otro caso»: 4.500,01 euros exceden la base y el 15 % se
  # aplica sobre los 4.500,00 euros del tope. Art. 5.Veinte.1, párrafo tercero.
  definition result.acquisition_deduction_base equals $4,500.01
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Aplica:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Maxima_Otro_Caso_Aplica:
  # La base que separa el tope del «otro caso» de su ausencia: 30.000,00 euros darían 4.500,00
  # euros de deducción sin el límite y dan 675,00 con él. Art. 5.Veinte.1.
  definition result.acquisition_deduction_base equals $30,000.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Fraccion_De_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Fraccion_De_Centimo:
  # Redondeo único (ADR 003 §3.d.1): el 15 % de 8.345,67 euros es 1.251,8505, que redondea una
  # sola vez al céntimo, 1.251,85. Art. 5.Veinte.1.
  definition result.acquisition_deduction_base equals $8,345.67
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,251.85
```

```catala
#[test]
declaration scope Test_W2GA11_Coder_Veinte_Base_Negativa:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_W2GA11_Coder_Veinte_Base_Negativa:
  # La deducción en cuota nunca es negativa (ADR 003 §4.1): una base fuera de dominio de −1.000,00
  # euros daría −150,00 euros y la salida se acota en `$0`. Art. 5.Veinte.1.
  definition result.acquisition_deduction_base equals -$1,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```
