> Using Catalonia_environment_and_forest_deductions

# Tests (Coder) — W2-CT-09 Donaciones ambientales e inversiones forestales (arts. 612-8 y 612-14)

Los dos umbrales del ticket son sendos porcentajes del texto: el 15 % de la base de la deducción
(«una deducción del 15 % de las cantidades donadas», art. 612-8.1; «una deducción del 15%», art.
612-14.1) y el 5 % de la cuota íntegra autonómica («con el límite máximo del 5 % de la cuota íntegra
autonómica», art. 612-8.1; «con el límite máximo del 5%», art. 612-14.1). El 5 % es el tope que muerde
y se prueba con los tres puntos de frontera donde empieza a morder y por sus dos lados, tomando una
cuota íntegra autonómica de 90.000,00 euros cuyo 5 % son 4.500,00: donaciones de 29.999,93,
30.000,00 y 30.000,07 euros, cuyo 15 % son 4.499,99, 4.500,00 y 4.500,01. Y se prueba también desde
la cuota, con 89.999,80 euros (5 % = 4.499,99) y 90.000,20 euros (5 % = 4.500,01) frente a una
donación que da 4.500,00. El `u+0.01` de un tope no es alcanzable como resultado —`Decimal.min`
devuelve el tope—, de modo que se comprueba que el límite devuelve al importe legal.

El 15 % no tiene desigualdad que elegir, así que sus puntos de frontera son los del importe que
produce: con una base de 1.000,00 euros la deducción es de 150,00 y se prueban 999,93 (149,99) y
1.000,07 (150,01). Se añaden los dos céntimos del redondeo de cada producto, que es el punto donde un
producto encadenado sobre `money` se delataría: `1.000,02 × 15 % = 150,003 → 150,00`,
`1.000,04 × 15 % = 150,006 → 150,01`, `100.000,05 × 5 % = 5.000,0025 → 5.000,00` y
`100.000,14 × 5 % = 5.000,007 → 5.000,01`.

Las dos entradas de cada contrato son:

- `environment_donations_paid` / `forest_investment_paid`: art. 612-8.1 y art. 612-14.1: las
  cantidades donadas a fundaciones o asociaciones del censo de entidades ambientales del departamento
  competente en materia de medio ambiente, y las cantidades invertidas en inversiones no productivas y
  en prevención de incendios por titulares de terrenos forestales con instrumento de ordenación
  forestal aprobado y vigente, ya calificadas por el llamador.
- `regional_gross_tax`: art. 73 LIRPF: la cuota íntegra autonómica completa de la que se mide el
  límite del 5 %.

Clase de entrada del ticket: `negative_money` —donación, inversión y cuota en negativo, que la
deducción no puede convertir en una minoración negativa (ADR 003 §4.1)—. El módulo no divide ni
prorratea, así que la clase `zero_divisor` no se ejercita; en su lugar se cubren los dos ceros que
pueden colapsar los productos de cada `scope`: la base de la deducción y la cuota del límite, cada una
en `$0` y en `$0.01`.

Los importes esperados están calculados a mano desde los arts. 612-8.1 y 612-14.1 del Decreto
Legislativo 1/2024, sin ejecutar el módulo: `min(15 % × base; 5 % × cuota íntegra autonómica)`, cada
producto compuesto una sola vez en `decimal` y convertido a `money` una sola vez (ADR 003 §3.d.1).

