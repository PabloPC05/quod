> Using Valencia_housing_loan_cost_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CV-15 Deducción por el incremento de los costes de financiación ajena de la vivienda habitual (art. 4.Uno.u)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §2,
fila 4, y §5.2). Si un caso falla, el hallazgo es que la implementación (o la especificación congelada)
no reproduce el BOE, y se escala con el cierre JSON sin tocar la cifra del caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado uno, letra u)** (líneas 580-588).
La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, huella
`88f3936bb6107e837bd58c5909d112165cba69595266504c4beeebf2ac66bb27`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en paralelo
al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no es criterio
de entrega. El cruce de estos escenarios contra la implementación lo hace la auditoría *streaming* al
juntar las dos ramas.

## 0. Texto de partida (cita literal, líneas 580-588)

```text
u) Deducción por el incremento de los costes de la financiación ajena en la inversión de la vivienda habitual.

Los contribuyentes que satisfagan sumas en concepto de intereses derivados de un préstamo constituido para la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, o para la adecuación de esta por razón de discapacidad, podrán deducirse el 50 % de la diferencia positiva entre las cantidades abonadas durante el periodo impositivo y las satisfechas durante el año anterior, siempre que no hubieran aplicado la deducción estatal por inversión en vivienda habitual, con el límite de 100 euros.

En el supuesto de que el préstamo hubiera sido constituido durante el año natural anterior al periodo impositivo, los intereses satisfechos durante ese año se restarán del resultado de prorratear el importe de los intereses satisfechos durante el periodo impositivo por el cociente derivado de dividir entre 360 el número de días transcurridos desde el día siguiente a la fecha de la concesión del préstamo y el último día de año de concesión, sin que pueda resultar de este cálculo un importe superior a los efectivamente satisfechos en este ejercicio.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

A los efectos de la presente deducción, se estará a los conceptos de vivienda habitual y de adquisición, rehabilitación y adecuación por razón de discapacidad de la vivienda habitual recogidos en la normativa estatal reguladora del impuesto.
```

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 4.Uno.u) párr. 1.º | «las cantidades abonadas durante el periodo impositivo» | `interest_paid_in_period` | intereses satisfechos por el contribuyente en el período, en `money` |
| 4.Uno.u) párr. 1.º | «las satisfechas durante el año anterior» | `interest_paid_in_previous_year` | intereses del año anterior, en `money` (en el supuesto del párrafo 2.º, los del año de la concesión) |
| 4.Uno.u) párr. 1.º | «siempre que no hubieran aplicado la deducción estatal por inversión en vivienda habitual» | `state_home_investment_deduction_applied` | hecho del llamador; se modelo como `exception`, no como condición negativa (AGENTS.md §1.2) |
| 4.Uno.u) párr. 2.º | «En el supuesto de que el préstamo hubiera sido constituido durante el año natural anterior» | `loan_constituted_in_previous_year` | booleano; selecciona la rama del prorrateo |
| 4.Uno.u) párr. 2.º | «dividir entre 360 el número de días transcurridos desde el día siguiente a la fecha de la concesión […] y el último día de año de concesión» | `days_from_concession_to_year_end` | días ya contados por el llamador (excluido el día de la concesión), en `integer` |
| 4.Uno.u) párr. 3.º → 4.Cuatro | «no deberá ser superior a los límites» | `general_income_limit_met` | hecho del llamador, resuelto en W2-CV-03 |
| 4.Cinco → 4.Uno.u) | «los importes y límites de deducción serán los siguientes» | `deduction_amount_coefficient` | coeficiente en `[0, 1]`, resuelto en W2-CV-03 |
| — (salida) | — | `housing_loan_cost_increase_deduction` | deducción en cuota, en `money`, nunca negativa |

Los requisitos de hecho que el texto no convierte en campo —que el préstamo se constituyera para la
adquisición, rehabilitación o adecuación de la vivienda habitual, la residencia habitual y los
conceptos remitidos a la normativa estatal por el párrafo 4.º— son contrato del llamador y no se
prueban aquí (ADR 003 §4.2).

## 2. Fórmula que se contrasta, con el cálculo a la vista

Escrita como la describe el texto, sin mirar la implementación:

