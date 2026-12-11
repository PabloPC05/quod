> Using Andalucia_disability_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AN-07 Deducciones por discapacidad del contribuyente y de su cónyuge o pareja

Umbrales con céntimos del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`: los 25.000 euros de los
arts. 16.2 y 17.2 en tributación individual y los 30.000 euros de los mismos apartados en conjunta. Los
dos se miden sobre la suma de las bases imponibles general y del ahorro, de modo que las tres fronteras
de cada uno se prueban contra esa suma —con una sola base y con las dos repartidas— y no contra una
base suelta. El importe `$0` se prueba en `$0` y en `$0.01`.

El tercer umbral del ticket, el 65 %, es un corte del grado de discapacidad y no un importe: se prueba
en los tres valores de `Fiscal_types.DisabilityLevel` que lo rodean —`Between33And65` (por debajo),
`AtLeast65` (en el umbral y por encima, «igual o superior al 65%») y `None` (sin grado reconocido)—, y
en las dos deducciones a la vez, porque el arts. 16.1 admite el 33 % y el art. 17.1 no.

Las cuantías de 150 y 100 euros son importes fijos, no umbrales: se prueban por su valor exacto. La
clase de entrada `negative_money` del ticket se cubre con una base imponible general negativa —que se
conserva con su signo y deja la suma por debajo del límite (ADR 003 §4.1)— y con su combinación con el
requisito del grado. El supuesto del art. 17.3 —haber aplicado la deducción del art. 16— no se prueba
aquí como entrada: el backlog lo declara en `incompatibilities` con `chooser: "contribuyente"` y lo
resuelve el llamador (ADR 004 §2), no el módulo.

Los importes esperados están calculados a mano desde los arts. 3, 16 y 17 de la Ley 5/2021, sin
ejecutar el módulo.

## Artículo 16 — 150 euros y límite de la suma de bases imponibles

### Art. 3.1 y 16.1 — la cuantía y el grado del 33 por ciento

```catala
#[test]
declaration scope Test_W2AN07_Art16_Between_33_And_65:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Between_33_And_65:
  # Arts. 3.1 y 16.1: un grado reconocido del 33 por ciento sin llegar al 65 basta para la deducción
  # del art. 16, que no exige más que «la consideración de persona con discapacidad». Es también el
  # caso de suma de bases en `$0` + `$0`.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_At_Least_65:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_At_Least_65:
  # El grado del 65 por ciento o superior también entra en el art. 16: la cuantía no cambia con el
  # grado, los 150 euros son fijos.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_No_Disability:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_No_Disability:
  # Frontera inferior del grado: `None` es no tener la consideración de persona con discapacidad del
  # art. 3.1, así que no hay deducción aunque el límite de renta se cumpla.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Sum_Of_Bases_One_Cent:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Sum_Of_Bases_One_Cent:
  # Frontera inferior de la suma de bases por encima de cero: con 0,01 euros en la base del ahorro la
  # suma sigue muy por debajo del umbral y la deducción es la del art. 16.1.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

### Art. 16.2 en tributación individual — frontera de los 25.000 euros

