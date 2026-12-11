> Using Asturias_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-08 Adopción internacional, partos múltiples y nacimiento de segundo y sucesivos hijos en concejos (arts. 9, 10 y 14 quáter)

Umbrales con céntimos del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`: los 35.000 euros del art.
14 quáter.3 en tributación individual y los 45.000 euros del mismo apartado en tributación conjunta.
Los dos se miden sobre la suma de las bases imponibles general y del ahorro (arts. 48 y 49 LIRPF;
Manual práctico de Renta 2025, casillas [0435] y [0460]), de modo que las tres fronteras de cada uno
se prueban repartiendo esa suma entre las dos bases y no con una base suelta: si el módulo comparase
solo la base general, el test de `u` fallaría. Como «no resulte superior a» es `<=` (ADR 003 §1.1), el
importe exacto del umbral da los 300 euros por hijo y el céntimo siguiente los deja en `$0.00`; el
punto `u - 0,01` fija que el lado de dentro del umbral también concede la deducción.

| Umbral del art. 14 quáter.3 | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Declaración individual | $34,999.99 | $35,000.00 | $35,000.01 |
| Declaración conjunta | $44,999.99 | $45,000.00 | $45,000.01 |

El importe `$0` se prueba en `$0.00` y en `$0.01`: el primero con las dos bases a cero —el límite se
cumple y la deducción se concede— y el segundo con una base general de `$0.01`, que no cambia el
resultado. El `$0` de salida se fija además en los tres supuestos que lo producen —sin hijos con
derecho, sin residencia en concejo en riesgo de despoblamiento y fuera del límite de base imponible—
porque un importe cero nunca es la ausencia de cálculo.

Las cuantías de 1.500, 1.000 y 300 euros son importes fijos y no umbrales de comparación: se prueban
por su valor exacto y por sus combinaciones con el número de hijos y con el reparto (1.500 ÷ 2 = 750,00;
2 × 1.000 ÷ 2 = 1.000,00; 300 ÷ 3 = 100,00). El prorrateo «por partes iguales» se prueba además con
divisores que no son potencia de dos ni múltiplos del importe, para fijar el redondeo único
(1.500 ÷ 7 = 214,29; 1.000 ÷ 4 = 250,00; 300 ÷ 7 = 42,86) y con un caso que delata el doble redondeo
(1.000 ÷ 3 = 333,33 y no 333,34).

Las dos clases de entrada del ticket se cubren a lo largo del fichero: `zero_divisor` con
`taxpayers_sharing_deduction` a 0 en los tres *scope* —precondición entero ≥ 1 que el módulo blinda
con `Integer.max`, de modo que el reparto no divide por cero y el resultado equivale al de un solo
contribuyente— y `negative_money` con bases imponibles negativas en el art. 14 quáter, que se
conservan con su signo (ADR 003 §4.1) y no impiden cumplir el límite. El contador de hijos negativo
se prueba además en los arts. 9 y 10, donde el módulo lo acota en 0 en lugar de restar.

Los importes esperados están calculados a mano desde el texto de los arts. 9, 10 y 14 quáter del
Decreto Legislativo 2/2014, sin ejecutar el módulo.

## 1. Art. 9. Adopción internacional de menores: 1.500 euros por hijo adoptado

```catala
#[test]
declaration scope Test_W2AS08_Art9_Dos_Hijos_Un_Contribuyente:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Dos_Hijos_Un_Contribuyente:
  # Art. 9.1 y 9.3: 1.500,00 euros por cada uno de los dos hijos adoptados en el ámbito
  # internacional, sin reparto porque solo hay un contribuyente con derecho: 1.500,00 × 2 = 3.000,00.
  definition result.internationally_adopted_children equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Sin_Hijos:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Sin_Hijos:
  # Art. 9.1: sin hijos adoptados en el ámbito internacional en el período impositivo no hay
  # deducción. El importe `$0` se fija aquí en su valor exacto.
  definition result.internationally_adopted_children equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Un_Hijo_Dos_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Un_Hijo_Dos_Contribuyentes:
  # Art. 9.3: con dos contribuyentes con derecho que tributan individualmente la deducción se
  # prorratea por partes iguales: 1.500,00 ÷ 2 = 750,00. Es el escalón inmediatamente superior al
  # cero que alcanza el módulo con un hijo, porque la cuantía legal no tiene céntimos sueltos.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Tres_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Tres_Contribuyentes:
  # Art. 9.3: 1.500,00 ÷ 3 = 500,00 exactos. El caso fija que el reparto se hace en `decimal` y se
  # convierte a `money` una sola vez (ADR 003 §3.d.1): repartir un importe ya redondeado daría el
  # mismo resultado aquí, pero el caso siguiente lo discrimina.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Redondeo_Unico_Siete_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Redondeo_Unico_Siete_Contribuyentes:
  # Art. 9.3: 1.500,00 ÷ 7 = 214,285714…, que con un único redondeo a céntimos es 214,29. Es el caso
  # que delata el doble redondeo: redondear la parte antes de multiplicarla por el hijo daría otro
  # importe, y aquí no hay más que un producto sobre `money` (ADR 003 §3.c.1 y §3.d.1).
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.international_adoption_deduction = $214.29
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Dos_Hijos_Tres_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Dos_Hijos_Tres_Contribuyentes:
  # Art. 9.1 y 9.3: el importe por contribuyente es (1.500,00 × 2) ÷ 3 = 1.000,00. La cuantía se
  # multiplica por el número de hijos antes de repartir, no después.
  definition result.internationally_adopted_children equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Divisor_Cero:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición entero ≥ 1 que el módulo
  # blinda con `Integer.max of (…, 1)` (nota 3). Con 0 no divide por cero y el resultado es el de un
  # solo contribuyente: 1.500,00. El módulo no inventa un resultado para el cero.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art9_Contador_Negativo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction

