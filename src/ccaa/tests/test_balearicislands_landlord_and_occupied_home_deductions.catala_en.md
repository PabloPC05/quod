> Using BalearicIslands_landlord_and_occupied_home_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-05. Deducciones del arrendador de vivienda permanente y por los gastos
# de una vivienda ocupada ilegalmente (arts. 4 quater y 4 sexties)

Los umbrales en dinero de los dos artículos se prueban en `u-0.01`, `u` y `u+0.01`: los topes de
440, 1.500, 1.800, 800, 2.000 y 500 euros, el límite de base imponible de 52.800 y 84.480 euros
del art. 4 quater.4 y el de 33.000 euros del art. 4 sexties.3, y las cuatro bases de la deducción
en `$0` y `$0.01`. Cada uno de esos nueve umbrales aparece además escrito con su literal
(`$440.01`, `$1,500.01`, `$1,800.01`, `$800.01`, `$1,999.99`, `$2,000.00`, `$2,000.01`, `$500.01` y
`$33,000.00`) en un caso propio, de modo que la frontera se fija con el importe legal tal cual y no
solo con la base que lo alcanza. Los porcentajes del 75 %, 50 % y 40 % no son umbrales monetarios
sino el tipo aplicable: se fijan en su valor exacto, y la frontera se mide en la base sobre la que
actúan.

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo. La cadena es `min(75 % × primas; 440)`, `min(50 % × gastos; 1.500 o 1.800)`,
`min(50 % × rendimiento neto; 800 × días ÷ 365; 2.000)` y `min(40 % × gastos; 500)`, con una sola
conversión a `money` y el resultado acotado en `$0` (ADR 003 §3.d.1 y §4.1). La fracción `días ÷ 365`
del prorrateo se acota en `[0, 1]` (ADR 003 §3.e.2): la «parte proporcional» solo reduce el máximo
anual de 800 euros y nunca lo rebasa, de ahí el caso de 366 días.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con primas, gastos y
rendimientos netos negativos que dejan la deducción en `$0` (ADR 003 §4.1 y §4.4), incluidos los
casos en que solo el suelo evita un importe negativo; y `zero_divisor`, con `period_days` a 0 y a 1
día alrededor de la guarda `Integer.max of (period_days, 1)` del prorrateo del art. 4 quater.3.

Los requisitos de las letras a) a c) de los dos apartados del art. 4 quater —un año de duración
inicial, fianza depositada a favor del Instituto Balear de la Vivienda, rendimiento declarado como
capital inmobiliario—, los dos ejercicios sin arrendar, los 15 euros mensuales por metro cuadrado
de superficie útil, los seis meses y el índice de referencia llegan al módulo como el booleano
`requirements_met` que entrega el llamador: se prueban en sus dos valores (ADR 003 §4.2).

## Artículo 4 quater.1. Deducción por las primas de seguros que cubren el impago de las rentas

