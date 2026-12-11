> Using Madrid_investment_deductions

# Tests (Coder) — W2-M-15 Deducciones por inversión en nuevas entidades, en entidades del Mercado Alternativo Bursátil y por inversiones de nuevos contribuyentes procedentes del extranjero (arts. 15, 17 y 17 bis)

Cubre los umbrales del ticket que el módulo aplica de verdad: los topes de **9.279,00**, **12.372,00**
y **10.310,00 euros** de los arts. 15.2, 15.4 y 17.1, y los porcentajes del **40 por 100** (art. 15.1),
del **50 por 100** (arts. 15.4 y 15.5) y del **20 por 100** (arts. 17.1 y 17 bis.1). Los dos importes
de cada tope se prueban en `u - 0,01`, `u` y `u + 0,01` **en el espacio de la entrada**: como el tope
recae sobre la deducción ya calculada, el punto superior se alcanza cuando la cantidad invertida da un
céntimo más de deducción —23.197,52 euros al 40 por 100, 24.744,02 al 50 por 100 y 51.550,05 al 20 por
100—, y el inferior cuando da un céntimo menos.

El umbral del **10 por 100** del art. 17.2.b) y el del **40 por 100** del art. 15.3.a) **no se prueban
aquí**: son límites de la participación del contribuyente en el capital social, la `catala-metadata`
congelada no recibe ni la participación ni el capital y llegan resueltos en `requirements_met` como
precondición del llamador (decisiones 4 y 12 del módulo; duda 3 del cierre).

Clase de entrada obligatoria del ticket, `empty_and_singleton_list`: lista vacía de inversiones
(art. 15) y listas de un solo elemento en los tres *scope*. La lista vacía da `$0.00` sin regla
aparte, porque `Decimal.sum` de una lista vacía es cero.

Extremos inferiores: cada salida se prueba en `$0.00` y en `$0.01` de base. Con un céntimo invertido
la deducción es cero en los tres casos —el 40 por 100 de 0,01 son 0,004, el 50 por 100 son 0,005 y el
20 por 100 son 0,002— y hacen falta dos céntimos para que el tipo general valga uno (0,008 → 0,01)
y cinco para que el 20 por 100 llegue al céntimo (0,010). Es el redondeo de `money` de
`src/core/fiscal_types.catala_en.md` §4, no un criterio propio.

Redondeo único (ADR 003 §3.d.1): el porcentaje se aplica en `decimal` y la conversión a `money` se
hace una sola vez por grupo legal. `Test_W2M15_Art15_Single_Rounding_Of_The_Group` lo fija con dos
inversiones de un céntimo —la suma exacta 0,008 da un céntimo de deducción y redondear cada inversión
por separado daría cero— y `Test_W2M15_Art15_Independent_Limits_Of_Both_Types` fija que los tipos del
40 y del 50 por 100 tienen topes independientes (decisión 2 del módulo).

Importes negativos: un dato fuera de dominio —una cantidad invertida negativa— no puede producir una
minoración negativa, y las tres salidas se acotan en `$0` (ADR 003 §4.1).

## 1. Art. 15 — cuantía, tipos y topes