## Art. 612-8 — base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Base_Cero_Sin_Deduccion:
  output donations_base content money
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Base_Cero_Sin_Deduccion:
  # Art. 612-8.1: la base de la deducción son las cantidades donadas; sin donaciones no hay ninguna
  # cantidad que deducir, por mucha cuota íntegra autonómica que haya.
  definition donations_base equals $0
  definition result.environment_donations_paid equals donations_base
  definition result.regional_gross_tax equals $100,000.00
  # $0.00 × 15 % = $0.00 frente a un límite de 5.000,00.
  assertion result.environment_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Base_Un_Centimo_Sin_Deduccion:
  output donations_base content money
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Base_Un_Centimo_Sin_Deduccion:
  # El 15 % de un céntimo son 0,0015 euros: no llega al céntimo y la deducción es cero.
  definition donations_base equals $0.01
  definition result.environment_donations_paid equals donations_base
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $0.00
```

## Art. 612-8 — cuota íntegra autonómica en cero y en un céntimo: límite nulo

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Cuota_Cero_Limite_Nulo:
  # Sin cuota íntegra autonómica el 5 % del art. 612-8.1 es $0, de modo que el tope devuelve a cero
  # una deducción que sin él valdría 15.000,00 euros.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Cuota_Cero_Limite_Nulo:
  definition result.environment_donations_paid equals $100,000.00
  definition result.regional_gross_tax equals $0
  assertion result.environment_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Cuota_Un_Centimo_Limite_Nulo:
  # El 5 % de un céntimo son 0,0005 euros: se redondea a cero y el tope sigue anulando la deducción.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Cuota_Un_Centimo_Limite_Nulo:
  definition result.environment_donations_paid equals $100,000.00
  definition result.regional_gross_tax equals $0.01
  assertion result.environment_donations_deduction = $0.00
```

## Art. 612-8 — el 15 % de las cantidades donadas

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Quince_U_Menos:
  # u-0.01 del 15 %: 999,93 × 15 % = 149,9895, un céntimo por debajo de la cuantía de 150,00.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Quince_U_Menos:
  definition result.environment_donations_paid equals $999.93
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Quince_U:
  # u: 1.000,00 × 15 % = 150,00 exactos, con el tope del 5 % muy por encima (5.000,00).
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Quince_U:
  definition result.environment_donations_paid equals $1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Quince_U_Mas:
  # u+0.01: 1.000,07 × 15 % = 150,0105 y el céntimo se redondea al alza una sola vez.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Quince_U_Mas:
  definition result.environment_donations_paid equals $1,000.07
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $150.01
```

## Art. 612-8 — el tope del 5 % de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Limite_Cinco_U_Menos:
  # u-0.01: 29.999,93 × 15 % = 4.499,99, un céntimo por debajo del tope de 4.500,00 (el 5 % de
  # 90.000,00). El tope no muerde y se deduce el producto.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Limite_Cinco_U_Menos:
  definition result.environment_donations_paid equals $29,999.93
  definition result.regional_gross_tax equals $90,000.00
  assertion result.environment_donations_deduction = $4,499.99
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Limite_Cinco_U:
  # u: 30.000,00 × 15 % = 4.500,00, exactamente el tope del art. 612-8.1.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Limite_Cinco_U:
  definition result.environment_donations_paid equals $30,000.00
  definition result.regional_gross_tax equals $90,000.00
  assertion result.environment_donations_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Limite_Cinco_U_Mas:
  # u+0.01: 30.000,07 × 15 % = 4.500,01 y el tope lo devuelve a 4.500,00. El punto u+0.01 de un tope
  # no es alcanzable como resultado; que el tope acota la deducción —y no la base— lo fija que el
  # 15 % se calcula sobre la donación entera.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Limite_Cinco_U_Mas:
  definition result.environment_donations_paid equals $30,000.07
  definition result.regional_gross_tax equals $90,000.00
  assertion result.environment_donations_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Limite_Por_La_Cuota_U_Menos:
  # El mismo umbral desde el otro lado: 89.999,80 × 5 % = 4.499,99 de tope frente a los 4.500,00 del
  # 15 % de la donación. Muerde el tope por un céntimo.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Limite_Por_La_Cuota_U_Menos:
  definition result.environment_donations_paid equals $30,000.00
  definition result.regional_gross_tax equals $89,999.80
  assertion result.environment_donations_deduction = $4,499.99
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Limite_Por_La_Cuota_U_Mas:
  # 90.000,20 × 5 % = 4.500,01 de tope, un céntimo por encima de los 4.500,00 del producto: el tope
  # vuelve a no morder y se deduce el 15 % de la donación.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Limite_Por_La_Cuota_U_Mas:
  definition result.environment_donations_paid equals $30,000.00
  definition result.regional_gross_tax equals $90,000.20
  assertion result.environment_donations_deduction = $4,500.00
```

