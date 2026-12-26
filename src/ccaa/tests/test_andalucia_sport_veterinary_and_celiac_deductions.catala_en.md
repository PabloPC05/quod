> Using Andalucia_sport_veterinary_and_celiac_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AN-11 Deducciones por ejercicio físico, gastos veterinarios y enfermedad celíaca

Los cinco umbrales del ticket se prueban en su frontera, y los importes esperados están calculados a
mano desde los arts. 22 bis, 22 ter y 22 quater de la Ley 5/2021, sin ejecutar el módulo.

- **100,00 euros anuales por contribuyente (arts. 22 bis.2 y 22 ter.2).** Es un tope, no una
  comparación: por debajo se cobra el porcentaje exacto del gasto —99,99 euros se quedan en 99,99— y
  a partir de él la deducción es 100,00 euros. El punto `u + 0,01` se prueba con el gasto que llevaría
  la deducción a 100,01 o 100,0095: el tope lo absorbe y la salida sigue siendo 100,00, que es
  justamente lo que el precepto manda.
- **80.000,00 euros en tributación individual y 100.000,00 en conjunta (art. 22 ter.5.c).** «No
  supere» es `<=` (ADR 003 §1.1): el valor exacto da derecho y el céntimo siguiente lo quita. Cada
  frontera se prueba con la base general sola y con las dos bases repartidas, que es como llegan del
  cierre de la Oleada 1.
- **1 de enero de 2025 (arts. 22 ter.2 y 22 ter.6).** Se prueba en la fecha de adquisición —2024-12-31
  queda fuera, 2025-01-01 y 2025-01-02 dentro— y en la fecha de devengo, porque los gastos solo son
  deducibles desde ese día; el perro de asistencia queda exento de la fecha mínima de adquisición.
- **Tres años (art. 22 ter.2.b).** La ventana de la adopción se prueba en el último día y en el
  siguiente —2028-06-15 entra y 2028-06-16 no— frente al año del art. 22 ter.2.a), que en la misma
  fecha de adopción cerraría el 2026-06-15. Se añaden los dos extremos de mes del ADR 003 §2.2
  (31 de enero más tres años y 29 de febrero de un año bisiesto) y el día de partida excluido.

Las cuantías fijas —100 euros por persona con enfermedad celíaca y el reparto por partes iguales del
art. 22 quater.3— se prueban por su valor exacto y por los que resultan de combinarlas: 200,00 con dos
personas y un contribuyente, 150,00 con tres personas y dos contribuyentes, 33,33 con una persona y
tres contribuyentes y 133,33 con cuatro personas y tres contribuyentes.

Clases de entrada del ticket: `negative_money` con cuotas de gimnasio, gastos veterinarios y bases
imponibles negativas; `zero_divisor` con `taxpayers_sharing_deduction` en 0; y `boundary_dates` con
las fechas de fin de mes (2024-12-31, 2025-01-31, 2025-12-31, 2028-01-31) y el 29 de febrero de 2024.
`$0` se prueba en `$0.00` y en `$0.01` en las tres deducciones.

## Artículo 22 bis — cuotas de ejercicio físico y práctica deportiva

### Art. 22 bis.1 — el 15 por ciento de las cantidades satisfechas

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Quarter_Of_Fees:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Quarter_Of_Fees:
  # Art. 22 bis.1: el 15 % de 600,00 euros de cuotas de pertenencia o adhesión es 90,00.
  definition result.sport_activity_fees equals $600.00
  assertion result.sport_and_physical_activity_deduction = $90.00
```

### Art. 22 bis.2 — frontera del máximo de 100 euros

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Cap_Just_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Cap_Just_Below:
  # Frontera inferior del tope: el 15 % de 666,60 euros son 99,99, que se cobran íntegros porque
  # todavía no alcanzan los 100 euros del art. 22 bis.2.
  definition result.sport_activity_fees equals $666.60
  assertion result.sport_and_physical_activity_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Cap_At_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Cap_At_Threshold:
  # Art. 22 bis.2: el 15 % de 666,67 euros son 100,0005, que redondeados al céntimo son 100,00 y
  # coinciden con el importe máximo.
  definition result.sport_activity_fees equals $666.67
  assertion result.sport_and_physical_activity_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Cap_Over_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Cap_Over_Threshold:
  # Frontera superior del tope: el 15 % de 666,73 euros son 100,0095, es decir 100,01 antes de
  # acotar; el importe máximo del art. 22 bis.2 lo deja en 100,00.
  definition result.sport_activity_fees equals $666.73
  assertion result.sport_and_physical_activity_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Integrador_Art22bis_Cap_Literal_U_Plus:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Integrador_Art22bis_Cap_Literal_U_Plus:
  # Integrador (check_boundaries): el punto u+0,01 del tope de 100 euros con su literal. El 15 % de
  # 666,74 euros son 100,011; el art. 22 bis.2 impide llegar a 100,01 y la deducción es 100,00.
  definition result.sport_activity_fees equals $666.74
  assertion result.sport_and_physical_activity_deduction < $100.01
  assertion result.sport_and_physical_activity_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Cap_Absorbs_Large_Fees:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Cap_Absorbs_Large_Fees:
  # Art. 22 bis.2: el tope es anual y por contribuyente, no proporcional al gasto. Con 1.500,00 euros
  # de cuotas el 15 % serían 225,00 y la deducción se queda en 100,00.
  definition result.sport_activity_fees equals $1,500.00
  assertion result.sport_and_physical_activity_deduction = $100.00
```

