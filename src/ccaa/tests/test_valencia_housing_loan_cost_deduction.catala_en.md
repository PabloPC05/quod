> Using Valencia_housing_loan_cost_deduction

# Tests de frontera — W2-CV-15. Deducción por el incremento de los costes de financiación ajena de la vivienda habitual (art. 4.Uno.u de la Ley 13/1997)

La deducción es el 50 % de la diferencia positiva entre los intereses satisfechos en el período y
los del año anterior, con el límite de 100 euros minorado por el coeficiente del art. 4.Cinco:
`min(50 % × diferencia; 100 × coeficiente)` (ADR 005 §12). Los casos están calculados a mano desde
el texto del artículo y fijan al céntimo el resultado de un solo redondeo (ADR 003 §3.d.1).

Los dos umbrales del backlog se prueban en sus fronteras. El **50 %** se contrasta por el lado del
límite de 100 euros, que es donde la tasa deja de mandar: diferencias de 199,98, 200 y 200,02 euros
dan 99,99, 100 y 100 euros, de modo que en el punto exacto y por encima la salida queda en el tope.
El umbral de **360 días** del párrafo segundo se prueba con 359, 360 y 361 días: el cociente
literal `días ÷ 360` hace que 359 días prorrateen por debajo del importe satisfecho y que 360 y 361
días lleguen al tope de «los efectivamente satisfechos en este ejercicio» (ADR 005 §16).

La clase `negative_money` se cubre con un período negativo —una deducción en cuota nunca es
negativa, ADR 003 §4.1— y con un año anterior negativo, que eleva la diferencia. La clase
`boundary_dates` se cubre con el préstamo concedido el |2024-02-29| (año bisiesto): del 1 de marzo
al 31 de diciembre de 2024 hay 306 días, que es el entero que entrega el llamador; el cómputo de
fechas es suyo y aquí solo se comprueba el prorrateo con ese número de días.

## 1. Requisitos del presupuesto (art. 4.Uno.u y art. 4.Cuatro)

```catala
#[test]
declaration scope Test_W2CV15_Coder_Deduccion_Estatal_Aplicada:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Deduccion_Estatal_Aplicada:
  # «siempre que no hubieran aplicado la deducción estatal por inversión en vivienda habitual»:
  # con la deducción estatal aplicada no hay deducción autonómica aunque la diferencia sea
  # positiva.
  definition result.interest_paid_in_period equals $500.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals true
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Limite_Renta_No_Cumplido:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Limite_Renta_No_Cumplido:
  # «La suma de la base liquidable general y de la base liquidable del ahorro ... no deberá ser
  # superior a los límites establecidos en el párrafo primero del apartado cuatro»: sin cumplir
  # el requisito de renta la deducción es $0.
  definition result.interest_paid_in_period equals $500.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0
```

## 2. Diferencia positiva (art. 4.Uno.u, párrafo primero)

```catala
#[test]
declaration scope Test_W2CV15_Coder_Diferencia_Negativa:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Diferencia_Negativa:
  # La ley solo deduce «la diferencia positiva»: si los intereses del año anterior superan a los
  # del período, no hay deducción.
  definition result.interest_paid_in_period equals $100.00
  definition result.interest_paid_in_previous_year equals $150.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Diferencia_Cero:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Diferencia_Cero:
  # Diferencia nula: el 50 % de cero es cero, sin deducción.
  definition result.interest_paid_in_period equals $100.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Diferencia_Un_Centimo:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Diferencia_Un_Centimo:
  # El 50 % de una diferencia de 0,02 euros es 0,01 euros: la deducción más pequeña posible
  # conserva el céntimo sin redondear a cero.
  definition result.interest_paid_in_period equals $100.02
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.01
```

## 3. Frontera del 50 % contra el límite de 100 euros