```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Base_Cero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Base_Cero:
  definition result.insurance_premiums_paid equals $0
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  # Base de la deducción en `$0`: el 75 % de 0,00 son 0,00.
  assertion result.landlord_insurance_premium_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Base_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Base_Un_Centimo:
  definition result.insurance_premiums_paid equals $0.01
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  # El 75 % de 0,01 son 0,0075 euros, que la conversión única a `money` redondea al alza a 0,01.
  assertion result.landlord_insurance_premium_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Tipo_Setenta_Y_Cinco:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Tipo_Setenta_Y_Cinco:
  definition result.insurance_premiums_paid equals $1,000
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  # Tipo del art. 4 quater.1: el 75 % de 1.000 euros son 750,00, por encima del tope de 440,00.
  assertion result.landlord_insurance_premium_deduction = $440.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Tope_Menos_Un_Centimo:
  # Primas de 586,65 euros: el 75 % son 439,99 (frontera 439,99 / 440,00 / 440,01).
  definition result.insurance_premiums_paid equals $586.65
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $439.99
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Tope_Exacto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Tope_Exacto:
  # El 75 % de 586,66 euros son 439,995, que la conversión única a `money` lleva al tope exacto.
  definition result.insurance_premiums_paid equals $586.66
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Tope_Mas_Un_Centimo:
  # El 75 % de 586,68 euros son 440,01: el tope de 440,00 lo recorta.
  definition result.insurance_premiums_paid equals $586.68
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Base_Del_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Base_Del_Tope_Mas_Un_Centimo:
  # Primas de $440.01, un céntimo por encima del máximo de 440 euros del apartado 1: el 75 % son
  # 330,0075, que la conversión única lleva a 330,01 y todavía no alcanzan el tope.
  definition result.insurance_premiums_paid equals $440.01
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $330.01
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Renta_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Renta_Individual_Menos_Un_Centimo:
  definition result.insurance_premiums_paid equals $400
  definition result.requirements_met equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base imponible total de 52.799,99 euros, por debajo del límite individual del art. 4 quater.4.
  assertion result.landlord_insurance_premium_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Renta_Individual_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Renta_Individual_Exacta:
  definition result.insurance_premiums_paid equals $400
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000
  definition result.savings_tax_base equals $2,800
  definition result.filing_mode equals Individual
  # «No supere» es `<=`: una base imponible total de exactamente 52.800,00 euros sí da derecho.
  assertion result.landlord_insurance_premium_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Renta_Individual_Mas_Un_Centimo:
  definition result.insurance_premiums_paid equals $400
  definition result.requirements_met equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del límite individual de 52.800,00 euros: no hay derecho a la deducción.
  assertion result.landlord_insurance_premium_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Renta_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Renta_Conjunta_Menos_Un_Centimo:
  definition result.insurance_premiums_paid equals $400
  definition result.requirements_met equals true
  definition result.general_tax_base equals $84,479.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Base imponible total de 84.479,99 euros, por debajo del límite de la tributación conjunta.
  assertion result.landlord_insurance_premium_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Renta_Conjunta_Exacta:
  definition result.insurance_premiums_paid equals $400
  definition result.requirements_met equals true
  definition result.general_tax_base equals $80,000
  definition result.savings_tax_base equals $4,480
  definition result.filing_mode equals Joint
  # Base imponible total de exactamente 84.480,00 euros: el límite se cumple y la deducción procede.
  assertion result.landlord_insurance_premium_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Renta_Conjunta_Mas_Un_Centimo:
  definition result.insurance_premiums_paid equals $400
  definition result.requirements_met equals true
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Un céntimo por encima del límite de la tributación conjunta: no hay derecho a la deducción.
  assertion result.landlord_insurance_premium_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Requisitos_No_Cumplidos:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Requisitos_No_Cumplidos:
  definition result.insurance_premiums_paid equals $1,000
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  # Sin las letras a) a c) del art. 4 quater.1 no hay derecho: 750,00 euros de base no deducen nada.
  assertion result.landlord_insurance_premium_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_1_Primas_Negativas:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_W2IB05_1_Primas_Negativas:
  definition result.insurance_premiums_paid equals -$100
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $5,000
  definition result.filing_mode equals Individual
  # Primas negativas (dato fuera de dominio): el 75 % son -75,00 y el suelo en `$0` lo neutraliza.
  assertion result.landlord_insurance_premium_deduction = $0.00
```

## Artículo 4 quater.2. Deducción por los demás gastos del arrendador