## Art. 612-8 — redondeo único de cada importe legal

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Redondeo_Del_Producto_A_La_Baja:
  # 1.000,02 × 15 % = 150,003: se redondea al céntimo una sola vez y la deducción es 150,00.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Redondeo_Del_Producto_A_La_Baja:
  definition result.environment_donations_paid equals $1,000.02
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Redondeo_Del_Producto_Al_Alza:
  # 1.000,04 × 15 % = 150,006: la fracción de céntimo supera la mitad y se redondea a 150,01.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Redondeo_Del_Producto_Al_Alza:
  definition result.environment_donations_paid equals $1,000.04
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $150.01
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Redondeo_Del_Limite_A_La_Baja:
  # El tope también es un importe legal con un solo redondeo: 100.000,05 × 5 % = 5.000,0025 se
  # redondea a 5.000,00 y es lo que se deduce frente a los 15.000,00 del 15 %.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Redondeo_Del_Limite_A_La_Baja:
  definition result.environment_donations_paid equals $100,000.00
  definition result.regional_gross_tax equals $100,000.05
  assertion result.environment_donations_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Redondeo_Del_Limite_Al_Alza:
  # 100.000,14 × 5 % = 5.000,007 se redondea a 5.000,01 (la mitad al alza) y es el importe que se
  # deduce frente a los 15.000,00 del producto. Un producto encadenado sobre `money` daría otro
  # céntimo.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Redondeo_Del_Limite_Al_Alza:
  definition result.environment_donations_paid equals $100,000.00
  definition result.regional_gross_tax equals $100,000.14
  assertion result.environment_donations_deduction = $5,000.01
```

## Art. 612-8 — clase `negative_money`: ninguna minoración negativa (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Donacion_Negativa_Sin_Deduccion:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la
  # cuota: la deducción queda en $0.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Donacion_Negativa_Sin_Deduccion:
  definition result.environment_donations_paid equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT09_Ambiente_Cuota_Negativa_Sin_Deduccion:
  # Una cuota íntegra autonómica negativa tampoco tiene encaje: el tope se acota en $0 y la deducción
  # es cero aunque la donación sea positiva.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction
scope Test_W2CT09_Ambiente_Cuota_Negativa_Sin_Deduccion:
  definition result.environment_donations_paid equals $1,000.00
  definition result.regional_gross_tax equals -$50,000.00
  assertion result.environment_donations_deduction = $0.00
```

## Art. 612-14 — base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Base_Cero_Sin_Deduccion:
  output investments_base content money
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Base_Cero_Sin_Deduccion:
  # Art. 612-14.1: la base de la deducción son las cantidades invertidas; sin inversiones no hay
  # ninguna cantidad que deducir, por mucha cuota íntegra autonómica que haya.
  definition investments_base equals $0
  definition result.forest_investment_paid equals investments_base
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Base_Un_Centimo_Sin_Deduccion:
  output investments_base content money
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Base_Un_Centimo_Sin_Deduccion:
  # El 15 % de un céntimo son 0,0015 euros: no llega al céntimo y la deducción es cero.
  definition investments_base equals $0.01
  definition result.forest_investment_paid equals investments_base
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $0.00
```

## Art. 612-14 — cuota íntegra autonómica en cero y en un céntimo: límite nulo

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Cuota_Cero_Limite_Nulo:
  # Sin cuota íntegra autonómica el 5 % del art. 612-14.1 es $0 y el tope anula la deducción.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Cuota_Cero_Limite_Nulo:
  definition result.forest_investment_paid equals $100,000.00
  definition result.regional_gross_tax equals $0
  assertion result.forest_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Cuota_Un_Centimo_Limite_Nulo:
  # El 5 % de un céntimo son 0,0005 euros: se redondea a cero y el tope sigue anulando la deducción.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Cuota_Un_Centimo_Limite_Nulo:
  definition result.forest_investment_paid equals $100,000.00
  definition result.regional_gross_tax equals $0.01
  assertion result.forest_investment_deduction = $0.00
```

