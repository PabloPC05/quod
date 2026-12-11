> Using Aragon_depopulation_residence_deduction
> Using Fiscal_types

# Tests de frontera — W2-AR-13. Deducción por residencia en determinados municipios

Los tres umbrales en dinero del ticket —35.000, 50.000 y 4.000 euros— se prueban en `u-0.01`, `u` y
`u+0.01` sobre la entrada que cada uno mide: la suma de la base liquidable general y de la base
liquidable del ahorro en la declaración individual, la misma suma en la conjunta y, por separado, la
base imponible del ahorro, que el artículo compara con 4.000 euros «sea cual sea la modalidad de
declaración». La cuantía legal en `money` —600 euros— se prueba con su importe exacto en la
declaración individual y en la conjunta, y la suma de bases en `$0` y `$0.01`.

Los operadores salen del texto, no del número (ADR 003 §1.1): «inferior a» es `<`, de modo que
35.000,00 y 50.000,00 euros exactos quedan fuera del beneficio, y «no supere» es `<=`, de modo que
4.000,00 euros exactos siguen dando derecho y 4.000,01 lo pierden. La cuantía es por contribuyente
—«será aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos»—, así que
la declaración conjunta con un solo contribuyente que cumple da 600 euros y con dos da 1.200.

La clase de entrada del ticket, `negative_money`, se cubre con una base general negativa y con una base
imponible del ahorro negativa: la suma de bases se conserva con su signo (arts. 48.a y 50.3 LIRPF,
ADR 003 §4.1), el límite de 35.000 euros se cumple igual y la base imponible del ahorro no supera
4.000 euros. El suelo en `$0` de la deducción se prueba con un número de contribuyentes negativo, que
está fuera del dominio del contrato.

Los importes esperados están calculados a mano desde el apartado 8 del artículo 160-2, sin ejecutar el
módulo.

## Suma de bases liquidables en declaración individual: 35.000 euros

```catala
#[test]
declaration scope Test_W2AR13_Individual_Suma_Frontera_Menos:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Individual_Suma_Frontera_Menos:
  definition result.general_taxable_base equals $34,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # u-0.01 del umbral de 35.000 euros en individual: 34.999,99 es «inferior a 35.000» y la base
  # imponible del ahorro está en el límite de 4.000 euros, que también se cumple.
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR13_Individual_Suma_Frontera_U:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Individual_Suma_Frontera_U:
  definition result.general_taxable_base equals $35,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # u del umbral en individual: la suma de 35.000,00 euros exactos no es «inferior a 35.000» y el
  # beneficio no se practica.
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR13_Individual_Suma_Frontera_Mas:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Individual_Suma_Frontera_Mas:
  definition result.general_taxable_base equals $35,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # u+0.01 del umbral en individual: por encima del límite de renta no hay deducción.
  assertion result.depopulation_residence_deduction = $0.00
```

## Suma de bases liquidables en declaración conjunta: 50.000 euros

```catala
#[test]
declaration scope Test_W2AR13_Conjunta_Suma_Frontera_Menos:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Conjunta_Suma_Frontera_Menos:
  definition result.general_taxable_base equals $49,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 2
  # u-0.01 del umbral de 50.000 euros en conjunta: el límite se cumple y la cuantía es por cada
  # contribuyente que cumple los requisitos: 2 × 600,00 = 1.200,00.
  assertion result.depopulation_residence_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AR13_Conjunta_Suma_Frontera_U:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Conjunta_Suma_Frontera_U:
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 2
  # u del umbral en conjunta: 50.000,00 euros exactos no son «inferiores a 50.000».
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR13_Conjunta_Suma_Frontera_Mas:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Conjunta_Suma_Frontera_Mas:
  definition result.general_taxable_base equals $50,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 2
  # u+0.01 del umbral en conjunta: por encima del límite de renta no hay deducción.
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR13_Conjunta_Limite_De_Individual_No_Aplica:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Conjunta_Limite_De_Individual_No_Aplica:
  definition result.general_taxable_base equals $34,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 2
  # El umbral de la declaración conjunta es 50.000 y no 35.000: la misma suma que en individual se
  # queda en el límite de 35.000 euros sigue dando derecho en conjunta, y por los dos contribuyentes.
  assertion result.depopulation_residence_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AR13_Conjunta_Un_Solo_Contribuyente:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Conjunta_Un_Solo_Contribuyente:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 1
  # Art. 160-2.8, último inciso: en tributación conjunta la cuantía se aplica «por cada uno de los
  # contribuyentes que cumpla los requisitos establecidos». Si solo uno los cumple, la deducción es
  # de 600 euros y no de 1.200. La suma de bases es 40.000,00, por debajo de los 50.000 de la
  # conjunta.
  assertion result.depopulation_residence_deduction = $600.00
```