### `$0` y cuantías negativas

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Zero_Fees:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Zero_Fees:
  # Sin cantidades satisfechas no hay deducción: `$0.00` de cuotas dan `$0.00`.
  definition result.sport_activity_fees equals $0.00
  assertion result.sport_and_physical_activity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Cent_Fees:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Cent_Fees:
  # Un céntimo de cuotas da 0,0015 euros de deducción, que redondeados al céntimo son 0,00.
  definition result.sport_activity_fees equals $0.01
  assertion result.sport_and_physical_activity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22bis_Negative_Fees:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Art22bis_Negative_Fees:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio y la
  # deducción en cuota nunca resulta negativa (ADR 003 §4.1), así que la salida es `$0.00` y no
  # -7,50.
  definition result.sport_activity_fees equals -$50.00
  assertion result.sport_and_physical_activity_deduction = $0.00
```

## Artículo 22 ter — gastos veterinarios

### Art. 22 ter.1 — el 30 por ciento de los gastos satisfechos

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Thirty_Percent:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Thirty_Percent:
  # Arts. 22 ter.1, 22 ter.2.a) y 22 ter.6: animal no adoptado adquirido el 15 de junio de 2025, gastos
  # satisfechos en el período que devenga el 31 de diciembre de 2025 —dentro del año siguiente a la
  # adquisición—, contribuyente con 60.000 euros de bases en tributación individual. El 30 % de 200,00
  # euros son 60,00.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

### Art. 22 ter.2 — frontera del máximo de 100 euros

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Cap_Just_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Cap_Just_Below:
  # Frontera inferior del tope: el 30 % de 333,30 euros son 99,99, por debajo de los 100 euros del
  # art. 22 ter.2.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $333.30
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Cap_Over_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Cap_Over_Threshold:
  # Frontera superior del tope: el 30 % de 333,34 euros son 100,002, es decir 100,00 al céntimo; con
  # 500,00 euros serían 150,00. En los dos casos el importe máximo del art. 22 ter.2 lo deja en 100,00.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $333.34
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Cap_Absorbs_Large_Expenses:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Cap_Absorbs_Large_Expenses:
  # Art. 22 ter.2: el tope es anual y por contribuyente. El 30 % de 1.000,00 euros serían 300,00 y la
  # deducción se queda en 100,00.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $1,000.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

### Art. 22 ter.5.c) — frontera de los 80.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Individual_Just_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Individual_Just_Below:
  # Art. 22 ter.5.c): 79.999,99 euros de base imponible general están por debajo del límite de 80.000
  # euros en tributación individual, así que la deducción se aplica entera.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Individual_At_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Individual_At_Threshold:
  # «No supere» es `<=` (ADR 003 §1.1): 80.000,00 euros exactos de base imponible general, con la del
  # ahorro en cero, dan derecho a la deducción.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Individual_Over_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Individual_Over_Threshold:
  # Art. 22 ter.5.c): 80.000,01 euros superan el límite de la tributación individual y la deducción
  # se queda en cero.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Sum_At_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Sum_At_Threshold:
  # El límite se mide sobre la suma de las dos bases imponibles: 60.000,00 generales más 20.000,00
  # del ahorro son exactamente 80.000,00 y dan derecho en tributación individual.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Sum_Over_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Sum_Over_Threshold:
  # Un céntimo más en la base general —60.000,01 más 20.000,00 del ahorro— supera los 80.000 euros y
  # deja la deducción en cero.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $60,000.01
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Individual_Rate_Not_Applied_To_Joint:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Individual_Rate_Not_Applied_To_Joint:
  # El umbral de 80.000 euros es solo de la tributación individual: los mismos 100.000,00 euros que en
  # conjunta dan derecho a la deducción la dejan en cero en individual.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Negative_Base:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Negative_Base:
  # Clase `negative_money`: la base imponible general es negativa y se conserva con su signo (arts.
  # 48.a y 50.3 LIRPF, ADR 003 §4.1); la suma queda muy por debajo del límite y la deducción se
  # aplica entera.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals -$50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

### Art. 22 ter.5.c) — frontera de los 100.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Joint_Just_Below:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Joint_Just_Below:
  # Art. 22 ter.5.c): 99.999,99 euros de base imponible general están por debajo del límite de 100.000
  # euros en tributación conjunta.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Joint_At_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Joint_At_Threshold:
  # «No supere» es `<=` (ADR 003 §1.1): 100.000,00 euros exactos en tributación conjunta dan derecho.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $30,000.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Income_Limit_Joint_Over_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Income_Limit_Joint_Over_Threshold:
  # Art. 22 ter.5.c): 100.000,01 euros superan el límite de la tributación conjunta.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```