```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Base_Cero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Base_Cero:
  definition result.expenses_paid equals $0
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base de la deducción en `$0`: el 50 % de 0,00 son 0,00.
  assertion result.landlord_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Base_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Base_Un_Centimo:
  definition result.expenses_paid equals $0.01
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # El 50 % de 0,01 son 0,005 euros, que la conversión única a `money` redondea al alza a 0,01.
  assertion result.landlord_expenses_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Tipo_Cincuenta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Tipo_Cincuenta:
  definition result.expenses_paid equals $1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Tipo del art. 4 quater.2: el 50 % de 1.000 euros son 500,00, por debajo del tope de 1.500,00.
  assertion result.landlord_expenses_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Tope_Menos_Un_Centimo:
  # Gastos de 2.999,98 euros: el 50 % son 1.499,99 (frontera 1.499,99 / 1.500,00 / 1.500,01).
  definition result.expenses_paid equals $2,999.98
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,499.99
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Tope_Exacto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Tope_Exacto:
  # El 50 % de 3.000,00 euros son 1.500,00 exactos: el tope no recorta nada.
  definition result.expenses_paid equals $3,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Tope_Mas_Un_Centimo:
  # Gastos de 3.000,02 euros: el 50 % son 1.500,01 y el tope de 1.500,00 los recorta.
  definition result.expenses_paid equals $3,000.02
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Base_Del_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Base_Del_Tope_Mas_Un_Centimo:
  # Gastos de $1,500.01, un céntimo por encima del tope del apartado 2: el 50 % son 750,005, que la
  # conversión única lleva al céntimo más próximo, mitad al alza (ADR 003 §3.d.2), así que el tope
  # todavía no actúa.
  definition result.expenses_paid equals $1,500.01
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $750.01
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Administracion_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Administracion_Tope_Menos_Un_Centimo:
  # Arrendamiento a la Administración con 3.599,98 euros de gastos: el 50 % son 1.799,99
  # (frontera 1.799,99 / 1.800,00 / 1.800,01).
  definition result.expenses_paid equals $3,599.98
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,799.99
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Administracion_Tope_Exacto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Administracion_Tope_Exacto:
  # El 50 % de 3.600,00 euros son 1.800,00 exactos: el tope incrementado no recorta nada.
  definition result.expenses_paid equals $3,600
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Administracion_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Administracion_Tope_Mas_Un_Centimo:
  # Gastos de 3.600,02 euros: el 50 % son 1.800,01 y el tope de 1.800,00 los recorta.
  definition result.expenses_paid equals $3,600.02
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Administracion_Base_Del_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Administracion_Base_Del_Tope_Mas_Un_Centimo:
  # Gastos de $1,800.01, un céntimo por encima del tope incrementado del párrafo final del
  # apartado 2: el 50 % son 900,005, que la conversión única lleva a 900,01 (mitad al alza,
  # ADR 003 §3.d.2), todavía por debajo de los 1.800,00 del tope.
  definition result.expenses_paid equals $1,800.01
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $900.01
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Administracion_Supera_El_Tope_General:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Administracion_Supera_El_Tope_General:
  definition result.expenses_paid equals $3,400
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # El 50 % de 3.400 euros son 1.700,00: por encima del tope general de 1.500,00 y por debajo del
  # incrementado de 1.800,00, el importe se admite entero y el tope de 1.800 sustituye al de 1.500.
  assertion result.landlord_expenses_deduction = $1,700.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Renta_Individual_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Renta_Individual_Exacta:
  definition result.expenses_paid equals $1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base imponible total de exactamente 52.800,00 euros: el límite del art. 4 quater.4 se cumple.
  assertion result.landlord_expenses_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Renta_Individual_Mas_Un_Centimo:
  definition result.expenses_paid equals $1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del límite individual: no hay derecho a la deducción.
  assertion result.landlord_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Renta_Conjunta_Exacta:
  definition result.expenses_paid equals $1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $84,480
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Base imponible total de exactamente 84.480,00 euros en tributación conjunta: la deducción procede.
  assertion result.landlord_expenses_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Renta_Conjunta_Mas_Un_Centimo:
  definition result.expenses_paid equals $1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $80,000
  definition result.savings_tax_base equals $4,480.01
  definition result.filing_mode equals Joint
  # Un céntimo por encima del límite de la tributación conjunta: no hay derecho a la deducción.
  assertion result.landlord_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Requisitos_No_Cumplidos:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Requisitos_No_Cumplidos:
  definition result.expenses_paid equals $1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Sin las letras a) a c) del apartado 2 —o del apartado 1— no hay derecho a la deducción.
  assertion result.landlord_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_2_Gastos_Negativos:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_W2IB05_2_Gastos_Negativos:
  definition result.expenses_paid equals -$1,000
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Gastos negativos (dato fuera de dominio): el 50 % son -500,00 y el suelo en `$0` lo neutraliza.
  assertion result.landlord_expenses_deduction = $0.00
```

## Artículo 4 quater.3. Deducción por la renovación temporal del arrendamiento