```catala
#[test]
declaration scope Test_W2CV15_Coder_Limite_Menos_Un_Centimo:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Limite_Menos_Un_Centimo:
  # Diferencia de 199,98 euros: el 50 % es 99,99 y todavía manda la tasa, no el límite.
  definition result.interest_paid_in_period equals $299.98
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Limite_Exacto:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Limite_Exacto:
  # Diferencia de 200 euros: el 50 % es exactamente el límite de 100 euros.
  definition result.interest_paid_in_period equals $300.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Limite_Mas_Un_Centimo:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Limite_Mas_Un_Centimo:
  # Diferencia de 200,02 euros: el 50 % sería 100,01, pero «con el límite de 100 euros» la
  # deducción se queda en 100.
  definition result.interest_paid_in_period equals $300.02
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

## 4. El coeficiente del art. 4.Cinco minora el límite

```catala
#[test]
declaration scope Test_W2CV15_Coder_Coeficiente_Medio:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Coeficiente_Medio:
  # Coeficiente 0,5: el límite pasa a 50 euros. El 50 % de 200 euros es 100, pero el tope
  # minorado —no el resultado— lo recorta a 50. Con `min(50 % × diferencia; 100) × coeficiente`
  # saldrían 50 también aquí, así que el caso siguiente discrimina el orden.
  definition result.interest_paid_in_period equals $300.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.housing_loan_cost_increase_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Coeficiente_Bajo:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Coeficiente_Bajo:
  # Coeficiente 0,25: límite de 25 euros. El 50 % de una diferencia de 100 euros es 50; el tope
  # minorado manda y da 25. El caso discrimina el orden del art. 4.Cinco: `min(50; 100 × 0,25)`
  # da 25, mientras que multiplicar el resultado ya topado daría `min(50; 100) × 0,25` = 12,50
  # (ADR 005 §12).
  definition result.interest_paid_in_period equals $200.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.25
  assertion result.housing_loan_cost_increase_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Coeficiente_Cero:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Coeficiente_Cero:
  # Coeficiente nulo: el límite de 100 euros minorado es cero y la deducción se anula aunque la
  # diferencia sea positiva.
  definition result.interest_paid_in_period equals $300.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.housing_loan_cost_increase_deduction = $0
```

## 5. Prorrateo del préstamo constituido el año anterior (frontera de 360 días)

```catala
#[test]
declaration scope Test_W2CV15_Coder_Prorrateo_359_Dias:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Prorrateo_359_Dias:
  # Préstamo del año anterior con 359 días: el importe del período se prorratea por 359/360. Con
  # 720 euros satisfechos quedan 718; menos los 700 del año anterior, la diferencia es 18 y el
  # 50 % son 9 euros.
  definition result.interest_paid_in_period equals $720.00
  definition result.interest_paid_in_previous_year equals $700.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 359
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $9.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Prorrateo_360_Dias:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Prorrateo_360_Dias:
  # Con 360 días el cociente es la unidad: el importe del período no se recorta y la diferencia de
  # 20 euros da 10 de deducción.
  definition result.interest_paid_in_period equals $720.00
  definition result.interest_paid_in_previous_year equals $700.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 360
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Prorrateo_361_Dias_Tope:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Prorrateo_361_Dias_Tope:
  # Con 361 días el cociente supera la unidad —720 × 361/360 = 722—, pero «sin que pueda resultar
  # de este cálculo un importe superior a los efectivamente satisfechos en este ejercicio»: el
  # importe se topa en los 720 satisfechos y la deducción sigue siendo 10 euros.
  definition result.interest_paid_in_period equals $720.00
  definition result.interest_paid_in_previous_year equals $700.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 361
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Prorrateo_Bisiesto:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Prorrateo_Bisiesto:
  # Préstamo concedido el |2024-02-29|: del 1 de marzo al 31 de diciembre de 2024, ambos inclusive,
  # hay 306 días. El importe del período es 720 × 306/360 = 612; menos 500 del año anterior, la
  # diferencia de 112 euros da 56 de deducción.
  definition result.interest_paid_in_period equals $720.00
  definition result.interest_paid_in_previous_year equals $500.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 306
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $56.00
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Prorrateo_Importes_Negativos:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Prorrateo_Importes_Negativos:
  # Un período negativo está fuera de dominio y una deducción en cuota nunca resta (ADR 003 §4.1):
  # la diferencia es negativa y la salida se acota en $0.
  definition result.interest_paid_in_period equals -$500.00
  definition result.interest_paid_in_previous_year equals $0.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV15_Coder_Anio_Anterior_Negativo:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction

scope Test_W2CV15_Coder_Anio_Anterior_Negativo:
  # Un interés negativo del año anterior eleva la diferencia: 100 − (−50) = 150, el 50 % son 75
  # y el límite de 100 no lo recorta.
  definition result.interest_paid_in_period equals $100.00
  definition result.interest_paid_in_previous_year equals -$50.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $75.00
```
