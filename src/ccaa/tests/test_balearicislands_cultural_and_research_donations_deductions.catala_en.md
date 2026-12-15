> Using BalearicIslands_cultural_and_research_donations_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-08. Deducciones por donaciones a la investigación, al mecenazgo cultural y al mecenazgo deportivo

Los umbrales del ticket son el tope del 15 por 100 de la cuota íntegra autonómica (art. 5.1), los 660
euros por ejercicio del mecenazgo cultural y deportivo (arts. 5 bis.2 y 5 ter.2), los 1.200 euros por
ejercicio de los proyectos propios (art. 5 bis.4), el límite de base imponible de 33.000 y 52.800
euros (arts. 5 bis.3 y 5 ter.3) y el año de 365 días del prorrateo (arts. 5 bis.2 y 5 ter.2), además
de los dos porcentajes de la deducción, el 15 y el 25 por 100.

Cada umbral se prueba en `u-0.01`, `u` y `u+0.01`, y los importes en cero se prueban en `$0` y
`$0.01`. Donde el umbral es un tope, el punto `u+0.01` no es alcanzable como resultado —el tope
devuelve el importe legal—, así que se comprueba que la deducción queda acotada. El umbral de días se
prueba en 364, 365 y 366 días: por debajo del año prorratea, en el año exacto y por encima la parte
del año se queda en 1 y el prorrateo no se aplica.

Los importes esperados están calculados a mano desde los arts. 5, 5 bis y 5 ter del Decreto
Legislativo 1/2014 de las Illes Balears, sin ejecutar el módulo, y cada uno con un único redondeo al
céntimo (ADR 003 §3.d.1):

- art. 5: `min(25 % × donación; 15 % × cuota íntegra autonómica)`, con la donación a cero si falta el
  certificado del art. 5.2;
- art. 5 bis: `min(15 % × cuantías; 660) × días/365` si la base imponible total no excede del umbral
  de la modalidad de tributación, más `min(25 % × cuantías; 1.200) × días/365` cuando el proyecto es
  propio de la Administración, que no mira la base imponible;
- art. 5 ter: `min(15 % × cuantías; 660) × días/365` con el mismo límite de base imponible.

Clases de entrada del ticket: `negative_money` —donación, cuota íntegra, cuantías de mecenazgo y base
negativas, que la deducción no puede convertir en una minoración negativa (ADR 003 §4.1)— y
`zero_divisor`: el campo que el fragmento declara como divisor es `contract_days`, que se prueba a `0`
y en negativo; el divisor de la parte del año es la constante 365 del precepto y no puede ser cero.

## Art. 5: base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Sin_Requisitos_Sin_Deduccion:
  # Art. 5.2: sin el certificado de la entidad donataria (y, para la letra c), sin la resolución de
  # la consejería) no nace el derecho a deducir, por mucho que se haya donado.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Sin_Requisitos_Sin_Deduccion:
  definition result.research_donations_amount equals $6,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals false
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Donacion_Cero_Sin_Deduccion:
  # $0.00 × 25 % = $0.00 frente a un límite de 1.500,00 (el 15 % de 10.000,00).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Donacion_Cero_Sin_Deduccion:
  definition result.research_donations_amount equals $0
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Donacion_Un_Centimo_Sin_Deduccion:
  # El 25 % de un céntimo son 0,0025 euros: no llega al céntimo y la deducción es cero.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Donacion_Un_Centimo_Sin_Deduccion:
  definition result.research_donations_amount equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

## Art. 5.1: cuota íntegra autonómica en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Cuota_Cero_Limite_Nulo:
  # Sin cuota íntegra autonómica el 15 % del art. 5.1 es $0, de modo que el tope anula una deducción
  # que sin él valdría 1.500,00 euros.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Cuota_Cero_Limite_Nulo:
  definition result.research_donations_amount equals $6,000.00
  definition result.regional_gross_tax equals $0
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Cuota_Un_Centimo_Limite_Nulo:
  # El 15 % de un céntimo son 0,0015 euros: se redondea a cero y el tope sigue anulando la deducción.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Cuota_Un_Centimo_Limite_Nulo:
  definition result.research_donations_amount equals $6,000.00
  definition result.regional_gross_tax equals $0.01
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