```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Base_Cero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Base_Cero:
  definition result.net_rental_income equals $0
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base de la deducción en `$0`: el 50 % del rendimiento neto son 0,00.
  assertion result.lease_renewal_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Base_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Base_Un_Centimo:
  definition result.net_rental_income equals $0.01
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # El 50 % de 0,01 son 0,005 euros, que la conversión única a `money` redondea al alza a 0,01.
  assertion result.lease_renewal_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tipo_Cincuenta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tipo_Cincuenta:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Tipo del art. 4 quater.3: el 50 % de 1.000 euros son 500,00, por debajo del máximo anual.
  assertion result.lease_renewal_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tope_Vivienda_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tope_Vivienda_Menos_Un_Centimo:
  # Rendimiento neto de 1.599,98 euros: el 50 % son 799,99 (frontera 799,99 / 800,00 / 800,01).
  definition result.net_rental_income equals $1,599.98
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $799.99
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tope_Vivienda_Exacto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tope_Vivienda_Exacto:
  # El 50 % de 1.600,00 euros son 800,00 exactos: el máximo anual no recorta nada.
  definition result.net_rental_income equals $1,600
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tope_Vivienda_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tope_Vivienda_Mas_Un_Centimo:
  # Rendimiento neto de 1.600,02 euros: el 50 % son 800,01 y el máximo anual de 800,00 lo recorta.
  definition result.net_rental_income equals $1,600.02
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Base_Del_Maximo_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Base_Del_Maximo_Mas_Un_Centimo:
  # Rendimiento neto de $800.01, un céntimo por encima del máximo anual por vivienda: el 50 % son
  # 400,005, que la conversión única lleva a 400,01, mitad al alza (ADR 003 §3.d.2), sin llegar al
  # máximo proporcional de un periodo completo.
  definition result.net_rental_income equals $800.01
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $400.01
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Medio_Periodo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Medio_Periodo:
  # 182 días de 365: el máximo proporcional por vivienda es 800 × 182 ÷ 365 = 398,904109…, que se
  # arrastra exacto en `decimal` y se redondea una sola vez a 398,90 (ADR 003 §3.d.1).
  definition result.net_rental_income equals $5,000
  definition result.period_days equals 182
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $398.90
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Un_Dia_Menos:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Un_Dia_Menos:
  # 364 días de 365: el máximo proporcional es 800 × 364 ÷ 365 = 797,808219…, redondeado a 797,81.
  definition result.net_rental_income equals $5,000
  definition result.period_days equals 364
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $797.81
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Periodo_Completo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Periodo_Completo:
  # 365 días: la parte proporcional del máximo es el máximo anual entero, 800,00 euros.
  definition result.net_rental_income equals $5,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Anio_Bisiesto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Parte_Proporcional_Anio_Bisiesto:
  # 366 días: sin acotar la fracción a 1, el máximo por vivienda sería 800 × 366 ÷ 365 = 802,19 y el
  # tope legal se rebasaría. La «parte proporcional» solo reduce el máximo anual, así que el cociente
  # se acota en `[0, 1]` (ADR 003 §3.e.2) y la deducción se queda en los 800,00 euros del máximo.
  definition result.net_rental_income equals $5,000
  definition result.period_days equals 366
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Divisor_Cero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Divisor_Cero:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 0
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un periodo de cero días es un dato fuera de dominio; la guarda `Integer.max of (period_days, 1)`
  # deja el divisor en 1 día y el máximo proporcional en 800 ÷ 365 = 2,191780…, redondeado a 2,19.
  assertion result.lease_renewal_deduction = $2.19
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Divisor_Un_Dia:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Divisor_Un_Dia:
  # Un solo día de periodo impositivo da el mismo máximo proporcional que la guarda del divisor cero.
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 1
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $2.19
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tope_Contribuyente_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tope_Contribuyente_Menos_Un_Centimo:
  # Rendimiento neto de $1,999.99, un céntimo por debajo del tope de $2,000.00 por contribuyente:
  # el 50 % son 999,995 y el máximo por vivienda de un periodo completo (800,00) lo recorta antes de
  # la conversión única a `money`.
  definition result.net_rental_income equals $1,999.99
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tope_Contribuyente_Exacto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tope_Contribuyente_Exacto:
  # Rendimiento neto de $2,000.00 exactos, el tope por contribuyente: el 50 % son 1.000,00 y la
  # deducción se queda en el máximo por vivienda de 800,00, que es el único de los dos topes que
  # puede morder con una sola vivienda y el periodo impositivo completo.
  definition result.net_rental_income equals $2,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Tope_Contribuyente_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Tope_Contribuyente_Mas_Un_Centimo:
  # Rendimiento neto de $2,000.01, un céntimo por encima del tope por contribuyente: el 50 % son
  # 1.000,005 y el máximo por vivienda de 800,00 vuelve a recortarlos antes de la conversión única a
  # `money`, de modo que ninguno de los dos topes por contribuyente llega a morder.
  definition result.net_rental_income equals $2,000.01
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Renta_Individual_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Renta_Individual_Exacta:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base imponible total de exactamente 52.800,00 euros: el límite del art. 4 quater.4 se cumple.
  assertion result.lease_renewal_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Renta_Individual_Mas_Un_Centimo:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del límite individual: no hay derecho a la deducción.
  assertion result.lease_renewal_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Renta_Conjunta_Exacta:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $84,480
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Base imponible total de exactamente 84.480,00 euros en tributación conjunta: la deducción procede.
  assertion result.lease_renewal_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Renta_Conjunta_Mas_Un_Centimo:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Un céntimo por encima del límite de la tributación conjunta: no hay derecho a la deducción.
  assertion result.lease_renewal_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Requisitos_No_Cumplidos:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Requisitos_No_Cumplidos:
  definition result.net_rental_income equals $1,000
  definition result.period_days equals 365
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Sin renovación temporal, sin nuevo arrendamiento dentro de los seis meses ni renta contenida
  # dentro del índice de referencia, no hay derecho a la deducción.
  assertion result.lease_renewal_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_3_Renovacion_Rendimiento_Negativo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_W2IB05_3_Renovacion_Rendimiento_Negativo:
  definition result.net_rental_income equals -$1,000
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Rendimiento neto negativo (dato fuera de dominio): el 50 % son -500,00 y el suelo en `$0` lo anula.
  assertion result.lease_renewal_deduction = $0.00
```