```catala
#[test]
declaration scope Test_W2AN07_Art16_Individual_24_999_99:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Individual_24_999_99:
  # u - 0,01 del umbral en individual: 24.999,99 euros están dentro del límite del art. 16.2.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Individual_25_000_00:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Individual_25_000_00:
  # u del umbral en individual: «no sea superior a 25.000 euros» es `<=` (ADR 003 §1.1), así que la
  # suma exacta de 25.000,00 euros sigue dando derecho a los 150 euros.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Individual_25_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Individual_25_000_01:
  # u + 0,01 del umbral en individual: 25.000,01 euros superan el límite del art. 16.2 y no hay
  # deducción aunque el grado de discapacidad esté reconocido.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Individual_At_Limit_Split_Bases:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Individual_At_Limit_Split_Bases:
  # El límite se mide sobre la SUMA de las dos bases: 12.500,00 + 12.500,00 = 25.000,00 euros, justo
  # en el umbral individual y dentro.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Individual_Split_Bases_Over_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Individual_Split_Bases_Over_Limit:
  # 24.999,99 de base general + 0,02 de base del ahorro son 25.000,01 euros: cada base por separado
  # está muy por debajo del umbral, pero la suma queda fuera y la deducción es cero.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Individual_30_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Individual_30_000_01:
  # El umbral de 30.000 euros es el de la tributación conjunta: con 30.000,01 euros de suma de bases y
  # modalidad individual no hay deducción, aunque el mismo importe en conjunta sí la daría.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

### Art. 16.2 en tributación conjunta — frontera de los 30.000 euros

```catala
#[test]
declaration scope Test_W2AN07_Art16_Joint_29_999_99:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Joint_29_999_99:
  # u - 0,01 del umbral en conjunta: 29.999,99 euros están dentro del límite y la deducción es la del
  # art. 16.1.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Joint_30_000_00:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Joint_30_000_00:
  # u del umbral en conjunta: «no sea superior a 30.000 euros en caso de tributación conjunta» es `<=`,
  # de modo que los 30.000,00 exactos dan derecho a los 150 euros. Se reparte entre las dos bases para
  # probar la suma.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Integrador_Art16_Joint_30_000_00_Literal:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Integrador_Art16_Joint_30_000_00_Literal:
  # Integrador: el punto u del umbral en conjunta con el literal entero en la base general
  # (check_boundaries). «No sea superior a 30.000 euros»: 30.000,00 exactos dan derecho. 150,00.
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Joint_30_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Joint_30_000_01:
  # u + 0,01 del umbral en conjunta: 30.000,01 euros superan el límite del art. 16.2 y no hay
  # deducción.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Joint_25_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Joint_25_000_01:
  # El importe que queda fuera del umbral individual (25.000,01) está dentro del conjunto: el módulo
  # lee el límite de la modalidad que llega en `filing_mode` y no aplica un único tope de 25.000.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.taxpayer_disability_deduction = $150.00
```

### Clase `negative_money`

```catala
#[test]
declaration scope Test_W2AN07_Art16_Negative_General_Base:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Negative_General_Base:
  # Clase `negative_money`: una base imponible general negativa se conserva con su signo (arts. 48.a y
  # 50.3 LIRPF, ADR 003 §4.1). La suma queda en -$9,999.99, el límite del art. 16.2 se cumple igual y
  # la deducción del art. 16.1 se practica. La base no se recorta en el módulo.
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art16_Negative_General_Base_No_Disability:
  output result scope Andalucia_disability_deductions.AndaluciaTaxpayerDisabilityDeduction
scope Test_W2AN07_Art16_Negative_General_Base_No_Disability:
  # Una base negativa no sustituye al requisito del grado: sin la consideración de persona con
  # discapacidad del art. 3.1 la deducción es cero aunque el límite de renta se cumpla de sobra.
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.taxpayer_disability_deduction = $0.00
```

## Artículo 17 — 100 euros, grado del 65 por ciento del cónyuge o pareja y límite de bases

### Art. 17.1 — el grado del 65 por ciento y el cónyuge que no declara individualmente

```catala
#[test]
declaration scope Test_W2AN07_Art17_Base_Case:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Base_Case:
  # Art. 17.1: cónyuge con un grado del 65 por ciento que no es declarante por tributación individual y
  # suma de bases en `$0` + `$0`. Son los 100 euros del artículo.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Sum_Of_Bases_One_Cent:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Sum_Of_Bases_One_Cent:
  # Frontera inferior de la suma de bases por encima de cero: 0,01 euros están dentro del límite del
  # art. 17.2 y la deducción es la del art. 17.1.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Between_33_And_65:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Between_33_And_65:
  # El corte del 65 por ciento es propio del art. 17: un grado del 33 por ciento sin llegar al 65 no da
  # los 100 euros, aunque sí diera los 150 del art. 16. «Igual o superior al 65%» deja fuera el tramo
  # intermedio.
  definition result.spouse_or_partner_disability_level equals Between33And65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_No_Disability:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_No_Disability:
  # Sin grado de discapacidad reconocido (`None`) no hay deducción del art. 17.
  definition result.spouse_or_partner_disability_level equals None
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Spouse_Files_Individual_Return:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Spouse_Files_Individual_Return:
  # Art. 17.1: el cónyuge o pareja «no sea declarante por tributación individual del impuesto en el
  # ejercicio». Con el grado del 65 por ciento pero declarando individualmente, no hay deducción.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Spouse_Files_Return_And_Over_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Spouse_Files_Return_And_Over_Limit:
  # Los dos requisitos fallan a la vez —el cónyuge es declarante individual y la suma de bases supera
  # los 25.000 euros—: la deducción es cero sin que el módulo tenga que elegir qué requisito cede.
  definition result.spouse_or_partner_disability_level equals Between33And65
  definition result.spouse_or_partner_files_individual_return equals true
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