## Art. 5.1: el tope del 15 por 100 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Tope_Quince_U_Menos:
  # u-0.01: con una cuota de 10.000,00 el tope son 1.500,00 y una donación de 5.999,96 da
  # 25 % = 1.499,99, un céntimo por debajo: el tope no muerde.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Tope_Quince_U_Menos:
  definition result.research_donations_amount equals $5,999.96
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,499.99
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Tope_Quince_U:
  # u: 6.000,00 × 25 % = 1.500,00, exactamente el 15 % de una cuota de 10.000,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Tope_Quince_U:
  definition result.research_donations_amount equals $6,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Tope_Quince_U_Mas:
  # u+0.01: 6.000,04 × 25 % = 1.500,01 y el límite del 15 % lo devuelve a 1.500,00. El tope acota la
  # deducción, no la base de la deducción: los 25.000,00 del producto entero no se deducen.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Tope_Quince_U_Mas:
  definition result.research_donations_amount equals $6,000.04
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Tope_No_Muerde:
  # Con una cuota de 100.000,00 el tope son 15.000,00 y una donación de 1.000,00 da 250,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Tope_No_Muerde:
  definition result.research_donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $250.00
```

## Art. 5.1: un solo redondeo por importe legal

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Redondeo_Del_Producto_A_La_Baja:
  # 1.000,01 × 25 % = 250,0025: se redondea una sola vez y la deducción es 250,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Redondeo_Del_Producto_A_La_Baja:
  definition result.research_donations_amount equals $1,000.01
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Redondeo_Del_Producto_Al_Alza:
  # 1.000,03 × 25 % = 250,0075: la fracción de céntimo supera la mitad y la deducción es 250,01.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Redondeo_Del_Producto_Al_Alza:
  definition result.research_donations_amount equals $1,000.03
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $250.01
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Redondeo_Del_Tope:
  # El tope también es un importe legal con un solo redondeo: 100.000,05 × 15 % = 15.000,0075 se
  # convierte en 15.000,01 y es lo que se deduce frente a los 25.000,00 del 25 % de la donación.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Redondeo_Del_Tope:
  definition result.research_donations_amount equals $100,000.00
  definition result.regional_gross_tax equals $100,000.05
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $15,000.01
```

## Clase `negative_money`: ninguna minoración negativa (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Donacion_Negativa_Sin_Deduccion:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la
  # cuota: la deducción queda en $0.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Donacion_Negativa_Sin_Deduccion:
  definition result.research_donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Investigacion_Cuota_Negativa_Sin_Deduccion:
  # Una cuota íntegra autonómica negativa tampoco tiene encaje: el tope se acota en $0 y la
  # deducción es cero aunque la donación sea positiva.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction
scope Test_W2IB08_Investigacion_Cuota_Negativa_Sin_Deduccion:
  definition result.research_donations_amount equals $6,000.00
  definition result.regional_gross_tax equals -$10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

## Art. 5 bis.2: el tope de 660 euros del mecenazgo cultural

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Tope_Sesenta_U_Menos:
  # u-0.01: 4.399,95 × 15 % = 659,9925 y el tope de 660,00 no muerde.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Tope_Sesenta_U_Menos:
  definition result.cultural_patronage_amount equals $4,399.95
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $659.99
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Tope_Sesenta_U:
  # u: 4.400,00 × 15 % = 660,00, exactamente el límite del art. 5 bis.2.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Tope_Sesenta_U:
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Tope_Sesenta_U_Mas:
  # u+0.01: 4.400,05 × 15 % = 660,0075, es decir 660,01, y el tope lo devuelve a 660,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Tope_Sesenta_U_Mas:
  definition result.cultural_patronage_amount equals $4,400.05
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Cuantias_Cero_Sin_Deduccion:
  # $0.00 × 15 % = $0.00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Cuantias_Cero_Sin_Deduccion:
  definition result.cultural_patronage_amount equals $0
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Cuantias_Un_Centimo_Sin_Deduccion:
  # El 15 % de un céntimo son 0,0015 euros: no llega al céntimo.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Cuantias_Un_Centimo_Sin_Deduccion:
  definition result.cultural_patronage_amount equals $0.01
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