### Arts. 22 ter.2.a) y 22 ter.6 — frontera del 1 de enero de 2025

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Acquisition_Before_2025:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Acquisition_Before_2025:
  # Art. 22 ter.6: una adquisición formalizada el 31 de diciembre de 2024 queda fuera del derecho,
  # aunque los gastos se satisfagan en 2025 y estén dentro del año siguiente a la adquisición.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-31|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Acquisition_At_First_Day_Of_2025:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Acquisition_At_First_Day_Of_2025:
  # «a partir del 1 de enero de 2025» incluye ese día (ADR 003 §1.1): la adquisición del 1 de enero
  # de 2025 da derecho y la ventana del año siguiente alcanza el 1 de enero de 2026.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Acquisition_After_First_Day_Of_2025:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Acquisition_After_First_Day_Of_2025:
  # El día siguiente al umbral también da derecho.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-02|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Accrual_Before_2025:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Accrual_Before_2025:
  # Arts. 22 ter.2 y 22 ter.6: los gastos solo son deducibles «desde el 1 de enero de 2025». Un perro
  # de asistencia adquirido en 2020 no genera deducción en el período que devenga el 31 de diciembre
  # de 2024, aunque su período de tenencia cubra esa fecha.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2020-03-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2024-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

### Art. 22 ter.2.a) — frontera del año siguiente a la adquisición

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_One_Year_Window_Day_Before_End:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_One_Year_Window_Day_Before_End:
  # Art. 22 ter.2.a): el año siguiente a la adquisición del 15 de junio de 2025 vence el 15 de junio de
  # 2026; el 14 de junio de 2026 está dentro.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-06-14|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_One_Year_Window_Last_Day:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_One_Year_Window_Last_Day:
  # El último día del plazo entra en la ventana: el 15 de junio de 2026.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_One_Year_Window_Day_After_End:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_One_Year_Window_Day_After_End:
  # Art. 22 ter.2.a): el 16 de junio de 2026 puede incluir gastos pagados dentro de la ventana aunque el período devengue después del aniversario.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-06-16|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Window_Excludes_Acquisition_Day:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Window_Excludes_Acquisition_Day:
  # ADR 073: el día de adquisición queda fuera de la ventana del pago; por ello el llamador entrega
  # un agregado elegible de cero aunque el período impositivo sea ese mismo día.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $0.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

### Art. 22 ter.2.b) — frontera de los tres años siguientes a la adopción

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Three_Year_Window_Day_Before_End:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Three_Year_Window_Day_Before_End:
  # Art. 22 ter.2.b): la adopción del 15 de junio de 2025 abre tres años, y el 14 de junio de 2028
  # está dentro. La misma fecha de devengo quedaría fuera si el animal no se hubiera adoptado.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-06-14|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Three_Year_Window_Last_Day:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Three_Year_Window_Last_Day:
  # El último día de los tres años, el 15 de junio de 2028, entra en la ventana.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Three_Year_Window_Day_After_End:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Three_Year_Window_Day_After_End:
  # ADR 073: el pago posterior al aniversario queda fuera y el llamador entrega un agregado elegible de cero.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $0.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-06-16|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Adoption_Extends_Beyond_One_Year:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Adoption_Extends_Beyond_One_Year:
  # El 16 de junio de 2026 queda fuera del año del art. 22 ter.2.a) pero dentro de los tres años del
  # art. 22 ter.2.b), que es el plazo de la adopción.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-06-16|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

### Art. 22 ter.2.b) — extremos de mes del ADR 003 §2.2

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Three_Year_Window_Month_End:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Three_Year_Window_Month_End:
  # ADR 073: el llamador aplica la fecha de pago frente al aniversario de 31 de enero y entrega el
  # agregado de pagos elegibles; el scope conserva la deducción.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-31|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-01-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Three_Year_Window_Month_End_Over:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Three_Year_Window_Month_End_Over:
  # El pago posterior al aniversario queda fuera; el llamador entrega un agregado elegible de cero.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $0.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-31|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-02-01|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_One_Year_Window_Leap_Day:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_One_Year_Window_Leap_Day:
  # El 31 de enero de 2025 más un año es el 31 de enero de 2026 y ese día entra en la ventana del art.
  # 22 ter.2.a).
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-31|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

