> Using CastileLaMancha_disability_and_elderly_deductions
> Using Fiscal_types

# Tests de frontera — W2-CM-04. Deducciones por discapacidad y para mayores de 75 años (arts. 4, 5 y 6)

Los cinco umbrales del ticket son el límite de renta del art. 13.2 en sus dos modalidades —27.000
euros en tributación individual y 36.000 en conjunta—, el grado de discapacidad del 65 por ciento, la
edad de 75 años del art. 6.1 y 6.2 y los treinta días naturales del art. 6.3. Los dos primeros son
umbrales monetarios y se prueban en `u-0.01`, `u` y `u+0.01`; la edad y los días son enteros y se
prueban en `u-1`, `u` y `u+1` (ADR 003 §1.2, punto 4); el grado llega como
`Fiscal_types.DisabilityLevel`, cuyo constructor `AtLeast65` es «igual o superior al 65 por ciento» y
`Between33And65` el lado que no llega (ADR 003 §1.1).

Los importes esperados están calculados a mano desde el texto legal, sin ejecutar el módulo: 300
euros por el contribuyente con grado del 65 por ciento (art. 4), 300 euros por cada ascendiente o
descendiente con ese grado (art. 5), 150 euros para el contribuyente mayor de 75 años (art. 6.1) y
150 euros por el cuidado de cada ascendiente mayor de 75 años (art. 6.2). El prorrateo del art. 13.4,
párrafo segundo, solo alcanza al art. 5 y al art. 6.2 y se aplica en una sola cadena en `decimal`
(ADR 003 §3.d.1): 300 × 2 × 0,5 = 300,00 y 150 × 2 × 0,5 = 150,00.

El `$0` se prueba en `$0` y en `$0.01` sobre la base imponible —es la única entrada monetaria de los
tres `scope`— y también en los dos supuestos en que la ley lo produce: grado inferior al 65 por
ciento, ausencia de ascendientes o descendientes y residencia del art. 6.3. Las dos clases de entrada
del ticket se cubren así: `negative_money`, con bases imponibles y números de personas negativos, y
`zero_divisor`, con la proporción de prorrateo en 0 —que devuelve 0,00 y no divide— y por encima de
1, que se acota en 1, y con el número de personas en 0, que `> 0` descarta antes del producto.