```text
base_periodo   = si loan_constituted_in_previous_year
                 entonces min( interest_paid_in_period × días ÷ 360 ; interest_paid_in_period )
                 si no   interest_paid_in_period
diferencia     = max( base_periodo − interest_paid_in_previous_year ; 0 )        ← «diferencia positiva»
deducción      = min( 0,5 × diferencia ; 100 × deduction_amount_coefficient )     ← todo en decimal
resultado      = $0.00 si state_home_investment_deduction_applied
                 $0.00 si no general_income_limit_met
                 deducción (un solo redondeo a céntimos, mitad al alza) en otro caso
```

Las cinco decisiones que este fichero discrimina y que no son obvias al leer el precepto:

1. **El 50 % se aplica a la diferencia y el límite se compara después**, no al revés
   (`min(0,5 × d; 100)`, no `0,5 × min(d; 100)`). Con `d = 150,00` y coeficiente 1 la primera da
   `$75.00` y la segunda `$50.00`: lo fija `Half_Ratio_Below_Limit`.
2. **El coeficiente del art. 4.Cinco minora el límite de 100 euros, no el resultado** (ADR 005 §12).
   Con `d = 150,00` y coeficiente 0,5 vale `min(75, 50) = $50.00`, no `min(75, 100) × 0,5 = $37.50`:
   lo fija `Coefficient_Half_Caps_Limit_To_50`.
3. **El cociente del párrafo 2.º divide entre 360, no entre los días del año**, y el prorrateo se
   aplica a los intereses del período, no a los del año anterior. Con 359 días el resultado no es
   proporcional a 365 (`Prorate_359_Days_Just_Below`).
4. **El prorrateo no puede exceder los intereses efectivamente satisfechos en el ejercicio** («sin que
   pueda resultar de este cálculo un importe superior a los efectivamente satisfechos en este
   ejercicio»): el tope es el interés del **período**, y por eso con 361 o 365 días la base no crece
   (`Prorate_361_Days_Cap_At_Period_Interest` y `Prorate_Cap_Binds_Below_Limit`).
5. **La diferencia se acota en cero antes de aplicar el 50 %**, y la deducción es una minoración en
   cuota: nunca es negativa (ADR 003 §4.1). Un año anterior mayor que el período da `$0.00`
   (`Negative_Difference`).

## 3. Fronteras de los umbrales del ticket

Umbrales declarados en el backlog: **50 %**, **360 días** y el importe fijo del límite, **`$100.00`**
(ADR 003 §1.2: en un límite con importe, el punto exacto pertenece al límite, es decir, se alcanza).

| Umbral | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| `$100.00` (límite, coeficiente 1) | d = 199,98 → `$99.99` | d = 200,00 → `$100.00` | d = 200,02 → `$100.00` (topado) | `Limit_Just_Below_100`, `Limit_At_100`, `Limit_Just_Above_100` |
| `$100.00` (límite, coeficiente 0,5 → 50,00) | d = 99,98 → `$49.99` | d = 100,00 → `$50.00` | d = 100,02 → `$50.00` (topado) | `Coefficient_Half_Just_Below`, `Coefficient_Half_At_Cap`, `Coefficient_Half_Just_Above` |
| 50 % (tipo) | 0,5 × 0,01 = 0,005 → `$0.01` (mitad al alza, ADR 003 §3.d) | 0,5 × 200,00 = 100,00 = límite → `$100.00` | — (el tipo no tiene lado superior propio) | `Minimum_Positive_Difference_Cent`, `Limit_At_100` |
| 360 días | 359 días → `$98.33` | 360 días → `$100.00` | 361 días → `$100.00` (tope del prorrateo) | `Prorate_359_Days_Just_Below`, `Prorate_360_Days_No_Change`, `Prorate_361_Days_Cap_At_Period_Interest` |

**El suelo `$0`** se prueba en `$0` (diferencia exactamente nula, `Zero_Difference`) y en `$0.01`
(`Minimum_Positive_Difference_Cent`, la deducción positiva más pequeña posible: 0,5 × 0,01 = 0,005 →
`$0.01` al céntimo más próximo mitad al alza).

**La frontera de los días se prueba en días enteros, no en céntimos**: `days_from_concession_to_year_end`
es `integer` y el divisor es el 360 literal del precepto, así que los tres puntos son 359, 360 y 361.
Los casos con 361 y 365 días necesitan una concesión en un año bisiesto y en la primera semana de enero,
y por eso llevan la fecha de la concesión anotada en el bloque `catala`.