scope Test_W2AS08_Art9_Contador_Negativo:
  # Frontera inferior del contador de hijos: un valor negativo está fuera de contrato y el módulo lo
  # acota en 0 con `Integer.max` en vez de restar, de modo que la deducción no puede ser negativa
  # (ADR 003 §4.1).
  definition result.internationally_adopted_children equals -1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $0.00
```

## 2. Art. 10. Partos múltiples: 1.000 euros por hijo nacido o adoptado

```catala
#[test]
declaration scope Test_W2AS08_Art10_Gemelos_Un_Contribuyente:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Gemelos_Un_Contribuyente:
  # Art. 10.1: 1.000,00 euros por hijo nacido en el período en un parto múltiple. Dos gemelos son
  # 1.000,00 × 2 = 2.000,00: la deducción se aplica por hijo y no una sola vez por parto.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art10_Trillizos_Dos_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Trillizos_Dos_Contribuyentes:
  # Art. 10.1 y 10.3: tres hijos en un parto múltiple, repartidos por partes iguales entre dos
  # contribuyentes de una unión de hecho que presentan declaración individual: 3.000,00 ÷ 2 = 1.500,00.
  definition result.multiple_birth_children equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art10_Sin_Hijos:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Sin_Hijos:
  # Art. 10.1: sin hijos nacidos o adoptados a consecuencia de un parto múltiple o de dos o más
  # adopciones de la misma fecha no hay deducción: `$0.00` exacto.
  definition result.multiple_birth_children equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art10_Redondeo_Unico_Tres_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Redondeo_Unico_Tres_Contribuyentes:
  # Art. 10.3: 1.000,00 ÷ 3 = 333,333…, que con un único redondeo es 333,33 y no 333,34 (ADR 003
  # §3.d.1). El caso es el que discrimina el reparto en `decimal` frente al reparto de un importe
  # ya redondeado.
  definition result.multiple_birth_children equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2AS08_Art10_Cuatro_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Cuatro_Contribuyentes:
  # Art. 10.3: dos hijos adoptados en la misma fecha y cuatro contribuyentes con derecho:
  # 2.000,00 ÷ 4 = 500,00 exactos, el lado del reparto que no tiene fracción de céntimo.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.multiple_birth_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art10_Divisor_Cero:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Divisor_Cero:
  # Clase `zero_divisor`: con 0 contribuyentes el divisor blindado con `Integer.max` deja el reparto
  # en el de un solo contribuyente y la deducción es 1.000,00 × 2 = 2.000,00, sin dividir por cero.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art10_Contador_Negativo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction

scope Test_W2AS08_Art10_Contador_Negativo:
  # Un contador negativo está fuera de contrato: el módulo lo acota en 0 y la deducción no puede
  # resultar negativa (ADR 003 §4.1).
  definition result.multiple_birth_children equals -2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

## 3. Art. 14 quáter.3. Límite de base imponible en tributación individual: 35.000,00 euros

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Individual_Umbral_Menos_Un_Centimo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Individual_Umbral_Menos_Un_Centimo:
  # Art. 14 quáter.3: 30.000,00 + 4.999,99 = 34.999,99 euros de base imponible, dentro del límite
  # individual, con residencia en concejo en riesgo de despoblamiento y dos segundos hijos:
  # 300,00 × 2 = 600,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Individual_En_El_Umbral:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Individual_En_El_Umbral:
  # Art. 14 quáter.3: 30.000,00 + 5.000,00 = 35.000,00 euros, que «no resulte superior a 35.000
  # euros», así que hay derecho: 300,00 × 2 = 600,00. El límite se mide sobre la suma de las dos
  # bases imponibles (casillas [0435] y [0460]).
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Individual_Umbral_Mas_Un_Centimo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Individual_Umbral_Mas_Un_Centimo:
  # Art. 14 quáter.3: 30.000,00 + 5.000,01 = 35.000,01 euros, un céntimo por encima del límite
  # individual: no hay derecho y la deducción es `$0.00`.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Individual_Con_Base_Conjunta:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Individual_Con_Base_Conjunta:
  # Art. 14 quáter.3: la misma base imponible de 40.000,00 euros (35.000,00 generales + 5.000,00 del
  # ahorro) en tributación individual supera el límite de 35.000, aunque quede por debajo del de
  # 45.000: el umbral aplicable lo decide `filing_mode` y no un tope único. Deducción `$0.00`.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

