> Using Madrid_mortgage_interest_deductions

# Tests (Coder) — W2-M-12 Deducción por el incremento de los costes de la financiación ajena de la vivienda habitual y por intereses de préstamos de jóvenes menores de 30 años (arts. 10 y 12)

Cubre los cinco umbrales del ticket: el tope de **300,00 euros** del art. 10.2, el precio de

El punto `u+0,01` de los dos topes no es alcanzable como salida: $300.01 y $1,031.01 se recortan a $300.00 y $1,031.00 en cuanto el producto los supera, así que la frontera se prueba en `u-0,01` y `u` en la salida y en el importe de entrada que hace morder el tope.
adquisición de **390.000,00 euros** del art. 10.3, el tope de **1.031,00 euros** y la edad de
**treinta años** del art. 12 y el porcentaje del **25 por ciento** de los dos preceptos.

La clase de entrada del ticket es `negative_money`: el exceso del art. 10.2 es negativo cuando el
euríbor de diciembre de 2022 aplicado a las condiciones del préstamo supera el tipo satisfecho, y una
deducción en cuota no puede ser una minoración negativa (ADR 003 §4.1). Se prueba con la diferencia
negativa de los dos importes y con un importe negativo literal.

Los dos importes del extremo inferior se prueban en `$0.00` y en `$0.01`: un exceso de un céntimo no
llega al céntimo de deducción (25 por ciento de 0,01 son 0,0025) y hace falta un exceso de cuatro
céntimos para que la deducción valga un céntimo, que es el redondeo de `money` de
`src/core/fiscal_types.catala_en.md` §4 y no un criterio propio.

Los dos topes se prueban en `u - 0,01`, `u` y `u + 0,01` **en el espacio de la entrada**: como el
25 por ciento se aplica sobre el exceso y sobre los intereses, el punto superior del tope se alcanza
cuando el exceso es de 1.200,04 euros (300,01 de deducción) y los intereses de 4.124,04 euros
(1.031,01 de deducción). Los dos importes se eligen múltiplos de cuatro céntimos para que la división
por cuatro sea exacta y el caso aísle el tope, no el redondeo; el redondeo tiene sus propios casos
(exceso de 1.000,03 y de 4.000,03 euros).

Las dos deducciones se calculan con una sola conversión a `money` (ADR 003 §3.d.1): el 25 por ciento
se aplica en `decimal` sobre el exceso o sobre los intereses y el importe se redondea una vez.

## 1. Art. 10.2 — el 25 por ciento del exceso

```catala
#[test]
declaration scope Test_Art10_TwentyFive_Percent_Of_The_Excess:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_TwentyFive_Percent_Of_The_Excess:
  # Art. 10.2: 2.000,00 euros de intereses satisfechos frente a 1.000,00 euros con el euríbor de
  # diciembre de 2022 son un exceso de 1.000,00 euros y el 25 por ciento son 250,00 euros, por
  # debajo del tope de 300,00.
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.00

#[test]
declaration scope Test_Art10_Single_Rounding_Of_The_Excess:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Single_Rounding_Of_The_Excess:
  # ADR 003 §3.d.1: un exceso de 1.000,03 euros da 250,0075, que redondeado una sola vez son
  # 250,01 euros. Redondear el 25 por ciento de cada uno de los dos importes por separado antes de
  # restarlos se aparta del céntimo que la AEAT arrastra (ADR 003 §3.d).
  definition result.interest_paid equals $10,000.03
  definition result.interest_at_december_2022_euribor equals $9,000.00
  definition result.acquisition_price equals $390,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.01
```

## 2. Art. 10.2 — el límite de 300,00 euros anuales