## 4. Clases de entrada obligatorias (`edge_classes_strict: true`)

### 4.1 `negative_money`

Un interés negativo no existe en el texto —«sumas en concepto de intereses» satisfechas—, pero la regla
de las deducciones en cuota exige suelo `$0` (ADR 003 §4.1). Se prueba con los importes negativos
literales `-$1,000.00` en las dos entradas de dinero, solos y en la combinación que no puede producir
una deducción negativa:

| Caso | Entrada negativa | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `Negative_Period_Interest_Floor` | `interest_paid_in_period = -$1,000.00`, año anterior `$0.00` | diferencia −1.000,00 → acotada en 0 | $0.00 |
| `Negative_Previous_Interest_Robust` | `interest_paid_in_previous_year = -$1,000.00`, período `$1,000.00` | diferencia 2.000,00 → 50 % = 1.000,00 → topada en 100,00 | $100.00 |

`Negative_Previous_Interest_Robust` da el mismo resultado con el signo literal y con el año anterior
acotado en `$0`, de modo que el caso informa del suelo de la deducción y no de una decisión de
modelado discutible.

### 4.2 `boundary_dates`

El contrato congelado **no tiene entradas de tipo `date`**: el llamador entrega los días ya contados
(`days_from_concession_to_year_end`). La clase se acredita con las fechas que deciden ese entero,
anotadas en el bloque `catala` de cada caso del prorrateo:

- concesión el **31 de diciembre** de un año (`|2025-12-31|`, fin de mes): el día siguiente ya cae en
  el año del período, de modo que los días del párrafo 2.º son **0** → base 0 → `$0.00`
  (`Prorate_Zero_Days_Dec_31_Concession`);
- concesión el **29 de febrero** de un año bisiesto (`|2024-02-29|`): del 1 de marzo al 31 de
  diciembre hay **306** días (`Prorate_306_Days_Feb_29_Concession`);
- concesión el **5 de enero** de un año bisiesto (`|2024-01-05|`): del 6 de enero al 31 de diciembre
  hay **361** días, que es el `u + 1` del umbral (`Prorate_361_Days_Cap_At_Period_Interest`);
- concesión el **1 de enero** de un año bisiesto (`|2024-01-01|`): del 2 de enero al 31 de diciembre
  hay **365** días, el máximo posible del cómputo (`Prorate_Cap_Binds_Below_Limit`).

### 4.3 Divisor a cero

El único divisor del cálculo es el **360** del precepto, que es una constante del texto y no una
entrada: no hay `zero_divisor` entre los umbrales declarados. Se añade, aun así, la evidencia del
extremo inferior del cómputo con `days_from_concession_to_year_end = 0` (el campo contiene `day`, el
divisor blindado), que en el texto equivale a una concesión el último día del año
(`Prorate_Zero_Days_Dec_31_Concession`), y el coeficiente en `0` (`Coefficient_Zero_Null_Deduction`),
que anula el límite y no el resultado.

### 4.4 Sin listas ni escala

El contrato congelado no declara ninguna lista (ni `[]` ni `[ … ]`) y el ticket no contiene escala
autonómica alguna, así que `empty_and_singleton_list` no aplica y no hay tramos de escala que probar en
sus límites. Se anota en el cierre del ticket.

## 5. Escenarios

Todas las entradas del `scope` se fijan en cada caso, aunque repitan el valor por defecto, para que el
escenario sea legible sin mirar el anterior. Los siete campos son `interest_paid_in_period`,
`interest_paid_in_previous_year`, `state_home_investment_deduction_applied`,
`loan_constituted_in_previous_year`, `days_from_concession_to_year_end`, `general_income_limit_met` y
`deduction_amount_coefficient`.

