> Using Madrid_housing_lease_deductions

# Tests (Coder) — W2-M-07 Deducción por arrendamiento de vivienda habitual y por gastos derivados del arrendamiento de viviendas (arts. 8 y 8 bis)

Cubre los seis umbrales del ticket: el tope de **1.237,20 euros** y el porcentaje del **30 %** del
art. 8, el **20 %** de la base imponible y la edad de **40 años** como condiciones de derecho, y el
**10 %** con el tope de **154,65 euros** del art. 8 bis.

Los dos topes son cotas de la deducción, no importes que se puedan rebasar: `$1,237.21` y `$154.66`
no existen por construcción, así que el tercer punto de frontera se prueba en el espacio de la
entrada —la cantidad satisfecha que queda por encima del tope y que el tope absorbe— y el punto
`u - 0,01` se prueba además en el espacio de la salida (`$1,237.19` con 4.123,96 euros abonados y
`$154.64` con 1.546,40 euros de gastos). El porcentaje del 30 % y el del 10 % no son cotas contra las
que se compare una base, sino multiplicadores del importe legal: se fijan con el importe exacto que
producen (300,00 y 100,00 euros sobre 1.000,00).

La condición del 20 % se prueba en `u - 0,01`, `u` y `u + 0,01` sobre las cantidades abonadas —199,99,
200,00 y 200,01 euros con una base de 1.000,00— y en el céntimo que distingue la comparación en
`decimal` de la comparación en `money` (base de 1.000,03 euros: el 20 % exacto es 200,006 y el
producto en `money` daría 200,01; con 200,01 euros abonados el derecho existe, ADR 003 §3.a). La edad
se prueba en 39, 40 y 41 años.

Clase de entrada del ticket, `negative_money`: una base imponible general negativa —supuesto legal de
los arts. 48.a y 50.3 LIRPF— se conserva con su signo, el 20 % es negativo, el requisito se cumple y
la deducción es el 30 % de lo abonado con su tope (ADR 003 §4.1). No se prueban importes satisfechos
negativos: son un dato fuera de dominio del llamador y el *scope* no los enmascara (ADR 003 §4.4).

## 1. Art. 8 — requisito del 20 % de la base imponible

Base imponible general de 1.000,00 euros, base del ahorro a cero: el 20 % es 200,00 euros.

```catala
#[test]
declaration scope Test_Art8_Twenty_Percent_Below_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_Below_Threshold:
  # Frontera `u - 0,01` del 20 %: 199,99 euros abonados no superan los 200,00 euros del 20 % de la base
  # y no hay derecho a la deducción.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $199.99
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art8_Twenty_Percent_At_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_At_Threshold:
  # Frontera `u` del 20 %: el requisito es «superen el 20 por ciento», así que 200,00 euros exactos
  # —iguales al 20 % de la base— no dan derecho a la deducción (ADR 003 §1.1, «superior a U» es `>`).
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $200.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art8_Twenty_Percent_Above_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_Above_Threshold:
  # Frontera `u + 0,01` del 20 %: 200,01 euros superan el 20 % de la base y la deducción es el 30 % de
  # lo abonado (0,30 x 200,01 = 60,003 -> 60,00 euros con el único redondeo final).
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $200.01
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $60.00

#[test]
declaration scope Test_Art8_Twenty_Percent_Base_Of_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_Base_Of_One_Cent:
  # Base imponible de un céntimo: el 20 % es 0,002 euros, así que un céntimo abonado ya supera el
  # umbral. El 30 % de 0,01 euros es 0,003, que redondea a cero.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $0.01
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art8_Twenty_Percent_Zero_Base_And_Zero_Paid:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_Zero_Base_And_Zero_Paid:
  # Base y cantidades a cero: 0,00 euros no superan el 20 % de una base nula y no hay deducción.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art8_Twenty_Percent_Compared_In_Decimal:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_Compared_In_Decimal:
  # El céntimo que separa la comparación en `decimal` de la comparación en `money` (ADR 003 §3.a): el
  # 20 % exacto de 1.000,03 euros es 200,006 y el producto en `money` daría 200,01. Con 200,01 euros
  # abonados el requisito se cumple y la deducción es 0,30 x 200,01 = 60,003 -> 60,00 euros, mientras
  # que la comparación redondeada a céntimos la habría dejado en 0,00.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $200.01
  definition result.general_tax_base equals $1,000.03
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $60.00

#[test]
declaration scope Test_Art8_Twenty_Percent_Uses_Both_Tax_Bases:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Twenty_Percent_Uses_Both_Tax_Bases:
  # La base imponible del art. 8 es «la suma de la base imponible general y la del ahorro»: 800,00 +
  # 200,00 = 1.000,00 euros, cuyo 20 % son 200,00. Con 200,01 euros abonados hay derecho y la
  # deducción es 60,00 euros.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $200.01
  definition result.general_tax_base equals $800.00
  definition result.savings_tax_base equals $200.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $60.00
```