```catala
#[test]
declaration scope Test_Art10_Below_The_300_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Below_The_300_Cap:
  # Frontera `u - 0,01` del tope: un exceso de 1.199,96 euros da 299,99 euros de deducción, un
  # céntimo por debajo de los 300,00 del art. 10.2.
  definition result.interest_paid equals $10,000.00
  definition result.interest_at_december_2022_euribor equals $8,800.04
  definition result.acquisition_price equals $390,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $299.99

#[test]
declaration scope Test_Art10_At_The_300_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_At_The_300_Cap:
  # Frontera `u` del tope: un exceso de 1.200,00 euros da exactamente los 300,00 euros anuales del
  # art. 10.2, que el tope incluye.
  definition result.interest_paid equals $10,000.00
  definition result.interest_at_december_2022_euribor equals $8,800.00
  definition result.acquisition_price equals $390,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00

#[test]
declaration scope Test_Art10_Above_The_300_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Above_The_300_Cap:
  # Frontera `u + 0,01` del tope: un exceso de 1.200,04 euros daría 300,01 euros de deducción y el
  # tope del art. 10.2 la deja en 300,00. El límite recae sobre la deducción y no sobre el exceso:
  # si topara el exceso, la deducción máxima serían 75,00 euros (decisión 3 del módulo).
  definition result.interest_paid equals $10,000.00
  definition result.interest_at_december_2022_euribor equals $8,799.96
  definition result.acquisition_price equals $390,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00
```

## 3. Art. 10.3 — el precio de adquisición de 390.000,00 euros

```catala
#[test]
declaration scope Test_Art10_Price_Below_The_Limit:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Price_Below_The_Limit:
  # Frontera `u - 0,01`: 389.999,99 euros de precio de adquisición dan derecho a la deducción.
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $389,999.99
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.00

#[test]
declaration scope Test_Art10_Price_At_The_Limit:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Price_At_The_Limit:
  # Frontera `u`: «sea igual o inferior a 390.000,00 euros» incluye el valor exacto (ADR 003 §1.1,
  # «igual o inferior» es `<=`).
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $390,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.00

#[test]
declaration scope Test_Art10_Price_Above_The_Limit:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Price_Above_The_Limit:
  # Frontera `u + 0,01`: 390.000,01 euros dejan al contribuyente fuera del art. 10.3 y la
  # deducción es nula.
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $390,000.01
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00
```

## 4. Art. 10.4 y art. 18.2 — la incompatibilidad y el límite de base imponible

```catala
#[test]
declaration scope Test_Art10_4_Article_12_Deduction_Applied:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_4_Article_12_Deduction_Applied:
  # Art. 10.4: «Esta deducción es incompatible con la deducción que regula el artículo 12». Con la
  # deducción del art. 12 aplicada, la del art. 10 no procede aunque el exceso sea de 2.000,00
  # euros y el resto de requisitos se cumplan.
  definition result.interest_paid equals $3,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $200,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals true
  assertion result.mortgage_cost_increase_deduction = $0.00

#[test]
declaration scope Test_Art10_Income_Limit_Not_Met:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Income_Limit_Not_Met:
  # Art. 18.2: el límite de base imponible —30.930 euros por cada miembro de la unidad familiar—
  # llega resuelto del llamador; si no se cumple, no hay deducción del art. 10.
  definition result.interest_paid equals $3,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $200,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals false
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00

#[test]
declaration scope Test_Art10_Price_And_Income_Limit_Failed:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Price_And_Income_Limit_Failed:
  # Los dos requisitos incumplidos a la vez, y sin la deducción del art. 12 aplicada: una sola
  # deducción, y nula, sin `Conflict` entre reglas (AGENTS.md §1.2 y ADR 003 §4.3).
  definition result.interest_paid equals $3,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $500,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals false
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00
```

## 5. La clase `negative_money` y el acotado en `$0`