```catala
#[test]
declaration scope Test_W2M15_Art15_Empty_List:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin inversiones no hay cantidad sobre la que
  # aplicar el 40 ni el 50 por 100 y la deducción es cero (decisión 7 del módulo).
  definition result.investments equals []
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Single_General_Investment_40_Percent:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Single_General_Investment_40_Percent:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento, y el 40 por 100 del art. 15.1:
  # 10.000,00 euros invertidos en una sociedad anónima o limitada dan 4.000,00 euros, por debajo del
  # tope de 9.279,00.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $10,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Single_University_Investment_50_Percent:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Single_University_Investment_50_Percent:
  # El 50 por 100 de los apartados 4 y 5: la misma inversión en una sociedad creada o participada por
  # universidades o centros de investigación da 5.000,00 euros, por debajo del tope de 12.372,00.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $10,000.00
       -- university_or_research_entity: true
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Cap_9279_Below:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Cap_9279_Below:
  # Frontera `u - 0,01` del tope de 9.279,00 euros: 23.197,47 euros al 40 por 100 dan 9.278,988, que
  # redondeados una sola vez son 9.278,99, un céntimo por debajo del tope del art. 15.2.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $23,197.47
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $9,278.99
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Cap_9279_Exact:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Cap_9279_Exact:
  # Frontera `u` del tope: 23.197,50 euros al 40 por 100 dan exactamente 9.279,00 euros. Es la lectura
  # literal del art. 15.2 («El límite de deducción aplicable será de 9.279 euros anuales»), que no
  # «supera» nada: el tope recae sobre la deducción, no sobre la cantidad invertida (decisión 5).
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $23,197.50
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $9,279.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Cap_9279_Above:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Cap_9279_Above:
  # Frontera `u + 0,01` del tope: 23.197,52 euros al 40 por 100 darían 9.279,01 y el art. 15.2 los
  # acota en 9.279,00 euros.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $23,197.52
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $9,279.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Cap_12372_Below:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Cap_12372_Below:
  # Frontera `u - 0,01` del tope de 12.372,00 euros: 24.743,98 euros al 50 por 100 dan 12.371,99.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $24,743.98
       -- university_or_research_entity: true
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Cap_12372_Exact:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Cap_12372_Exact:
  # Frontera `u` del tope: 24.744,00 euros al 50 por 100 dan exactamente 12.372,00 euros (arts. 15.4
  # y 15.5).
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $24,744.00
       -- university_or_research_entity: true
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Cap_12372_Above:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Cap_12372_Above:
  # Frontera `u + 0,01` del tope: 24.744,02 euros al 50 por 100 darían 12.372,01 y el art. 15.4 los
  # acota en 12.372,00 euros.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $24,744.02
       -- university_or_research_entity: true
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Independent_Limits_Of_Both_Types:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Independent_Limits_Of_Both_Types:
  # Decisión 2 del módulo: el Manual práctico de Renta 2025 de la AEAT fija que los límites de los
  # tipos de inversión del art. 15 son «distintos e independientes». Con 30.000,00 euros en el tipo
  # general (12.000,00 de deducción, topados en 9.279,00) y otros 30.000,00 en el del 50 por 100
  # (15.000,00, topados en 12.372,00) la deducción es la suma de los dos importes ya acotados.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $30,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }
     ; Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $30,000.00
       -- university_or_research_entity: true
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $21,651.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Single_Rounding_Of_The_Group:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Single_Rounding_Of_The_Group:
  # ADR 003 §3.d.1: dos inversiones de 0,01 euros al 40 por 100 suman 0,008 en `decimal` y dan un
  # céntimo de deducción. Redondear cada inversión por separado daría cero (0,004 + 0,004 → 0,00) y se
  # apartaría del céntimo de la AEAT.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $0.01
       -- university_or_research_entity: false
       -- requirements_met: true
     }
     ; Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $0.01
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Two_General_Investments_Sum:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Two_General_Investments_Sum:
  # Art. 15.1: las cantidades invertidas del ejercicio se acumulan. 10.000,00 y 5.000,00 euros al
  # 40 por 100 dan 4.000,00 y 2.000,00, y 6.000,00 euros de deducción, por debajo del tope.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $10,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }
     ; Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $5,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Requirements_Not_Met:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Requirements_Not_Met:
  # Art. 15.3: los requisitos los acredita el llamador por inversión. Una inversión que no los cumple
  # no suma a la base de la deducción y el resultado es cero (decisión 4 del módulo).
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $10,000.00
       -- university_or_research_entity: false
       -- requirements_met: false
     }]
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Only_Qualifying_Investment_Counts:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Only_Qualifying_Investment_Counts:
  # Una inversión con los requisitos acreditados y otra sin ellos: solo la primera suma. 20.000,00
  # euros al 40 por 100 son 8.000,00 euros de deducción.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $20,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }
     ; Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $50,000.00
       -- university_or_research_entity: true
       -- requirements_met: false
     }]
  assertion result.new_entity_investment_deduction = $8,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Zero_Invested:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Zero_Invested:
  # Extremo inferior del umbral del 40 por 100 en `$0.00`: sin cantidad invertida no hay deducción.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $0.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_One_Cent_Invested:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_One_Cent_Invested:
  # Extremo inferior en `$0.01`: el 40 por 100 de un céntimo son 0,004 y `money` redondea a 0,00, así
  # que la deducción sigue siendo cero.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $0.01
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Two_Cents_Invested:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Two_Cents_Invested:
  # Con dos céntimos invertidos el 40 por 100 son 0,008 y la deducción llega al céntimo: 0,01 euros.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $0.02
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2M15_Art15_Negative_Investment:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Art15_Negative_Investment:
  # Dato fuera de dominio: una cantidad invertida negativa daría -400,00 euros de deducción y la
  # salida se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: -$1,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $0.00
```