### 5.A El 50 % de la diferencia y el límite de `$100.00` (párrafo 1.º)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Half_Ratio_Below_Limit:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Half_Ratio_Below_Limit:
  # Diferencia positiva: 1.000,00 − 850,00 = 150,00. El 50 % es 75,00 y el límite de 100,00 no ata.
  # Discrimina el orden de las operaciones: min(50 % × 150,00 ; 100,00) = 75,00, no 50,00.
  definition result.interest_paid_in_period equals $1,000.00
  definition result.interest_paid_in_previous_year equals $850.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Limit_Just_Below_100:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Limit_Just_Below_100:
  # u − 0,01 del límite: diferencia 1.199,98 − 1.000,00 = 199,98; 50 % = 99,99 < 100,00 → $99.99.
  definition result.interest_paid_in_period equals $1,199.98
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Limit_At_100:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Limit_At_100:
  # El umbral exacto: diferencia 1.200,00 − 1.000,00 = 200,00 y 50 % = 100,00 = «el límite de 100
  # euros». En un límite con importe el punto exacto se alcanza (ADR 003 §1.2) → $100.00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Limit_Just_Above_100:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Limit_Just_Above_100:
  # u + 0,01: diferencia 1.200,02 − 1.000,00 = 200,02; 50 % = 100,01, que el límite recorta a 100,00.
  definition result.interest_paid_in_period equals $1,200.02
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Zero_Difference:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Zero_Difference:
  # Suelo $0 en su punto exacto: los dos años coinciden (1.000,00 = 1.000,00), la «diferencia
  # positiva» es 0,00 y el 50 % de cero es cero.
  definition result.interest_paid_in_period equals $1,000.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Negative_Difference:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Negative_Difference:
  # «diferencia positiva»: si el año anterior supera al período (1.200,00 > 1.000,00) no hay
  # diferencia positiva y no hay deducción. La deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition result.interest_paid_in_period equals $1,000.00
  definition result.interest_paid_in_previous_year equals $1,200.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Minimum_Positive_Difference_Cent:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Minimum_Positive_Difference_Cent:
  # Suelo $0 en $0.01: diferencia 1.000,01 − 1.000,00 = 0,01; 50 % = 0,005 → al céntimo más
  # próximo mitad al alza (ADR 003 §3.d) → $0.01. Un solo redondeo, al final de la cadena.
  definition result.interest_paid_in_period equals $1,000.01
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Zero_Interest_Both_Years:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Zero_Interest_Both_Years:
  # Los dos años a $0.00: no hay intereses que comparar y la deducción es $0.00.
  definition result.interest_paid_in_period equals $0.00
  definition result.interest_paid_in_previous_year equals $0.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

### 5.B Importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Negative_Period_Interest_Floor:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Negative_Period_Interest_Floor:
  # Importe negativo literal: intereses del período -$1,000.00 frente a un año anterior $0.00. La
  # diferencia positiva es 0 y la deducción se queda en $0.00, nunca negativa (ADR 003 §4.1).
  definition result.interest_paid_in_period equals -$1,000.00
  definition result.interest_paid_in_previous_year equals $0.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Negative_Previous_Interest_Robust:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Negative_Previous_Interest_Robust:
  # Importe negativo literal en el año anterior: -$1,000.00. Con el signo literal la diferencia es
  # 1.000,00 − (−1.000,00) = 2.000,00 → 50 % = 1.000,00 → topada en 100,00 → $100.00; acotando el
  # año anterior en $0 el resultado es el mismo, así que el caso informa del suelo, no de una decisión.
  definition result.interest_paid_in_period equals $1,000.00
  definition result.interest_paid_in_previous_year equals -$1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