### Art. 22 ter.2.c) — todo el período de tenencia del perro de asistencia

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Assistance_Dog_No_End_Date:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Assistance_Dog_No_End_Date:
  # Art. 22 ter.2.c) y 22 ter.6: el perro de asistencia adquirido el 29 de febrero de 2024 —antes del
  # 1 de enero de 2025— se deduce durante todo el período de tenencia, sin la ventana del año ni la de
  # los tres años y sin la fecha mínima de adquisición.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2024-02-29|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Assistance_Dog_Long_Tenure:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Assistance_Dog_Long_Tenure:
  # Art. 22 ter.2.c): la tenencia del perro de asistencia adquirido en 2020 sigue dando derecho en
  # 2025, muy por encima de los tres años del animal adoptado.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $200.00
  definition result.animal_acquisition_or_adoption_date equals |2020-03-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```

### `$0` y gastos negativos

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Zero_Expenses:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Zero_Expenses:
  # Sin gastos veterinarios no hay deducción: `$0.00` dan `$0.00`.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $0.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Cent_Expenses:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Cent_Expenses:
  # Un céntimo de gasto da 0,003 euros de deducción, que redondeados al céntimo son 0,00.
  definition result.veterinary_expenses_paid_in_qualifying_period equals $0.01
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22ter_Negative_Expenses:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Art22ter_Negative_Expenses:
  # Clase `negative_money`: un gasto negativo no puede producir una deducción negativa (ADR 003 §4.1);
  # el 30 % de -100,00 euros serían -30,00 y la salida es `$0.00`.
  definition result.veterinary_expenses_paid_in_qualifying_period equals -$100.00
  definition result.animal_acquisition_or_adoption_date equals |2025-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## Artículo 22 quater — enfermedad celíaca diagnosticada

### Art. 22 quater.1 — 100 euros por persona integrante del núcleo familiar

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_One_Member:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_One_Member:
  # Art. 22 quater.1: una persona con enfermedad celíaca y un solo contribuyente con derecho dan
  # 100,00 euros.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Two_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Two_Members:
  # Art. 22 quater.1: la cuantía es por cada persona, no una vez por familia: dos personas con
  # enfermedad celíaca dan 100,00 + 100,00 = 200,00.
  definition result.celiac_family_members_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Zero_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Zero_Members:
  # Sin ninguna persona diagnosticada no hay deducción: el contador en 0 da `$0.00`.
  definition result.celiac_family_members_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Negative_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Negative_Members:
  # Clase `negative_money`: un contador negativo es un dato fuera de dominio y la deducción nunca es
  # negativa (ADR 003 §4.1); se acota en 0 y la salida es `$0.00`.
  definition result.celiac_family_members_count equals -1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_disease_family_deduction = $0.00
```

### Art. 22 quater.3 — reparto por partes iguales

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Two_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Two_Taxpayers:
  # Art. 22 quater.3: 200,00 euros entre dos contribuyentes con derecho por las mismas dos personas
  # son 100,00 cada uno.
  definition result.celiac_family_members_count equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_disease_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Three_Taxpayers_Two_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Three_Taxpayers_Two_Members:
  # Art. 22 quater.3: 200,00 euros entre dos contribuyentes son 100,00 para cada uno; con tres
  # contribuyentes y tres personas, 300,00 entre tres son 100,00. Y 300,00 entre dos son 150,00.
  definition result.celiac_family_members_count equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_disease_family_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_One_Member_Three_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_One_Member_Three_Taxpayers:
  # Art. 22 quater.3: 100,00 euros repartidos entre tres contribuyentes son 33,333... y la deducción
  # se redondea una sola vez al céntimo: 33,33, no 33,34.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_disease_family_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Four_Members_Three_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Four_Members_Three_Taxpayers:
  # Art. 22 quater.3: 400,00 euros entre tres contribuyentes son 133,333... y la deducción se
  # redondea una sola vez al céntimo: 133,33.
  definition result.celiac_family_members_count equals 4
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_disease_family_deduction = $133.33
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Zero_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Zero_Taxpayers:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una precondición (entero >= 1) y
  # el módulo la blinda con `Integer.max of (…, 1)`, de modo que el valor fuera de contrato 0 no
  # divide por cero y devuelve la deducción entera de una persona.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_disease_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN11_Art22quater_Zero_Taxpayers_Two_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Art22quater_Zero_Taxpayers_Two_Members:
  # Clase `zero_divisor`: con dos personas y el divisor fuera de contrato en 0, la deducción es la
  # entera de las dos personas, 200,00, sin división por cero.
  definition result.celiac_family_members_count equals 2
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_disease_family_deduction = $200.00
```