```catala
#[test]
declaration scope Test_W2CM04_Coder_01_Contribuyente_Con_Grado_65_Base_Cero:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_01_Contribuyente_Con_Grado_65_Base_Cero:
  # Art. 4: con grado acreditado igual o superior al 65 por ciento y derecho al mínimo del art. 60
  # LIRPF, la deducción es la cuantía fija de 300 euros. Base imponible en `$0`: el límite del art.
  # 13.2 se cumple por debajo del techo, como cualquier importe inferior.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_02_Contribuyente_Con_Grado_65_Base_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_02_Contribuyente_Con_Grado_65_Base_Un_Centimo:
  # Frontera monetaria del `$0`, lado `$0.01`: un céntimo de base imponible tampoco agota el límite
  # del art. 13.2 y la deducción sigue siendo 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_03_Grado_Entre_33_Y_65:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_03_Grado_Entre_33_Y_65:
  # Frontera del umbral del 65 por ciento, lado inferior: el constructor `Between33And65` no es «igual
  # o superior al 65 por ciento» y no hay deducción del art. 4.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_04_Sin_Grado_De_Discapacidad:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_04_Sin_Grado_De_Discapacidad:
  # El constructor `None` queda fuera del art. 4 y la salida es 0,00 (suelo en `$0`, ADR 003 §4.1).
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_05_Limite_Individual_27000_Menos_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_05_Limite_Individual_27000_Menos_Un_Centimo:
  # Art. 13.2, frontera del umbral de 27.000 euros en tributación individual, lado `u-0.01`:
  # 26.999,99 no supera el límite y la deducción es 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_06_Limite_Individual_27000_Exacto:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_06_Limite_Individual_27000_Exacto:
  # Art. 13.2, valor exacto del umbral: «no sea superior a 27.000 euros» deja dentro los 27.000,00
  # exactos (ADR 003 §1.1) y la deducción se mantiene en 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_07_Limite_Individual_27000_Mas_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_07_Limite_Individual_27000_Mas_Un_Centimo:
  # Art. 13.2, lado `u+0.01`: 27.000,01 ya es superior al límite y la deducción cae a 0,00 aunque el
  # grado sea del 65 por ciento.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_08_Limite_Conjunto_36000_Menos_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_08_Limite_Conjunto_36000_Menos_Un_Centimo:
  # Art. 13.2, frontera del umbral de 36.000 euros en tributación conjunta, lado `u-0.01`.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_09_Limite_Conjunto_36000_Exacto:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_09_Limite_Conjunto_36000_Exacto:
  # Art. 13.2, valor exacto del umbral de 36.000 euros en tributación conjunta: el límite se cumple.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_10_Limite_Conjunto_36000_Mas_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_10_Limite_Conjunto_36000_Mas_Un_Centimo:
  # Art. 13.2, lado `u+0.01` del umbral de tributación conjunta: 36.000,01 agota el derecho.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_11_Bases_Negativas_Cumplen_El_Limite:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_11_Bases_Negativas_Cumplen_El_Limite:
  # Clase `negative_money`: el art. 13.2 compara una suma que puede ser negativa —los arts. 48.a y
  # 50.3 LIRPF conservan el signo de la base— y una suma negativa no es «superior a 27.000 euros»:
  # el límite se cumple y la deducción es 300,00 (ADR 003 §4.1).
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_12_Un_Dependiente_Con_Grado_65:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_12_Un_Dependiente_Con_Grado_65:
  # Art. 5: 300 euros por cada ascendiente o descendiente con grado igual o superior al 65 por
  # ciento. Un solo dependiente y sin prorrateo —proporción 1— dan 300,00.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_13_Dos_Dependientes_Sin_Prorrateo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_13_Dos_Dependientes_Sin_Prorrateo:
  # Art. 5: 300,00 por cada uno de los dos dependientes son 600,00. La multiplicación por un entero es
  # exacta y no introduce ningún redondeo (ADR 003 §3.b).
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_14_Dos_Dependientes_Prorrateo_Mitad:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_14_Dos_Dependientes_Prorrateo_Mitad:
  # Art. 13.4, párrafo segundo: 300,00 × 2 × 0,5 = 300,00 en una sola cadena en `decimal`, con una
  # única conversión a `money` (ADR 003 §3.d.1).
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.dependent_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_15_Sin_Dependientes:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_15_Sin_Dependientes:
  # Art. 5: sin ascendientes ni descendientes con el grado exigido no hay deducción; 0 es también el
  # divisor que nunca llega al producto (clase `zero_divisor`, acotado por la condición `> 0`).
  definition result.dependents_with_disability_at_least_65 equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_16_Prorrateo_Cero:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_16_Prorrateo_Cero:
  # Clase `zero_divisor`: la proporción de prorrateo en 0,0 devuelve 0,00 y no divide nada. El suelo
  # en `$0` del ADR 003 §4.1 deja escrito que la deducción no puede ser negativa.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.dependent_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_17_Prorrateo_Por_Encima_De_Uno:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_17_Prorrateo_Por_Encima_De_Uno:
  # ADR 003 §3.e.2: la fracción se acota en `[0, 1]`. Una proporción de 1,5 —dato fuera de dominio—
  # se acota en 1 y no multiplica el importe legal por encima de la cuantía del art. 5.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.5
  assertion result.dependent_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_18_Prorrateo_Negativo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_18_Prorrateo_Negativo:
  # Clase `negative_money`: una proporción negativa se acota en 0 (ADR 003 §3.e.2) y la deducción es
  # 0,00; el suelo del ADR 003 §4.1 impide que reste de la cuota.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals -0.5
  assertion result.dependent_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_19_Prorrateo_Con_Fraccion_De_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_19_Prorrateo_Con_Fraccion_De_Centimo:
  # Art. 13.4, párrafo segundo, con una proporción de un octavo: 300,00 × 1 × 0,125 = 37,50, un solo
  # redondeo al final de la cadena (ADR 003 §3.d.1).
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.125
  assertion result.dependent_disability_deduction = $37.50
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_20_Dependientes_Limite_Individual_Menos_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_20_Dependientes_Limite_Individual_Menos_Un_Centimo:
  # Art. 13.2 sobre el art. 5, lado `u-0.01` del umbral de 27.000 euros en tributación individual.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_21_Dependientes_Limite_Individual_Exacto:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_21_Dependientes_Limite_Individual_Exacto:
  # Art. 13.2 sobre el art. 5, valor exacto del umbral en tributación individual: se mantiene el
  # derecho y los 600,00 de los dos dependientes.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_22_Dependientes_Limite_Individual_Mas_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_22_Dependientes_Limite_Individual_Mas_Un_Centimo:
  # Art. 13.2 sobre el art. 5, lado `u+0.01`: un céntimo por encima de 27.000 euros deja la deducción
  # en 0,00 aunque haya dos dependientes con grado del 65 por ciento.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_23_Dependientes_Limite_Conjunto_Exacto:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_23_Dependientes_Limite_Conjunto_Exacto:
  # Art. 13.2 sobre el art. 5 en tributación conjunta: los 36.000,00 exactos conservan el derecho y,
  # con prorrateo por mitad, la deducción es 300,00 × 2 × 0,5 = 300,00.
  definition result.dependents_with_disability_at_least_65 equals 2
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 0.5
  assertion result.dependent_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_24_Dependientes_Limite_Conjunto_Mas_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_24_Dependientes_Limite_Conjunto_Mas_Un_Centimo:
  # Art. 13.2 sobre el art. 5, lado `u+0.01` del umbral de tributación conjunta: 0,00.
  definition result.dependents_with_disability_at_least_65 equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_25_Dependientes_Negativos:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaDependentDisabilityDeduction
scope Test_W2CM04_Coder_25_Dependientes_Negativos:
  # Clase `negative_money`: un número de dependientes negativo es un dato fuera de dominio (ADR 003
  # §4.4); el suelo en `$0` impide que la deducción reste de la cuota (ADR 003 §4.1).
  definition result.dependents_with_disability_at_least_65 equals -2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.dependent_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_26_Menor_De_75_Anos:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_26_Menor_De_75_Anos:
  # Frontera del umbral de 75 años, lado `u-1`: con 74 años cumplidos no hay deducción del art. 6.1
  # (ADR 002 y ADR 003 §1.3) y sin ascendientes tampoco la del art. 6.2.
  definition result.taxpayer_age equals 74
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_27_Exactamente_75_Anos:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_27_Exactamente_75_Anos:
  # Frontera del umbral de 75 años, valor exacto `u`: «mayores de 75 años» son 75 cumplidos o más
  # (ADR 002) y la deducción del art. 6.1 es de 150,00.
  definition result.taxpayer_age equals 75
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_28_76_Anos:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_28_76_Anos:
  # Frontera del umbral de 75 años, lado `u+1`: la deducción del art. 6.1 se mantiene en 150,00.
  definition result.taxpayer_age equals 76
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_29_Residencia_29_Dias:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_29_Residencia_29_Dias:
  # Frontera del umbral de 30 días naturales, lado `u-1`: con 29 días en un centro residencial no se
  # alcanza «más de treinta días» y el art. 6.1 concede los 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 29
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_30_Residencia_30_Dias:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_30_Residencia_30_Dias:
  # Frontera del umbral de 30 días naturales, valor exacto `u`: «más de treinta» excluye a partir del
  # día 31, así que el día 30 conserva la deducción (ADR 003 §1.1).
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 30
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_31_Residencia_31_Dias:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_31_Residencia_31_Dias:
  # Frontera del umbral de 30 días naturales, lado `u+1`: 31 días son «más de treinta días naturales»
  # y el art. 6.3 excluye la deducción del art. 6.1 (0,00), aunque el contribuyente tenga 80 años.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 31
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_32_Residencia_31_Dias_Por_Convalecencia:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_32_Residencia_31_Dias_Por_Convalecencia:
  # Art. 6.3, última oración: «a excepción de las estancias temporales derivadas de convalecencias
  # debidamente acreditadas por el Servicio de Salud de Castilla-La Mancha». Con la estancia de
  # convalecencia acreditada, los 31 días no rompen el derecho y la deducción del art. 6.1 sigue
  # siendo 150,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 31
  definition result.taxpayer_temporary_stay_for_convalescence equals true
  definition result.ascendants_over_75_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_33_Cuidado_De_Un_Ascendiente:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_33_Cuidado_De_Un_Ascendiente:
  # Art. 6.2: 150,00 por el cuidado de cada ascendiente mayor de 75 años. Un ascendiente y sin
  # prorrateo dan 150,00, y el contribuyente de 60 años no cobra la deducción del art. 6.1.
  definition result.taxpayer_age equals 60
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_34_Cuidado_De_Dos_Ascendientes:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_34_Cuidado_De_Dos_Ascendientes:
  # Art. 6.2: dos ascendientes mayores de 75 años con derecho al mínimo del art. 59 LIRPF son
  # 150,00 × 2 = 300,00.
  definition result.taxpayer_age equals 60
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_35_Cuidado_Con_Prorrateo_Mitad:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_35_Cuidado_Con_Prorrateo_Mitad:
  # Art. 13.4, párrafo segundo, que sí enumera el art. 6.2: 150,00 × 2 × 0,5 = 150,00 en una sola
  # cadena (ADR 003 §3.d.1).
  definition result.taxpayer_age equals 60
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.elderly_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_36_Cuidado_Prorrateo_Por_Encima_De_Uno:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_36_Cuidado_Prorrateo_Por_Encima_De_Uno:
  # ADR 003 §3.e.2: una proporción de 1,5 se acota en 1 y el importe del art. 6.2 no se multiplica
  # por encima de la cuantía legal: 150,00.
  definition result.taxpayer_age equals 60
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.5
  assertion result.elderly_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_37_Cuidado_Prorrateo_Negativo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_37_Cuidado_Prorrateo_Negativo:
  # Clase `negative_money`: proporción negativa acotada en 0 (ADR 003 §3.e.2) y suelo en `$0`
  # (ADR 003 §4.1): la deducción por cuidado es 0,00 y no resta de la cuota.
  definition result.taxpayer_age equals 60
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals -0.25
  assertion result.elderly_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_38_Mayores_Limite_Individual_Menos_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_38_Mayores_Limite_Individual_Menos_Un_Centimo:
  # Art. 13.2 sobre el art. 6, lado `u-0.01` del umbral de 27.000 euros: las dos deducciones del
  # art. 6 se mantienen (150,00 del art. 6.1 y 300,00 del art. 6.2 con dos ascendientes).
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_39_Mayores_Limite_Individual_Exacto:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_39_Mayores_Limite_Individual_Exacto:
  # Art. 13.2 sobre el art. 6, valor exacto del umbral en tributación individual: se conservan las dos
  # deducciones.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_40_Mayores_Limite_Individual_Mas_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_40_Mayores_Limite_Individual_Mas_Un_Centimo:
  # Art. 13.2 sobre el art. 6, lado `u+0.01`: 27.000,01 deja las dos deducciones del art. 6 en 0,00.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 2
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_41_Mayores_Limite_Conjunto_Exacto:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_41_Mayores_Limite_Conjunto_Exacto:
  # Art. 13.2 sobre el art. 6 en tributación conjunta: 36.000,00 exactos conservan el derecho del
  # art. 6.1 y del art. 6.2.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_42_Mayores_Limite_Conjunto_Mas_Un_Centimo:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_42_Mayores_Limite_Conjunto_Mas_Un_Centimo:
  # Art. 13.2 sobre el art. 6, lado `u+0.01` del umbral de tributación conjunta: 36.000,01 agota el
  # derecho de las dos deducciones.
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $0.00
  assertion result.elderly_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_43_Mayores_Bases_Negativas:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_43_Mayores_Bases_Negativas:
  # Clase `negative_money`: una base imponible del ahorro negativa no es «superior a 36.000 euros» en
  # tributación conjunta, así que el límite del art. 13.2 se cumple y las deducciones del art. 6 se
  # mantienen (ADR 003 §4.1: la base conserva el signo).
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals -$10,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_44_Ascendientes_Negativos:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaElderlyDeduction
scope Test_W2CM04_Coder_44_Ascendientes_Negativos:
  # Clase `negative_money`: un número de ascendientes negativo es un dato fuera de dominio (ADR 003
  # §4.4) y el suelo en `$0` impide que la deducción por cuidado reste de la cuota (ADR 003 §4.1).
  definition result.taxpayer_age equals 80
  definition result.taxpayer_days_in_residential_care_home equals 0
  definition result.taxpayer_temporary_stay_for_convalescence equals false
  definition result.ascendants_over_75_generating_deduction equals -1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.taxpayer_over_75_deduction = $150.00
  assertion result.elderly_care_deduction = $0.00
```