## 2. Art. 8 — el 30 % y el máximo de deducción de 1.237,20 euros

```catala
#[test]
declaration scope Test_Art8_Thirty_Percent:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Thirty_Percent:
  # Art. 8, párrafo primero: el 30 % de 1.000,00 euros abonados son 300,00 euros, por debajo del tope.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $300.00

#[test]
declaration scope Test_Art8_Cap_Below_In_Output:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Cap_Below_In_Output:
  # Frontera del tope por debajo del céntimo: 0,30 x 4.123,96 = 1.237,188 -> 1.237,19 euros, un céntimo
  # por debajo de los 1.237,20 del máximo.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $4,123.96
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.19

#[test]
declaration scope Test_Art8_Cap_At_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Cap_At_Threshold:
  # Frontera `u` del tope: 0,30 x 4.124,00 = 1.237,20 euros exactos, el máximo del art. 8.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $4,124.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20

#[test]
declaration scope Test_Art8_Cap_Above_In_Input:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Cap_Above_In_Input:
  # Frontera `u + 0,01` del tope en el espacio de la entrada: 0,30 x 4.124,01 = 1.237,203, que el
  # máximo deja en 1.237,20 euros. El punto 1.237,21 no existe: el tope no se puede rebasar.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $4,124.01
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20

#[test]
declaration scope Test_Art8_Cap_Bites:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Cap_Bites:
  # El tope muerde: el 30 % de 5.000,00 euros son 1.500,00, pero la deducción se queda en 1.237,20.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $5,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20
```

## 3. Art. 8 — la edad de cuarenta años

```catala
#[test]
declaration scope Test_Art8_Age_Thirty_Nine:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Age_Thirty_Nine:
  # Frontera inferior de la edad: con 39 años cumplidos el contribuyente es «menor de cuarenta años».
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $300.00

#[test]
declaration scope Test_Art8_Age_Forty:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Age_Forty:
  # Frontera `u` de la edad: 40 años cumplidos no son «menores de cuarenta años» (ADR 003 §1.1,
  # «menor de N años» es `completed_age < N`).
  definition result.taxpayer_age equals 40
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art8_Age_Forty_One:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Age_Forty_One:
  # Frontera `u + 1` de la edad, del mismo lado que los 40 años.
  definition result.taxpayer_age equals 41
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00
```

## 4. Art. 18.1 — los dos límites de base imponible del art. 8

Con los demás requisitos cumplidos (39 años, 1.000,00 euros abonados y una base de 1.000,00), cada
límite incumplido anula la deducción y los dos se exigen a la vez.

```catala
#[test]
declaration scope Test_Art18_1_Articles_6_7_8_Limit_Failed:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art18_1_Articles_6_7_8_Limit_Failed:
  # Art. 18.1, párrafo primero: base imponible del contribuyente por encima de 26.414,22 euros
  # individuales o 37.322,20 conjuntos -> sin derecho a la deducción del art. 8.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals false
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art18_1_Family_Unit_Limit_Failed:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art18_1_Family_Unit_Limit_Failed:
  # Art. 18.1, párrafo tercero: suma de las bases imponibles de la unidad familiar por encima de
  # 61.860 euros -> sin derecho a la deducción del art. 8 aunque el límite del párrafo primero se
  # cumpla.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals false
  assertion result.primary_residence_lease_deduction = $0.00

#[test]
declaration scope Test_Art18_1_Both_Limits_Failed:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art18_1_Both_Limits_Failed:
  # Los dos límites incumplidos a la vez: una sola deducción, y nula, sin `Conflict` entre reglas.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals false
  definition result.family_unit_income_limit_met equals false
  assertion result.primary_residence_lease_deduction = $0.00
```