### 5.C El coeficiente del art. 4.Cinco minora el límite (ADR 005 §12)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_Caps_Limit_To_50:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_Caps_Limit_To_50:
  # Coeficiente 0,5: el límite es 100 × 0,5 = 50,00. Diferencia 1.000,00 − 850,00 = 150,00 y su
  # 50 % = 75,00 → min(75,00 ; 50,00) = 50,00. La lectura contraria, min(75 ; 100) × 0,5, daría 37,50.
  definition result.interest_paid_in_period equals $1,000.00
  definition result.interest_paid_in_previous_year equals $850.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.housing_loan_cost_increase_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Coefficient_One_Keeps_100:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Coefficient_One_Keeps_100:
  # Extremo superior del coeficiente: 1,0 → el límite sigue siendo 100,00 y la deducción, 75,00.
  definition result.interest_paid_in_period equals $1,000.00
  definition result.interest_paid_in_previous_year equals $850.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Coefficient_Zero_Null_Deduction:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Coefficient_Zero_Null_Deduction:
  # Extremo inferior del coeficiente: 0 → límite 100 × 0 = 0,00 y la deducción es $0.00 aunque el
  # 50 % de la diferencia sea 1.000,00.
  definition result.interest_paid_in_period equals $2,000.00
  definition result.interest_paid_in_previous_year equals $0.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_Just_Below:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_Just_Below:
  # u − 0,01 del límite minorado: con coeficiente 0,5 el tope es 50,00. Diferencia
  # 1.099,98 − 1.000,00 = 99,98 y su 50 % = 49,99 < 50,00 → $49.99.
  definition result.interest_paid_in_period equals $1,099.98
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.housing_loan_cost_increase_deduction = $49.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_At_Cap:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_At_Cap:
  # u del límite minorado: diferencia 1.100,00 − 1.000,00 = 100,00 y su 50 % = 50,00, exactamente el
  # tope 100 × 0,5 → $50.00.
  definition result.interest_paid_in_period equals $1,100.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.housing_loan_cost_increase_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_Just_Above:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Coefficient_Half_Just_Above:
  # u + 0,01 del límite minorado: diferencia 1.100,02 − 1.000,00 = 100,02 y su 50 % = 50,01, que el
  # tope de 50,00 recorta → $50.00.
  definition result.interest_paid_in_period equals $1,100.02
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.housing_loan_cost_increase_deduction = $50.00
```

### 5.D El prorrateo del párrafo 2.º (préstamo constituido el año anterior)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_359_Days_Just_Below:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_359_Days_Just_Below:
  # u − 1 día del umbral «360 días». Prorrateo: 1.200,00 × 359 ÷ 360 = 1.196,666666…; la diferencia
  # con los 1.000,00 del año de la concesión es 196,666666…, su 50 % = 98,333333… → $98.33.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 359
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $98.33
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_360_Days_No_Change:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_360_Days_No_Change:
  # u del umbral: con 360 días el cociente es exactamente 1 y el prorrateo no altera el importe del
  # período (1.200,00). Diferencia 200,00, 50 % = 100,00 = límite → $100.00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 360
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_361_Days_Cap_At_Period_Interest:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_361_Days_Cap_At_Period_Interest:
  # u + 1 día del umbral. Préstamo concedido el |2024-01-05| (año bisiesto): del 6 de enero al 31 de
  # diciembre de 2024 transcurren 361 días; 1.200,00 × 361 ÷ 360 = 1.203,333333…, que el precepto
  # recorta a «los efectivamente satisfechos en este ejercicio» = 1.200,00. Diferencia frente a los
  # 1.000,00 del año de la concesión = 200,00 → 50 % = 100,00 → $100.00. Sin el tope del prorrateo
  # el 50 % sería 101,66 y también quedaría en 100,00; el caso que discrimina el tope es el siguiente.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 361
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_Cap_Binds_Below_Limit:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_Cap_Binds_Below_Limit:
  # El caso que discrimina el tope del prorrateo, con cifras que no llegan al límite de 100,00.
  # Préstamo concedido el |2024-01-01| (bisiesto): del 2 de enero al 31 de diciembre de 2024 hay 365
  # días. Prorrateo sin tope: 100,00 × 365 ÷ 360 = 101,388888…; con el tope del período, 100,00.
  #   · tope en el período (lectura literal): 100,00 − 50,00 = 50,00 → 50 % = 25,00 → $25.00
  #   · sin tope: 101,388888… − 50,00 = 51,388888… → 50 % = 25,694444… → $25.69
  #   · tope en el año de la concesión: 50,00 − 50,00 = 0,00 → $0.00
  definition result.interest_paid_in_period equals $100.00
  definition result.interest_paid_in_previous_year equals $50.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 365
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_306_Days_Feb_29_Concession:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_306_Days_Feb_29_Concession:
  # Préstamo concedido el |2024-02-29| (29 de febrero bisiesto): del 1 de marzo al 31 de diciembre de
  # 2024 hay 306 días. Prorrateo: 1.200,00 × 306 ÷ 360 = 1.020,00. Diferencia frente a los 1.000,00
  # del año de la concesión = 20,00 y su 50 % = 10,00 → $10.00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 306
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $10.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_Zero_Days_Dec_31_Concession:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_Zero_Days_Dec_31_Concession:
  # Préstamo concedido el |2025-12-31| (fin de mes y último día del año de la concesión): el día
  # siguiente a la concesión ya cae fuera del «año de concesión», de modo que los días del cómputo
  # son 0. Prorrateo 1.200,00 × 0 ÷ 360 = 0,00 < 1.000,00 → diferencia positiva nula → $0.00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_30_Days_Negative_Difference:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_30_Days_Negative_Difference:
  # Concesión el 1 de diciembre: 30 días hasta el 31 del mismo año. Prorrateo: 1.200,00 × 30 ÷ 360 =
  # 100,00, que es inferior a los 1.000,00 del año de la concesión: la diferencia es negativa y la
  # deducción, $0.00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 30
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Prorate_Ignored_When_Not_Constituted:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Prorate_Ignored_When_Not_Constituted:
  # El párrafo 2.º solo rige «en el supuesto de que el préstamo hubiera sido constituido durante el
  # año natural anterior». Con el préstamo anterior a ese año, los días son irrelevantes: base
  # 110,00, diferencia 10,00 y 50 % = 5,00 → $5.00. Si el prorrateo se aplicara igualmente con 359
  # días daría 110,00 × 359 ÷ 360 = 109,694444… → diferencia 9,694444… → $4.85.
  definition result.interest_paid_in_period equals $110.00
  definition result.interest_paid_in_previous_year equals $100.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 359
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $5.00
```