## Art. 5 bis.3: el límite de base imponible de 33.000 y 52.800 euros

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Limite_Individual_U_Menos:
  # u-0.01: base imponible total = 30.000,00 + 2.999,99 = 32.999,99, por debajo del umbral de
  # 33.000,00 de la tributación individual.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Limite_Individual_U_Menos:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,999.99
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Limite_Individual_U:
  # u: 30.000,00 + 3.000,00 = 33.000,00 y el art. 5 bis.3 dice «no exceda», así que el límite se
  # cumple en el importe exacto (ADR 003 §1.1).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Limite_Individual_U:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Limite_Individual_U_Mas:
  # u+0.01: 33.000,01 excede el umbral y la deducción no se aplica.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Limite_Individual_U_Mas:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Limite_Conjunta_U_Menos:
  # u-0.01: 50.000,00 + 2.799,99 = 52.799,99, por debajo del umbral de 52.800,00 de la tributación
  # conjunta.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Limite_Conjunta_U_Menos:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Limite_Conjunta_U:
  # u: 52.800,00 exactos entran en el «no exceda» del art. 5 bis.3.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Limite_Conjunta_U:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Limite_Conjunta_U_Mas:
  # u+0.01: 52.800,01 excede el umbral de la conjunta y la deducción no se aplica.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Limite_Conjunta_U_Mas:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Conjunta_Solo_Aplica_A_La_Conjunta:
  # La modalidad elige el umbral: una base de 50.000,00 cumple el de la conjunta (52.800,00) pero
  # excede el de la individual (33.000,00), de modo que en tributación individual no hay deducción.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Conjunta_Solo_Aplica_A_La_Conjunta:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

## Arts. 5 bis.2 y 5 ter.2: el prorrateo por días del año

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Dias_U_Menos:
  # u-0.01 en días: 364 días de 365. 1.000,00 × 15 % × 364/365 = 149,589041... → 149,59.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Dias_U_Menos:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 364
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $149.59
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Dias_U:
  # u: 365 días son el año entero y no hay prorrateo. 1.000,00 × 15 % = 150,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Dias_U:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Dias_U_Mas:
  # u+0.01: 366 días ya no son una cesión «inferior a un año», así que la parte del año se queda
  # en 1 y la deducción son 150,00 y no los 150,41 que daría prorratear por 366/365.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Dias_U_Mas:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 366
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Prorrateo_Del_Tope:
  # La parte del año escala la deducción ya acotada: con 182 días de cesión sobre 44.000,00 euros el
  # 15 % son 6.600,00, el tope los recorta a 660,00 y la mitad del año deja 660,00 × 182/365 =
  # 329,0958... → 329,10. La lectura contraria (prorratear y aplicar después el tope íntegro) daría
  # 660,00 por media cesión, que es más de lo que la ley concede por el año completo.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Prorrateo_Del_Tope:
  definition result.cultural_patronage_amount equals $44,000.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $329.10
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Prorrateo_Del_Tope_Propio:
  # La rama del 25 % prorratea su propio tope: 44.000,00 × 25 % = 11.000,00, acotados a 1.200,00 y
  # escalados por 182/365 → 598,356... → 598,36.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Prorrateo_Del_Tope_Propio:
  definition result.cultural_patronage_amount equals $44,000.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_own_project_deduction = $598.36