## 2. Art. 17 — cuantía y tope

```catala
#[test]
declaration scope Test_W2M15_Art17_Twenty_Percent:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Twenty_Percent:
  # Art. 17.1: el 20 por 100 de las cantidades invertidas. 10.000,00 euros dan 2.000,00, por debajo
  # del tope de 10.310,00.
  definition result.investment_amount equals $10,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Cap_10310_Below:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Cap_10310_Below:
  # Frontera `u - 0,01` del tope: 51.549,95 euros al 20 por 100 dan 10.309,99, un céntimo por debajo
  # del máximo de deducción del art. 17.1.
  definition result.investment_amount equals $51,549.95
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,309.99
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Cap_10310_Exact:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Cap_10310_Exact:
  # Frontera `u`: 51.550,00 euros al 20 por 100 dan exactamente 10.310,00 euros de deducción.
  definition result.investment_amount equals $51,550.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,310.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Cap_10310_Above:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Cap_10310_Above:
  # Frontera `u + 0,01`: 51.550,05 euros al 20 por 100 darían 10.310,01 y el art. 17.1 los acota en
  # 10.310,00 euros.
  definition result.investment_amount equals $51,550.05
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,310.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Single_Rounding:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Single_Rounding:
  # ADR 003 §3.d.1: el 20 por 100 de 1.000,03 euros son 200,006, que redondeados una sola vez son
  # 200,01 euros.
  definition result.investment_amount equals $1,000.03
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Zero_Invested:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Zero_Invested:
  # Extremo inferior del umbral del 20 por 100 en `$0.00`: sin cantidad invertida no hay deducción.
  definition result.investment_amount equals $0.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17_One_Cent_Invested:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_One_Cent_Invested:
  # Extremo inferior en `$0.01`: el 20 por 100 de un céntimo son 0,002 y la deducción redondea a
  # 0,00 euros.
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Five_Cents_Invested:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Five_Cents_Invested:
  # Con cinco céntimos invertidos el 20 por 100 son 0,010 y la deducción llega al céntimo: 0,01 euros.
  definition result.investment_amount equals $0.05
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Requirements_Not_Met:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Requirements_Not_Met:
  # Art. 17.2 y 17.3: sin los requisitos del precepto no hay deducción, aunque haya inversión.
  definition result.investment_amount equals $10,000.00
  definition result.requirements_met equals false
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17_Negative_Investment:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction

scope Test_W2M15_Art17_Negative_Investment:
  # Una cantidad invertida negativa daría -200,00 euros de deducción y la salida se acota en `$0`
  # (ADR 003 §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```