## Base imponible del ahorro: 4.000 euros, sea cual sea la modalidad

```catala
#[test]
declaration scope Test_W2AR13_Ahorro_Frontera_Menos:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Ahorro_Frontera_Menos:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $3,999.99
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # u-0.01 del límite de la base imponible del ahorro: 3.999,99 «no supera» los 4.000 euros.
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR13_Ahorro_Frontera_U:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Ahorro_Frontera_U:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # u del límite de la base imponible del ahorro: «no supere» es `<=` (ADR 003 §1.1), así que el
  # importe exacto de 4.000 euros sigue dando derecho a la deducción.
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR13_Ahorro_Frontera_Mas:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Ahorro_Frontera_Mas:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # u+0.01 del límite de la base imponible del ahorro: 4.000,01 euros lo superan aunque la suma de
  # bases esté muy por debajo del umbral de renta, y la deducción no se practica.
  assertion result.depopulation_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR13_Ahorro_Conjunta_Frontera_Mas:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Ahorro_Conjunta_Frontera_Mas:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 2
  # El límite de 4.000 euros es «sea cual sea la modalidad de declaración»: en conjunta corta igual
  # que en individual.
  assertion result.depopulation_residence_deduction = $0.00
```

## Suma de bases en `$0` y en `$0.01`

```catala
#[test]
declaration scope Test_W2AR13_Suma_Bases_Cero:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Suma_Bases_Cero:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # Suma de bases en $0 y base imponible del ahorro en $0: los dos límites se cumplen y la deducción
  # es la cuantía legal completa.
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR13_Suma_Bases_Un_Centimo:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Suma_Bases_Un_Centimo:
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # Suma de bases en $0.01: sigue siendo inferior a 35.000 euros y el beneficio es completo.
  assertion result.depopulation_residence_deduction = $600.00
```

## Clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_W2AR13_Base_General_Negativa:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Base_General_Negativa:
  definition result.general_taxable_base equals -$20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) se conserva con su
  # signo: la suma queda por debajo del umbral, el límite de renta se cumple y la base no se recorta.
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR13_Base_Ahorro_Negativa:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Base_Ahorro_Negativa:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals -$100.00
  definition result.filing_mode equals Individual
  definition result.contributors_meeting_requirements equals 1
  # Una base imponible del ahorro negativa no supera los 4.000 euros: la condición se cumple y el
  # signo del dato no se traslada a la deducción.
  assertion result.depopulation_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR13_Contribuyentes_Negativos_Suelo_Cero:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Contribuyentes_Negativos_Suelo_Cero:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals -1
  # Un número de contribuyentes negativo está fuera del dominio del contrato (el llamador cuenta
  # personas), pero el producto no puede devolver una deducción negativa que la cuota líquida
  # tendría que sumar: el suelo en `$0` del ADR 003 §4.1 lo impide.
  assertion result.depopulation_residence_deduction = $0.00
```

## Sin contribuyentes que cumplan los requisitos del art. 160-1

```catala
#[test]
declaration scope Test_W2AR13_Cero_Contribuyentes:
  output result scope Aragon_depopulation_residence_deduction.AragonDepopulationResidenceDeduction
scope Test_W2AR13_Cero_Contribuyentes:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.contributors_meeting_requirements equals 0
  # Ningún contribuyente de la unidad familiar cumple los requisitos del art. 160-1.2, párrafo
  # segundo, y del art. 160-1.3: los límites de renta se cumplen, pero la cuantía por contribuyente
  # no se aplica a nadie.
  assertion result.depopulation_residence_deduction = $0.00
```