```

## Clase `zero_divisor`: `contract_days` en cero y en negativo

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Dias_Cero_Sin_Deduccion:
  # `contract_days` es el numerador de la parte del año y el fragmento lo declara como divisor del
  # prorrateo: a cero no hay días de cesión que retribuir y la deducción es $0.00 sin dividir por
  # cero (el divisor es la constante 365).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Dias_Cero_Sin_Deduccion:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Dias_Negativos_Sin_Deduccion:
  # Unos días negativos están fuera de dominio del llamador: la parte del año se acota en 0 y la
  # deducción no puede crecer por un dato imposible.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Dias_Negativos_Sin_Deduccion:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals -30
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

## Art. 5 bis.4: el tope de 1.200 euros de los proyectos propios

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Proyecto_Propio_U_Menos:
  # u-0.01: 4.799,95 × 25 % = 1.199,9875, un céntimo por debajo del tope de 1.200,00. La base
  # imponible supera el umbral de la individual a propósito: el apartado 4 no mira la base.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Proyecto_Propio_U_Menos:
  definition result.cultural_patronage_amount equals $4,799.95
  definition result.contract_days equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_own_project_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Proyecto_Propio_U:
  # u: 4.800,00 × 25 % = 1.200,00, exactamente el límite del art. 5 bis.4.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Proyecto_Propio_U:
  definition result.cultural_patronage_amount equals $4,800.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Proyecto_Propio_U_Mas:
  # u+0.01: 4.800,05 × 25 % = 1.200,0125, es decir 1.200,01, y el tope de 1.200,00 lo recorta.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Proyecto_Propio_U_Mas:
  definition result.cultural_patronage_amount equals $4,800.05
  definition result.contract_days equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Sin_Proyecto_Propio_Sin_Deduccion_Adicional:
  # Sin proyecto propio no hay rama del 25 %: la salida del apartado 4 es $0.00 aunque la base
  # imponible cumpla el límite del apartado 3.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Sin_Proyecto_Propio_Sin_Deduccion_Adicional:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_own_project_deduction = $0.00
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Proyecto_Propio_Sin_Limite_De_Base:
  # El art. 5 bis.4 declara que en los proyectos propios «no serán aplicables los límites relativos
  # a la base imponible del apartado 3»: con 40.000,00 de base individual la rama del 25 % sigue
  # dando 250,00 mientras la del 15 % se queda en $0.00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Proyecto_Propio_Sin_Limite_De_Base:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_own_project_deduction = $250.00
  assertion result.cultural_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Dos_Ramas_Independientes:
  # Las dos ramas del art. 5 bis son sumandos independientes, cada uno con su tope: con proyecto
  # propio y base imponible dentro del límite se publican las dos, el 15 % (150,00) y el 25 %
  # (250,00), y la composición de la cuota es del ticket de cierre de la comunidad.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Dos_Ramas_Independientes:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Cuantias_Negativas_Sin_Deduccion:
  # Unas cuantías de mecenazgo negativas están fuera de dominio del llamador y no pueden restar de
  # la cuota en ninguna de las dos ramas (ADR 003 §4.1 y §4.4).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Cuantias_Negativas_Sin_Deduccion:
  definition result.cultural_patronage_amount equals -$1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

## Art. 5 ter: el mecenazgo deportivo, tope de 660 euros y límite de renta

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Tope_Sesenta_U_Menos:
  # u-0.01: 4.399,95 × 15 % = 659,9925 y el tope de 660,00 no muerde.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Tope_Sesenta_U_Menos:
  definition result.sports_patronage_amount equals $4,399.95
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $659.99
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Tope_Sesenta_U:
  # u: 4.400,00 × 15 % = 660,00, exactamente el límite del art. 5 ter.2.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Tope_Sesenta_U:
  definition result.sports_patronage_amount equals $4,400.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Tope_Sesenta_U_Mas:
  # u+0.01: 4.400,05 × 15 % = 660,0075, es decir 660,01, y el tope lo devuelve a 660,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Tope_Sesenta_U_Mas:
  definition result.sports_patronage_amount equals $4,400.05
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Cuantias_Cero_Sin_Deduccion:
  # $0.00 × 15 % = $0.00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Cuantias_Cero_Sin_Deduccion:
  definition result.sports_patronage_amount equals $0
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Cuantias_Un_Centimo_Sin_Deduccion:
  # El 15 % de un céntimo son 0,0015 euros: no llega al céntimo.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Cuantias_Un_Centimo_Sin_Deduccion:
  definition result.sports_patronage_amount equals $0.01
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Limite_Individual_U_Menos:
  # u-0.01: 30.000,00 + 2.999,99 = 32.999,99, por debajo del umbral de 33.000,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Limite_Individual_U_Menos:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,999.99
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Limite_Individual_U:
  # u: 33.000,00 exactos entran en el «no exceda» del art. 5 ter.3.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Limite_Individual_U:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Limite_Individual_U_Mas:
  # u+0.01: 33.000,01 excede el umbral individual y la deducción no se aplica.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Limite_Individual_U_Mas:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Limite_Conjunta_U_Menos:
  # u-0.01: 50.000,00 + 2.799,99 = 52.799,99, por debajo del umbral de 52.800,00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Limite_Conjunta_U_Menos:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Limite_Conjunta_U:
  # u: 52.800,00 exactos entran en el umbral de la tributación conjunta.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Limite_Conjunta_U:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Limite_Conjunta_U_Mas:
  # u+0.01: 52.800,01 excede el umbral de la conjunta y la deducción no se aplica.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Limite_Conjunta_U_Mas:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Dias_U_Menos:
  # u-0.01 en días: 1.000,00 × 15 % × 364/365 = 149,589041... → 149,59.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Dias_U_Menos:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 364
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $149.59
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Dias_U_Mas:
  # u+0.01: 366 días no son una cesión inferior al año y la parte del año se queda en 1: 150,00 y
  # no los 150,41 del prorrateo por 366/365.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Dias_U_Mas:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 366
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Dias_Cero_Sin_Deduccion:
  # `contract_days` a cero: no hay días de cesión que retribuir y la deducción es $0.00 sin dividir
  # por cero (el divisor es la constante 365 del art. 5 ter.2).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Dias_Cero_Sin_Deduccion:
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Prorrateo_Del_Tope:
  # Misma regla que en el art. 5 bis.2: el tope de 660,00 acota el 15 % y la parte del año lo escala,
  # así que 182 días sobre 44.000,00 euros dan 329,10 y no los 660,00 de una deducción prorrateada
  # antes de acotar.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Prorrateo_Del_Tope:
  definition result.sports_patronage_amount equals $44,000.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $329.10
```