## Art. 612-14 — el 15 % de las cantidades invertidas

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Quince_U_Menos:
  # u-0.01 del 15 %: 999,93 × 15 % = 149,9895, un céntimo por debajo de la cuantía de 150,00.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Quince_U_Menos:
  definition result.forest_investment_paid equals $999.93
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Quince_U:
  # u: 1.000,00 × 15 % = 150,00 exactos, con el tope del 5 % muy por encima (5.000,00).
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Quince_U:
  definition result.forest_investment_paid equals $1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Quince_U_Mas:
  # u+0.01: 1.000,07 × 15 % = 150,0105 y el céntimo se redondea al alza una sola vez.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Quince_U_Mas:
  definition result.forest_investment_paid equals $1,000.07
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $150.01
```

## Art. 612-14 — el tope del 5 % de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Limite_Cinco_U_Menos:
  # u-0.01: 29.999,93 × 15 % = 4.499,99, un céntimo por debajo del tope de 4.500,00 (el 5 % de
  # 90.000,00). El tope no muerde.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Limite_Cinco_U_Menos:
  definition result.forest_investment_paid equals $29,999.93
  definition result.regional_gross_tax equals $90,000.00
  assertion result.forest_investment_deduction = $4,499.99
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Limite_Cinco_U:
  # u: 30.000,00 × 15 % = 4.500,00, exactamente el tope del art. 612-14.1.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Limite_Cinco_U:
  definition result.forest_investment_paid equals $30,000.00
  definition result.regional_gross_tax equals $90,000.00
  assertion result.forest_investment_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Limite_Cinco_U_Mas:
  # u+0.01: 30.000,07 × 15 % = 4.500,01 y el tope lo devuelve a 4.500,00.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Limite_Cinco_U_Mas:
  definition result.forest_investment_paid equals $30,000.07
  definition result.regional_gross_tax equals $90,000.00
  assertion result.forest_investment_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Limite_Por_La_Cuota_U_Menos:
  # El mismo umbral desde la cuota: 89.999,80 × 5 % = 4.499,99 de tope frente a los 4.500,00 del
  # 15 % de la inversión.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Limite_Por_La_Cuota_U_Menos:
  definition result.forest_investment_paid equals $30,000.00
  definition result.regional_gross_tax equals $89,999.80
  assertion result.forest_investment_deduction = $4,499.99
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Limite_Por_La_Cuota_U_Mas:
  # 90.000,20 × 5 % = 4.500,01 de tope, un céntimo por encima del producto: se deduce el 15 % de la
  # inversión.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Limite_Por_La_Cuota_U_Mas:
  definition result.forest_investment_paid equals $30,000.00
  definition result.regional_gross_tax equals $90,000.20
  assertion result.forest_investment_deduction = $4,500.00
```

## Art. 612-14 — redondeo único de cada importe legal

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Redondeo_Del_Producto_Al_Alza:
  # 1.000,04 × 15 % = 150,006: la fracción de céntimo supera la mitad y se redondea a 150,01.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Redondeo_Del_Producto_Al_Alza:
  definition result.forest_investment_paid equals $1,000.04
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $150.01
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Redondeo_Del_Limite_Al_Alza:
  # 100.000,14 × 5 % = 5.000,007 se redondea a 5.000,01 y es el importe que se deduce frente a los
  # 15.000,00 del producto.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Redondeo_Del_Limite_Al_Alza:
  definition result.forest_investment_paid equals $100,000.00
  definition result.regional_gross_tax equals $100,000.14
  assertion result.forest_investment_deduction = $5,000.01
```

## Art. 612-14 — clase `negative_money`: ninguna minoración negativa (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Inversion_Negativa_Sin_Deduccion:
  # Una inversión negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la
  # cuota: la deducción queda en $0.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Inversion_Negativa_Sin_Deduccion:
  definition result.forest_investment_paid equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.forest_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT09_Forestal_Cuota_Negativa_Sin_Deduccion:
  # Una cuota íntegra autonómica negativa tampoco tiene encaje: el tope se acota en $0 y la deducción
  # es cero aunque la inversión sea positiva.
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction
scope Test_W2CT09_Forestal_Cuota_Negativa_Sin_Deduccion:
  definition result.forest_investment_paid equals $1,000.00
  definition result.regional_gross_tax equals -$50,000.00
  assertion result.forest_investment_deduction = $0.00
```