## 4. Art. 14 quáter.3. Límite de base imponible en tributación conjunta: 45.000,00 euros

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Conjunta_Umbral_Menos_Un_Centimo:
  # Art. 14 quáter.2 y 14 quáter.3: 40.000,00 + 4.999,99 = 44.999,99 euros en tributación conjunta,
  # por debajo del límite de 45.000, con dos hijos y un solo contribuyente con derecho (en conjunta
  # no hay reparto, nota 2): 300,00 × 2 = 600,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Conjunta_En_El_Umbral:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Conjunta_En_El_Umbral:
  # Art. 14 quáter.3: 40.000,00 + 5.000,00 = 45.000,00 euros en tributación conjunta, en el límite:
  # «no resulte superior» es `<=` y hay derecho a 300,00 × 2 = 600,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Conjunta_Umbral_Mas_Un_Centimo:
  # Art. 14 quáter.3: 40.000,00 + 5.000,01 = 45.000,01 euros en tributación conjunta, un céntimo por
  # encima del límite: la deducción es `$0.00` para toda la declaración.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Conjunta_Entre_Los_Dos_Umbrales:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Conjunta_Entre_Los_Dos_Umbrales:
  # Art. 14 quáter.3: 40.000,00 euros de base imponible en tributación conjunta quedan entre los dos
  # umbrales del precepto y dan derecho, igual que en el caso individual simétrico la dejan en cero.
  # Es el caso que fija que el par 35.000 / 45.000 no se colapsa en un umbral único.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

## 5. Art. 14 quáter.1 y 14 quáter.2. Residencia, convivencia, reparto e importes de `$0`

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Sin_Residencia_En_Concejo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Sin_Residencia_En_Concejo:
  # Art. 14 quáter.1: sin residencia habitual en concejo en riesgo de despoblamiento o en crisis
  # demográfica según el Decreto 83/2025 no hay derecho, aunque la base imponible esté muy por debajo
  # del límite y haya segundos hijos: `$0.00`.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Sin_Segundos_Hijos:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Sin_Segundos_Hijos:
  # Art. 14 quáter.1: la deducción es por cada segundo hijo y sucesivos, de modo que con cero segundos
  # hijos no hay importe. `$0.00` exacto, con residencia y base imponible dentro del límite.
  definition result.second_and_later_children_born equals 0
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Bases_A_Cero:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Bases_A_Cero:
  # Art. 14 quáter.3: el importe `$0` de la magnitud comparada se prueba en `$0.00`. Con las dos
  # bases imponibles a cero el límite se cumple y la deducción es plena: 300,00 × 2 = 600,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Base_General_De_Un_Centimo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Base_General_De_Un_Centimo:
  # Art. 14 quáter.3: el otro extremo de la frontera del cero, `$0.01` de base imponible general, que
  # sigue dentro del límite y no altera la deducción: 300,00 × 2 = 600,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Reparto_Tres_Contribuyentes:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Reparto_Tres_Contribuyentes:
  # Art. 14 quáter.2: 300,00 euros por dos segundos hijos, repartidos por partes iguales entre tres
  # contribuyentes con derecho que cumplen los requisitos: 600,00 ÷ 3 = 200,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.depopulation_birth_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Reparto_Redondeo_Unico:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Reparto_Redondeo_Unico:
  # Art. 14 quáter.2: un segundo hijo entre siete contribuyentes: 300,00 ÷ 7 = 42,857142…, que con un
  # único redondeo es 42,86 (ADR 003 §3.d.1). Es el escalón inmediatamente superior al cero que
  # alcanza la deducción, porque la cuantía legal no tiene céntimos sueltos.
  definition result.second_and_later_children_born equals 1
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.depopulation_birth_deduction = $42.86
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Divisor_Cero:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Divisor_Cero:
  # Clase `zero_divisor`: con 0 contribuyentes el divisor blindado con `Integer.max` deja el reparto
  # en el de un solo contribuyente y la deducción es 300,00 × 2 = 600,00, sin dividir por cero.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Bases_Negativas:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Bases_Negativas:
  # Clase `negative_money`: una base imponible general negativa y una del ahorro que no la compensa
  # suman −9.000,00 euros. La base se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1),
  # el límite del art. 14 quáter.3 se cumple y la deducción es plena: 600,00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Bases_Negativas_Fuera_De_Limite:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Bases_Negativas_Fuera_De_Limite:
  # Clase `negative_money`, la otra cara: una base imponible de 50.000,00 euros por encima del límite
  # individual no se corrige con una base del ahorro negativa que la baje hasta 45.000,00 —el umbral
  # aplicable es el de 35.000 y ese ya está superado—: la deducción es `$0.00` y la base negativa no
  # se recorta (ADR 003 §4.1).
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS08_Art14Quater_Contador_Negativo:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction

scope Test_W2AS08_Art14Quater_Contador_Negativo:
  # Frontera inferior del contador: un número negativo de segundos hijos está fuera de contrato y el
  # módulo lo acota en 0 con `Integer.max`, de modo que la deducción no puede ser negativa.
  definition result.second_and_later_children_born equals -3
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