## 5. Clase `negative_money` — bases imponibles negativas

```catala
#[test]
declaration scope Test_Art8_Negative_General_Tax_Base:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Negative_General_Tax_Base:
  # Base imponible general negativa (arts. 48.a y 50.3 LIRPF): el 20 % de -1.000,00 euros es -200,00,
  # de modo que 500,00 euros abonados superan el umbral y la deducción es el 30 % de lo abonado —150,00
  # euros— con su tope. La base se conserva con su signo (ADR 003 §4.1).
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $500.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $150.00

#[test]
declaration scope Test_Art8_Negative_Savings_Tax_Base:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction

scope Test_Art8_Negative_Savings_Tax_Base:
  # La base del ahorro negativa compensa la general en la suma del art. 8: 1.000,00 - 2.000,00 =
  # -1.000,00 euros, cuyo 20 % es -200,00. Con 500,00 euros abonados la deducción es 150,00 euros.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $500.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $150.00
```

## 6. Art. 8 bis — el 10 % y el límite de 154,65 euros anuales

```catala
#[test]
declaration scope Test_Art8bis_Ten_Percent:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_Ten_Percent:
  # Art. 8 bis: el 10 % de 1.000,00 euros de gastos son 100,00 euros, por debajo del límite.
  definition result.lease_expenses_amount equals $1,000.00
  assertion result.lease_expenses_deduction = $100.00

#[test]
declaration scope Test_Art8bis_Zero_Expenses:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_Zero_Expenses:
  # Sin gastos satisfechos no hay deducción.
  definition result.lease_expenses_amount equals $0.00
  assertion result.lease_expenses_deduction = $0.00

#[test]
declaration scope Test_Art8bis_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_One_Cent:
  # Un céntimo de gastos: el 10 % es 0,001 euros, que redondea a cero.
  definition result.lease_expenses_amount equals $0.01
  assertion result.lease_expenses_deduction = $0.00

#[test]
declaration scope Test_Art8bis_Cap_Below_In_Output:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_Cap_Below_In_Output:
  # Frontera del límite por debajo del céntimo: 0,10 x 1.546,40 = 154,640 -> 154,64 euros, un céntimo
  # por debajo de los 154,65 del límite anual.
  definition result.lease_expenses_amount equals $1,546.40
  assertion result.lease_expenses_deduction = $154.64

#[test]
declaration scope Test_Art8bis_Cap_At_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_Cap_At_Threshold:
  # Frontera `u` del límite: 0,10 x 1.546,50 = 154,65 euros exactos, el límite del art. 8 bis.
  definition result.lease_expenses_amount equals $1,546.50
  assertion result.lease_expenses_deduction = $154.65

#[test]
declaration scope Test_Art8bis_Cap_Above_In_Input:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_Cap_Above_In_Input:
  # Frontera `u + 0,01` del límite en el espacio de la entrada: 0,10 x 1.546,51 = 154,651, que el
  # límite deja en 154,65 euros. El punto 154,66 no existe: el límite no se puede rebasar.
  definition result.lease_expenses_amount equals $1,546.51
  assertion result.lease_expenses_deduction = $154.65

#[test]
declaration scope Test_Art8bis_Cap_Bites:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction

scope Test_Art8bis_Cap_Bites:
  # El límite muerde: el 10 % de 2.000,00 euros son 200,00, pero la deducción se queda en 154,65.
  definition result.lease_expenses_amount equals $2,000.00
  assertion result.lease_expenses_deduction = $154.65
```