## Art. 13.2 — el umbral de renta como base imponible única

```catala
#[test]
declaration scope Test_W2CM04_Coder_45_Limite_Individual_26999_99_Base_Unica:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_45_Limite_Individual_26999_99_Base_Unica:
  # Art. 13.2, u - 0.01 del umbral individual en una sola base imponible: $26,999.99 no es superior a
  # los 27.000 euros del texto, de modo que el límite se cumple y la deducción del art. 4 es 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_46_Limite_Individual_27000_00_Base_Unica:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_46_Limite_Individual_27000_00_Base_Unica:
  # Art. 13.2, valor exacto del umbral individual en una sola base imponible: «no sea superior a
  # 27.000 euros» deja dentro los $27,000.00 exactos (ADR 003 §1.1) y la deducción es 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_47_Limite_Individual_27000_01_Base_Unica:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_47_Limite_Individual_27000_01_Base_Unica:
  # Art. 13.2, u + 0.01 del umbral individual en una sola base imponible: $27,000.01 ya es superior
  # al límite y la deducción cae a 0,00 aunque el grado sea del 65 por ciento.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_48_Limite_Conjunto_35999_99_Base_Unica:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_48_Limite_Conjunto_35999_99_Base_Unica:
  # Art. 13.2, u - 0.01 del umbral de la tributación conjunta en una sola base imponible:
  # $35,999.99 está por debajo de los 36.000 euros y la deducción es 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_49_Limite_Conjunto_36000_00_Base_Unica:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_49_Limite_Conjunto_36000_00_Base_Unica:
  # Art. 13.2, valor exacto del umbral de la conjunta en una sola base imponible: $36,000.00 no
  # supera el techo y la deducción se mantiene en 300,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM04_Coder_50_Limite_Conjunto_36000_01_Base_Unica:
  output result scope CastileLaMancha_disability_and_elderly_deductions.CastileLaManchaTaxpayerDisabilityDeduction
scope Test_W2CM04_Coder_50_Limite_Conjunto_36000_01_Base_Unica:
  # Art. 13.2, u + 0.01 del umbral de la conjunta en una sola base imponible: $36,000.01 supera el
  # techo y agota el derecho del art. 4.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $0.00
```