## Artículo 4 sexties. Deducción por los gastos de una vivienda ocupada ilegalmente

```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Base_Cero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Base_Cero:
  definition result.deductible_expenses equals $0
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base de la deducción en `$0`: el 40 % de 0,00 son 0,00.
  assertion result.illegally_occupied_home_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Base_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Base_Un_Centimo:
  definition result.deductible_expenses equals $0.01
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # El 40 % de 0,01 son 0,004 euros, que la conversión única a `money` redondea a 0,00.
  assertion result.illegally_occupied_home_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Tipo_Cuarenta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Tipo_Cuarenta:
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Tipo del art. 4 sexties.1: el 40 % de 1.000 euros son 400,00, por debajo del límite de 500,00.
  assertion result.illegally_occupied_home_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Tope_Menos_Un_Centimo:
  # Gastos de 1.249,97 euros: el 40 % son 499,988, que la conversión única redondea a 499,99
  # (frontera 499,99 / 500,00 / 500,01).
  definition result.deductible_expenses equals $1,249.97
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $499.99
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Tope_Exacto:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Tope_Exacto:
  # El 40 % de 1.250,00 euros son 500,00 exactos: el límite no recorta nada.
  definition result.deductible_expenses equals $1,250
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Tope_Mas_Un_Centimo:
  # Gastos de 1.250,02 euros: el 40 % son 500,008 y el límite de 500,00 los recorta.
  definition result.deductible_expenses equals $1,250.02
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Base_Del_Limite_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Base_Del_Limite_Mas_Un_Centimo:
  # Gastos de $500.01, un céntimo por encima del límite del art. 4 sexties.1: el 40 % son 200,004,
  # que la conversión única lleva a 200,00, así que el límite no llega a actuar.
  definition result.deductible_expenses equals $500.01
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Renta_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Renta_Individual_Menos_Un_Centimo:
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base imponible total de 32.999,99 euros, por debajo del límite individual del art. 4 sexties.3.
  assertion result.illegally_occupied_home_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Renta_Individual_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Renta_Individual_Exacta:
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $3,000
  definition result.filing_mode equals Individual
  # «No puede superar» es `<=`: una base imponible total de exactamente 33.000,00 euros sí deduce.
  assertion result.illegally_occupied_home_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Renta_Individual_Limite_Literal:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Renta_Individual_Limite_Literal:
  # La base imponible general sola, con $33,000.00 exactos y la base del ahorro en cero, agota el
  # límite individual del art. 4 sexties.3 sin superarlo: la deducción del 40 % de 1.000,00 procede.
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Renta_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Renta_Individual_Mas_Un_Centimo:
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del límite individual de 33.000,00 euros: no hay derecho a la deducción.
  assertion result.illegally_occupied_home_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Renta_Conjunta_Exacta:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Renta_Conjunta_Exacta:
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Base imponible total de exactamente 52.800,00 euros en tributación conjunta: la deducción procede.
  assertion result.illegally_occupied_home_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Renta_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Renta_Conjunta_Mas_Un_Centimo:
  definition result.deductible_expenses equals $1,000
  definition result.general_tax_base equals $50,000
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Joint
  # Un céntimo por encima del límite de la tributación conjunta: no hay derecho a la deducción.
  assertion result.illegally_occupied_home_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB05_4_Ocupada_Gastos_Negativos:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_W2IB05_4_Ocupada_Gastos_Negativos:
  definition result.deductible_expenses equals -$1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Gastos negativos (dato fuera de dominio): el 40 % son -400,00 y el suelo en `$0` los neutraliza.
  assertion result.illegally_occupied_home_deduction = $0.00
```