```catala
#[test]
declaration scope Test_W2IB08_Deportivo_Cuantias_Negativas_Sin_Deduccion:
  # Unas cuantías negativas están fuera de dominio del llamador y no pueden restar de la cuota
  # (ADR 003 §4.1 y §4.4).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction
scope Test_W2IB08_Deportivo_Cuantias_Negativas_Sin_Deduccion:
  definition result.sports_patronage_amount equals -$1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

## Fronteras completadas en la revisión de la tanda (arts. 5 bis.1, 5 bis.3, 5 bis.4 y 5 ter.3)

Faltaban el punto `u + 0.01` de los dos topes del art. 5 bis —los 660 euros de la deducción del
15 por 100 y los 1.200 euros de los proyectos propios del 25 por 100— y los tres puntos de los
límites de base imponible en la modalidad que cada uno declara. Los topes se fijan por el importe
previo al tope, que es el que discrimina el céntimo; los límites de base imponible, por la base.

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Tope_660_Mas_Un_Centimo:
  # Art. 5 bis.1: el 15 % de 4.400,07 euros son 660,0105, que con el redondeo único serían $660.01
  # sin tope; el límite de 660 euros por ejercicio lo deja en $660.00.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Tope_660_Mas_Un_Centimo:
  definition result.cultural_patronage_amount equals $4,400.07
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Proyecto_Propio_Tope_1200_Mas_Un_Centimo:
  # Art. 5 bis.4: el 25 % de 4.800,04 euros son 1.200,01 exactos —$1,200.01—, el punto `u + 0.01` del tope de
  # 1.200 euros de los proyectos propios; el tope lo deja en $1,200.00. El 15 % de la misma cuantía
  # son 720,006 y su propio tope de 660,00 euros también muerde: las dos ramas del artículo se
  # separan y la del proyecto propio no mira la base imponible (art. 5 bis.4).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Proyecto_Propio_Tope_1200_Mas_Un_Centimo:
  definition result.cultural_patronage_amount equals $4,800.04
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
  assertion result.cultural_patronage_deduction = $660.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Renta_Individual_Menos_Un_Centimo:
  # Art. 5 bis.3: 32.999,99 euros, el punto `u - 0.01` del límite individual, no lo exceden.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Renta_Individual_Menos_Un_Centimo:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Renta_Individual_Exacta:
  # Art. 5 bis.3: «no exceda» es `<=` (ADR 003 §1.1) y 33.000,00 euros exactos conservan el derecho.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Renta_Individual_Exacta:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Renta_Individual_Mas_Un_Centimo:
  # Art. 5 bis.3: 33.000,01 euros exceden el límite individual y la deducción del 15 % no nace.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Renta_Individual_Mas_Un_Centimo:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Renta_Conjunta_Menos_Un_Centimo:
  # Art. 5 bis.3: 52.799,99 euros, el punto `u - 0.01` del límite de la conjunta.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Renta_Conjunta_Menos_Un_Centimo:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Renta_Conjunta_Exacta:
  # Art. 5 bis.3: 52.800,00 euros exactos en conjunta conservan el derecho («no exceda»).
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Renta_Conjunta_Exacta:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2IB08_Cultural_Renta_Conjunta_Mas_Un_Centimo:
  # Art. 5 bis.3: 52.800,01 euros en conjunta exceden el límite y la deducción del 15 % no nace. El
  # umbral lo elige la modalidad de tributación y no el importe de la base.
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction
scope Test_W2IB08_Cultural_Renta_Conjunta_Mas_Un_Centimo:
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
```