```catala
#[test]
declaration scope Test_Art10_Negative_Excess_From_The_Euribor:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Negative_Excess_From_The_Euribor:
  # Clase `negative_money`, primer caso: con el euríbor de diciembre de 2022 aplicado a las
  # condiciones del préstamo los intereses habrían sido 9.000,00 euros y se satisfacieron 8.000,00,
  # de modo que el exceso del art. 10.2 es negativo. Una deducción en cuota nunca es negativa
  # (ADR 003 §4.1) y el acotado en `$0` solo actúa sobre el dato fuera de dominio (ADR 003 §4.4).
  definition result.interest_paid equals $8,000.00
  definition result.interest_at_december_2022_euribor equals $9,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00

#[test]
declaration scope Test_Art10_Negative_Interest_Paid:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Negative_Interest_Paid:
  # Clase `negative_money`, segundo caso: un importe negativo literal en `interest_paid` es un dato
  # fuera de dominio del llamador y no genera una minoración de la cuota íntegra autonómica.
  definition result.interest_paid equals -$1,234.56
  definition result.interest_at_december_2022_euribor equals $0.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00

#[test]
declaration scope Test_Art10_Zero_Excess:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Zero_Excess:
  # Extremo inferior del ticket en `$0.00`: sin exceso no hay deducción, aunque los dos requisitos
  # se cumplan.
  definition result.interest_paid equals $0.00
  definition result.interest_at_december_2022_euribor equals $0.00
  definition result.acquisition_price equals $0.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00

#[test]
declaration scope Test_Art10_One_Cent_Excess:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_One_Cent_Excess:
  # Extremo inferior del ticket en `$0.01`: un exceso de un céntimo da 0,0025 euros de deducción,
  # que redondeado al céntimo es 0,00. El art. 10.2 redondea el importe una sola vez y no hay
  # importe legal por debajo del céntimo.
  definition result.interest_paid equals $0.01
  definition result.interest_at_december_2022_euribor equals $0.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.00

#[test]
declaration scope Test_Art10_Smallest_Deduction_Of_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction

scope Test_Art10_Smallest_Deduction_Of_One_Cent:
  # El primer céntimo de deducción: 25 por ciento de un exceso de 0,04 euros son 0,01 euros.
  definition result.interest_paid equals $0.04
  definition result.interest_at_december_2022_euribor equals $0.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.01
```

## 6. Art. 12.1 — el 25 por ciento de los intereses satisfechos

```catala
#[test]
declaration scope Test_Art12_TwentyFive_Percent_Of_The_Interest:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_TwentyFive_Percent_Of_The_Interest:
  # Art. 12.1: 4.000,00 euros de intereses son 1.000,00 euros de deducción, por debajo del tope de
  # 1.031,00.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $4,000.00
  assertion result.young_mortgage_interest_deduction = $1,000.00

#[test]
declaration scope Test_Art12_Percentage_Is_Twenty_Five:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Percentage_Is_Twenty_Five:
  # El porcentaje del art. 12.1 es del 25 por ciento y no otro: 1.000,00 euros de intereses dan
  # 250,00 euros de deducción (al 24 por ciento serían 240,00). Se fija con el contribuyente de 18
  # años, el extremo inferior de la edad.
  definition result.taxpayer_age equals 18
  definition result.interest_paid equals $1,000.00
  assertion result.young_mortgage_interest_deduction = $250.00

#[test]
declaration scope Test_Art12_Single_Rounding_Of_The_Deduction:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Single_Rounding_Of_The_Deduction:
  # ADR 003 §3.d.1: 25 por ciento de 4.000,03 euros son 1.000,0075, que redondeado una sola vez
  # son 1.000,01 euros.
  definition result.taxpayer_age equals 27
  definition result.interest_paid equals $4,000.03
  assertion result.young_mortgage_interest_deduction = $1,000.01
```

## 7. Art. 12.1 — el límite de 1.031,00 euros anuales

```catala
#[test]
declaration scope Test_Art12_Below_The_1_031_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Below_The_1_031_Cap:
  # Frontera `u - 0,01` del tope: 4.123,96 euros de intereses dan 1.030,99 euros de deducción.
  definition result.taxpayer_age equals 29
  definition result.interest_paid equals $4,123.96
  assertion result.young_mortgage_interest_deduction = $1,030.99

#[test]
declaration scope Test_Art12_At_The_1_031_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_At_The_1_031_Cap:
  # Frontera `u` del tope: 4.124,00 euros de intereses dan exactamente los 1.031,00 euros anuales
  # del art. 12.1, que el tope incluye.
  definition result.taxpayer_age equals 29
  definition result.interest_paid equals $4,124.00
  assertion result.young_mortgage_interest_deduction = $1,031.00

#[test]
declaration scope Test_Art12_Above_The_1_031_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Above_The_1_031_Cap:
  # Frontera `u + 0,01` del tope: 4.124,04 euros darían 1.031,01 euros de deducción y el tope del
  # art. 12.1 la deja en 1.031,00. El límite es de la deducción y no de los intereses: si topara la
  # base, la deducción máxima serían 257,75 euros (decisión 4 del módulo).
  definition result.taxpayer_age equals 29
  definition result.interest_paid equals $4,124.04
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

## 8. Art. 12.1 y 12.2 — la edad de treinta años

```catala
#[test]
declaration scope Test_Art12_Age_29:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Age_29:
  # Frontera `u - 1` de la edad: 29 años cumplidos al devengo —el cumpleaños de los treinta está por
  # venir— dan derecho a la deducción por todos los intereses del ejercicio.
  definition result.taxpayer_age equals 29
  definition result.interest_paid equals $1,000.00
  assertion result.young_mortgage_interest_deduction = $250.00