### 5.E Cadena de excepciones: la deducción estatal aplicada y el límite de renta

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_State_Deduction_Applied_Null:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_State_Deduction_Applied_Null:
  # «siempre que no hubieran aplicado la deducción estatal por inversión en vivienda habitual»: con
  # la deducción estatal aplicada no hay derecho, aunque la diferencia sea de 200,00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals true
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Income_Limit_Not_Met_Null:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Income_Limit_Not_Met_Null:
  # Párrafo 3.º y art. 4.Cuatro: si la suma de bases liquidables supera los límites, no hay
  # deducción aunque el resto de requisitos se cumplan.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_Both_Exceptions_Chain_No_Conflict:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_Both_Exceptions_Chain_No_Conflict:
  # Las dos exclusiones concurren a la vez. Encadenadas con `label`/`exception` (AGENTS.md §1.2 y
  # ADR 003 §4.3) el módulo no levanta `ConflictError`; el resultado es $0.00 con cualquiera de las
  # dos, y este caso es el que detecta las excepciones hermanas.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals true
  definition result.loan_constituted_in_previous_year equals true
  definition result.days_from_concession_to_year_end equals 360
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV15_All_Requirements_Met:
  output result scope Valencia_housing_loan_cost_deduction.ValenciaHousingLoanCostDeduction
scope Test_Oracle_Valencia_W2CV15_All_Requirements_Met:
  # Caso de control con todos los requisitos cumplidos y coeficiente 1: diferencia
  # 1.200,00 − 1.000,00 = 200,00, 50 % = 100,00 = límite → $100.00.
  definition result.interest_paid_in_period equals $1,200.00
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.state_home_investment_deduction_applied equals false
  definition result.loan_constituted_in_previous_year equals false
  definition result.days_from_concession_to_year_end equals 0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.housing_loan_cost_increase_deduction = $100.00
```

## 6. Qué NO se asevera aquí, y por qué

- **El empate de medio céntimo se asevera una sola vez**, en su forma más simple
  (`Minimum_Positive_Difference_Cent`, 0,005 → `$0.01`), sin encadenar dos empates: un caso con dos
  redondeos de medio céntimo no discrimina entre un solo redondeo y dos.
- **El coeficiente fuera de `[0, 1]`** no es un supuesto regulado: el art. 4.Cinco lo obtiene de la
  renta y ADR 003 §3.e.2 lo acota a ese intervalo. Es precondición del llamador (ADR 003 §4.4) y su
  recorte no cambia ningún resultado dentro del dominio: con coeficiente 1,00001 el tope sería
  100,001 y el resultado seguiría siendo `$100.00`.
- **Un interés negativo no es un dato de dominio** («sumas en concepto de intereses» satisfechas): los
  dos casos de §5.B solo acreditan que la salida no es negativa y que no aparece un error.
- **Los días de cómputo los da el llamador.** El módulo no recibe fechas ni reconstruye el cómputo del
  párrafo 2.º: si los días fueran erróneos, el fallo es de la llamada y no del módulo (ADR 003 §4.4).
  Por eso `boundary_dates` se acredita con las fechas de la concesión anotadas en cada caso.
- **La escala autonómica y las listas** no forman parte de este contrato: no hay tramos ni listas que
  probar en este ticket.