## 3. Art. 17 bis — cuantía, ausencia de tope e incompatibilidad

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Twenty_Percent:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Twenty_Percent:
  # Art. 17 bis.1: el 20 por 100 del valor de adquisición. 100.000,00 euros dan 20.000,00 euros.
  definition result.acquisition_value equals $100,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_No_Maximum:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_No_Maximum:
  # Decisión 14 del módulo: el precepto no fija ningún máximo y no se le añade uno. Un valor de
  # adquisición de 500.000,00 euros da 100.000,00 euros de deducción, por encima de los tres topes de
  # los arts. 15 y 17.
  definition result.acquisition_value equals $500,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $100,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Zero_Acquisition_Value:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Zero_Acquisition_Value:
  # Extremo inferior del umbral del 20 por 100 en `$0.00`: sin valor de adquisición no hay deducción.
  definition result.acquisition_value equals $0.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_One_Cent_Acquisition_Value:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_One_Cent_Acquisition_Value:
  # Extremo inferior en `$0.01`: el 20 por 100 de un céntimo son 0,002 y la deducción redondea a
  # 0,00 euros.
  definition result.acquisition_value equals $0.01
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Five_Cents_Acquisition_Value:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Five_Cents_Acquisition_Value:
  # Con cinco céntimos de valor de adquisición el 20 por 100 son 0,010 y la deducción llega al
  # céntimo: 0,01 euros.
  definition result.acquisition_value equals $0.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Requirements_Not_Met:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Requirements_Not_Met:
  # Art. 17 bis.2 a 17 bis.4: sin los requisitos del precepto no hay deducción.
  definition result.acquisition_value equals $100,000.00
  definition result.requirements_met equals false
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Incompatible_With_Articles_15_And_17:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Incompatible_With_Articles_15_And_17:
  # Art. 17 bis.5: si el contribuyente aplica las deducciones de los arts. 15 o 17 sobre las mismas
  # inversiones, la del art. 17 bis no procede aunque cumpla todos los requisitos del apartado 2. La
  # incompatibilidad es la última excepción de la cadena y prevalece sobre el supuesto con derecho
  # (decisión 13 del módulo; AGENTS.md §1.2).
  definition result.acquisition_value equals $100,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals true
  assertion result.new_resident_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Articles_15_And_17_Not_Applied:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Articles_15_And_17_Not_Applied:
  # El otro lado de la incompatibilidad: si no se han aplicado las deducciones de los arts. 15 y 17,
  # la del art. 17 bis se practica con su cuantía íntegra.
  definition result.acquisition_value equals $100,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Negative_Acquisition_Value:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Negative_Acquisition_Value:
  # Un valor de adquisición negativo daría -200,00 euros de deducción y la salida se acota en `$0`
  # (ADR 003 §4.1).
  definition result.acquisition_value equals -$1,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Just_Above_First_Cap:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Just_Above_First_Cap:
  # Frontera de 9.279,00 euros vista desde el art. 17 bis, que no tiene tope: un valor de adquisición
  # de 46.395,05 euros da 9.279,01 euros. El tope del art. 15.2 no alcanza a este precepto (decisión
  # 14 del módulo), así que la salida supera el umbral del vecino en un céntimo.
  definition result.acquisition_value equals $46,395.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $9,279.01
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Just_Above_Second_Cap:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Just_Above_Second_Cap:
  # Misma frontera para el tope de 10.310,00 euros del art. 17.1: 51.550,05 euros al 20 por 100 dan
  # 10.310,01 euros, que este precepto no recorta.
  definition result.acquisition_value equals $51,550.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $10,310.01
```

```catala
#[test]
declaration scope Test_W2M15_Art17bis_Just_Above_Third_Cap:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction

scope Test_W2M15_Art17bis_Just_Above_Third_Cap:
  # Y para los 12.372,00 euros de los arts. 15.4 y 15.5: 61.860,05 euros al 20 por 100 dan 12.372,01
  # euros sin tope.
  definition result.acquisition_value equals $61,860.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $12,372.01
```

```catala
#[test]
declaration scope Test_W2M15_Audit_Negative_General_Investment_Does_Not_Reduce:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Audit_Negative_General_Investment_Does_Not_Reduce:
  # Auditoría de la Oleada 2A: una inversión con importe negativo está fuera de contrato y no puede
  # restar de la deducción de las demás (ADR 003 §4.1 y §4.4). Con +1.000,00 y −1.000,00 en la cesta
  # general la deducción es 0,40 × 1.000,00 = $400.00, no $0.00.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $1,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     };
     Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: -$1,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2M15_Audit_Negative_Research_Investment_Does_Not_Reduce_General_Basket:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction

scope Test_W2M15_Audit_Negative_Research_Investment_Does_Not_Reduce_General_Basket:
  # El importe negativo de la cesta del 50 por 100 no puede comerse la cesta del 40 por 100: cada
  # cesta se acota en `$0` antes de sumarse. 0,40 × 1.000,00 + max(0; 0,50 × −1.000,00) = $400.00.
  definition result.investments equals
    [Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: $1,000.00
       -- university_or_research_entity: false
       -- requirements_met: true
     };
     Madrid_investment_deductions.MadridEntityInvestment {
       -- investment_amount: -$1,000.00
       -- university_or_research_entity: true
       -- requirements_met: true
     }]
  assertion result.new_entity_investment_deduction = $400.00
```