#[test]
declaration scope Test_Art12_Age_30:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Age_30:
  # Frontera `u` de la edad: el contribuyente que cumple los treinta años durante el ejercicio tiene
  # 30 años al devengo y sí da derecho, porque el art. 12.2 concede la deducción «por los intereses
  # satisfechos hasta el mes anterior a aquel en que el contribuyente cumpla los treinta años de
  # edad»; los intereses llegan ya referidos a esos meses (decisión 12 del módulo, con el Manual de
  # Renta 2025, 10.12.15, y la contestación CTE 31-25/R).
  definition result.taxpayer_age equals 30
  definition result.interest_paid equals $4,124.00
  assertion result.young_mortgage_interest_deduction = $1,031.00

#[test]
declaration scope Test_Art12_Age_31:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Age_31:
  # Frontera `u + 1` de la edad: 31 años cumplidos al devengo significan que el cumpleaños de los
  # treinta cayó en un ejercicio anterior y que todos los intereses de este quedan fuera del
  # art. 12.2, así que no hay deducción.
  definition result.taxpayer_age equals 31
  definition result.interest_paid equals $1,000.00
  assertion result.young_mortgage_interest_deduction = $0.00

#[test]
declaration scope Test_Art12_Age_31_With_High_Interest:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Age_31_With_High_Interest:
  # El requisito de edad no es un tope de importe: con 31 años, unos intereses de 4.124,00 euros que
  # por sí solos alcanzarían el tope de 1.031,00 no generan ninguna deducción.
  definition result.taxpayer_age equals 31
  definition result.interest_paid equals $4,124.00
  assertion result.young_mortgage_interest_deduction = $0.00
```

## 9. Art. 12 — la clase `negative_money` y los extremos `$0.00` / `$0.01`

```catala
#[test]
declaration scope Test_Art12_Negative_Interest_Paid:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Negative_Interest_Paid:
  # Clase `negative_money` en el segundo *scope*: un importe negativo literal de intereses es un
  # dato fuera de dominio del llamador y la deducción se acota en `$0` (ADR 003 §4.1 y §4.4).
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals -$1,234.56
  assertion result.young_mortgage_interest_deduction = $0.00

#[test]
declaration scope Test_Art12_Zero_Interest:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Zero_Interest:
  # Extremo inferior del ticket en `$0.00`: sin intereses satisfechos no hay deducción.
  definition result.taxpayer_age equals 20
  definition result.interest_paid equals $0.00
  assertion result.young_mortgage_interest_deduction = $0.00

#[test]
declaration scope Test_Art12_One_Cent_Interest:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_One_Cent_Interest:
  # Extremo inferior del ticket en `$0.01`: 25 por ciento de un céntimo son 0,0025 euros, que
  # redondeados al céntimo son 0,00.
  definition result.taxpayer_age equals 20
  definition result.interest_paid equals $0.01
  assertion result.young_mortgage_interest_deduction = $0.00

#[test]
declaration scope Test_Art12_Smallest_Deduction_Of_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction

scope Test_Art12_Smallest_Deduction_Of_One_Cent:
  # El primer céntimo de deducción: 25 por ciento de 0,04 euros de intereses son 0,01 euros.
  definition result.taxpayer_age equals 20
  definition result.interest_paid equals $0.04
  assertion result.young_mortgage_interest_deduction = $0.01
```