### Art. 17.2 en tributación individual — frontera de los 25.000 euros

```catala
#[test]
declaration scope Test_W2AN07_Art17_Individual_24_999_99:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Individual_24_999_99:
  # u - 0,01 del umbral en individual: 24.999,99 euros están dentro del límite del art. 17.2.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Individual_25_000_00:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Individual_25_000_00:
  # u del umbral en individual: 25.000,00 euros exactos siguen dentro porque «no sea superior» es `<=`
  # (ADR 003 §1.1).
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Individual_25_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Individual_25_000_01:
  # u + 0,01 del umbral en individual: 25.000,01 euros superan el límite del art. 17.2 y no hay
  # deducción aunque el cónyuge cumpla el resto de requisitos.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Individual_At_Limit_Split_Bases:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Individual_At_Limit_Split_Bases:
  # La suma de las dos bases en el límite exacto: 12.500,00 + 12.500,00 = 25.000,00 euros, dentro del
  # umbral individual del art. 17.2.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.00
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Individual_Split_Bases_Over_Limit:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Individual_Split_Bases_Over_Limit:
  # 24.999,99 de base general + 0,02 de base del ahorro son 25.000,01 euros: la suma queda fuera del
  # umbral del art. 17.2 aunque ninguna base llegue al límite por sí sola.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```

### Art. 17.2 en tributación conjunta — frontera de los 30.000 euros

```catala
#[test]
declaration scope Test_W2AN07_Art17_Joint_29_999_99:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Joint_29_999_99:
  # u - 0,01 del umbral en conjunta: 29.999,99 euros están dentro y la deducción es la del art. 17.1.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Joint_30_000_00:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Joint_30_000_00:
  # u del umbral en conjunta: los 30.000,00 euros exactos dan derecho a los 100 euros del art. 17.1.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Joint_30_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Joint_30_000_01:
  # u + 0,01 del umbral en conjunta: 30.000,01 euros superan el límite del art. 17.2 y no hay
  # deducción.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Joint_25_000_01:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Joint_25_000_01:
  # El importe que queda fuera del umbral individual (25.000,01) está dentro del conjunto: la modalidad
  # de `filing_mode` decide el umbral y no hay un tope único para los dos casos.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.spouse_disability_deduction = $100.00
```

### Clase `negative_money`

```catala
#[test]
declaration scope Test_W2AN07_Art17_Negative_General_Base:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Negative_General_Base:
  # Clase `negative_money`: la base imponible general negativa se conserva con su signo (ADR 003
  # §4.1), la suma queda en -$19,999.99 y el límite del art. 17.2 se cumple igual, así que se practica
  # la deducción del art. 17.1.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals false
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN07_Art17_Negative_General_Base_Spouse_Files_Return:
  output result scope Andalucia_disability_deductions.AndaluciaSpouseDisabilityDeduction
scope Test_W2AN07_Art17_Negative_General_Base_Spouse_Files_Return:
  # Una base negativa no suple el requisito del art. 17.1: si el cónyuge es declarante por tributación
  # individual la deducción es cero aunque la suma de bases sea negativa.
  definition result.spouse_or_partner_disability_level equals AtLeast65
  definition result.spouse_or_partner_files_individual_return equals true
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.spouse_disability_deduction = $0.00
```
