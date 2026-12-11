> Using Catalonia_master_loan_and_multipayer_deductions

# Tests (Oracle) — W2-CT-07 Deducciones sin porcentaje ni base acotada: intereses de préstamos de máster y doctorado y diferencia de cuotas por más de un pagador (arts. 612-5 y 612-10)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado, no
desde la implementación. Fuente única:

1. Cataluña: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
   `af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículos 612-5 (líneas 316–320) y 612-10
   (líneas 380–384). Este ticket no recalcula ninguna magnitud estatal: las dos cuotas íntegras que
   consume el art. 612-10 le llegan ya calculadas del llamador.

Spec congelada por el Planner (huella
`623105c68690d69e2469710ce95ef91557ef8e2fb1ac4c5d3f41fccc299cd76d`).

## 1. Texto fijado y cálculo a mano de cada importe

**Art. 612-5.1** — «Los contribuyentes pueden deducir el importe de los intereses pagados en el
periodo impositivo correspondiente a los préstamos concedidos a través de la Agencia de Gestión de
Ayudas Universitarias e Investigación para la financiación de estudios de máster y de doctorado.»

**Art. 612-5.2** — «Esta deducción queda condicionada a la justificación documental adecuada y
suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad.»

**Art. 612-10.1** — «Los contribuyentes que, como consecuencia de tener más de un pagador de
rendimientos del trabajo, resulten obligados a presentar la declaración del impuesto, de acuerdo con
lo que dispone el artículo 96 de la Ley 35/2006 […] se pueden aplicar una deducción por el importe
que resulte de restar de la cuota íntegra autonómica la cuota íntegra estatal, siempre que la
diferencia sea positiva.»

**Art. 612-10.2** — «Esta deducción no resulta aplicable a los contribuyentes que se hayan acogido o
se puedan acoger al procedimiento especial de retenciones regulado en el artículo 89.A) del
Reglamento del impuesto sobre la renta de las personas físicas aprobado por el Real decreto 439/2007,
de 30 de marzo.»

De ahí salen todas las cuantías del ticket. No hay otro importe legal: **ninguno de los dos scopes
aplica tipo porcentual, escala ni tope propio**, y por eso el único umbral del backlog es `$0`.

| Magnitud | Cálculo a mano desde el BOE | Importe |
| :--- | :--- | ---: |
| Deducción por intereses de máster y doctorado | art. 612-5.1: «el importe de los intereses pagados» = el importe entregado, con suelo `$0` (ADR 003 §4.1) | el propio importe |
| Diferencia de cuotas del art. 612-10.1 | art. 612-10.1: cuota íntegra autonómica − cuota íntegra estatal, «siempre que la diferencia sea positiva» | máx(0; autonómica − estatal) |
| Deducción por más de un pagador | art. 612-10.1 + art. 612-10.2: la anterior, y `$0` si el contribuyente se acoge o se puede acoger al procedimiento especial de retenciones del art. 89.A) RIRPF | la anterior o `$0` |

Convenciones aplicadas, todas de ADR aceptados o del texto legal:

- **Suelo `$0` en las dos deducciones (ADR 003 §4.1).** Una deducción en cuota es una minoración y su
  importe nunca es negativo. En el art. 612-5 el suelo no altera ningún caso del dominio legal (los
  intereses pagados no son negativos); se prueba con importes negativos literales para que la clase
  `negative_money` tenga evidencia. En el art. 612-10 el suelo **es** el texto: «siempre que la
  diferencia sea positiva» excluye el cero y los negativos.
- **Art. 612-5 sin tipo ni tope.** El apartado 1 no fija porcentaje ni límite, así que la deducción es
  el importe íntegro: el caso de 99.999,99 € se espera íntegro y descarta cualquier tope inventado.
  El apartado 2 no añade un importe: es una carga de prueba del llamador.
- **Art. 612-10 compara cuotas íntegras, no bases.** Las dos entradas llegan ya calculadas (cuota
  íntegra autonómica del art. 73 LIRPF y estatal de los arts. 62 a 66 LIRPF); el módulo no
  reimplementa escalas y por eso este fichero no contiene tramos de escala.
- **La exclusión del art. 612-10.2 es del supuesto, no del cálculo** (AGENTS.md §1.2): con
  `special_withholding_procedure_applies` verdadero la deducción es `$0` aunque la diferencia sea
  positiva, también cuando es exactamente cero.
- **Redondeo único (ADR 003 §3.d).** Las dos magnitudes son restas de importes ya redondeados al
  céntimo, así que el resultado no necesita arrastre: todos los valores esperados son exactos al
  céntimo y ninguno depende del redondeo.

## 2. Art. 612-5 — deducción por intereses de préstamos de máster y doctorado

### 2.1 Frontera del umbral declarado `$0`

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Exactly_Zero:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Exactly_Zero:
  # u = $0: «el importe de los intereses pagados» es 0,00 → deducción 0,00. No hay deducción sin
  # intereses pagados.
  definition result.ageur_loan_interest_paid equals $0.00
  assertion result.master_loan_interest_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_One_Cent:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_One_Cent:
  # u + 0,01: un céntimo de intereses → deducción de un céntimo, sin tope ni porcentaje.
  definition result.ageur_loan_interest_paid equals $0.01
  assertion result.master_loan_interest_deduction = $0.01
```

### 2.2 La deducción es el importe íntegro, sin tipo ni tope

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Ten_Cents:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Ten_Cents:
  # Diez céntimos: la deducción reproduce el importe al céntimo.
  definition result.ageur_loan_interest_paid equals $0.10
  assertion result.master_loan_interest_deduction = $0.10
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_One_Euro:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_One_Euro:
  # Un euro de intereses → un euro de deducción: no hay franquicia ni mínimo de intereses.
  definition result.ageur_loan_interest_paid equals $1.00
  assertion result.master_loan_interest_deduction = $1.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_With_Cents:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_With_Cents:
  # Importe con céntimos: 120,50 de intereses → 120,50 de deducción (no se redondea ni se trunca).
  definition result.ageur_loan_interest_paid equals $120.50
  assertion result.master_loan_interest_deduction = $120.50
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Typical_Master_Loan:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Typical_Master_Loan:
  # 1.450,00 de intereses de un préstamo de máster → 1.450,00.
  definition result.ageur_loan_interest_paid equals $1,450.00
  assertion result.master_loan_interest_deduction = $1,450.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Doctorate_Loan:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Doctorate_Loan:
  # El precepto cubre «estudios de máster y de doctorado» con el mismo trato: 3.275,40 → 3.275,40.
  definition result.ageur_loan_interest_paid equals $3,275.40
  assertion result.master_loan_interest_deduction = $3,275.40
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Large_No_Cap:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Large_No_Cap:
  # Sin tope propio: 99.999,99 de intereses no se recortan. Cualquier límite (1.000, 500, 100…)
  # rompería este caso; el texto fijado no contiene ninguno.
  definition result.ageur_loan_interest_paid equals $99,999.99
  assertion result.master_loan_interest_deduction = $99,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Just_Below_Thousand:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Just_Below_Thousand:
  # 999,99 (u − 0,01 del falso umbral de 1.000 si alguien lo importara del art. 612-11): se espera
  # íntegro, 999,99, porque el 612-5 no lo tiene.
  definition result.ageur_loan_interest_paid equals $999.99
  assertion result.master_loan_interest_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Interest_Just_Above_Thousand:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Interest_Just_Above_Thousand:
  # 1.000,01: tampoco hay recorte al pasar de mil euros → 1.000,01.
  definition result.ageur_loan_interest_paid equals $1,000.01
  assertion result.master_loan_interest_deduction = $1,000.01
```

## 3. Art. 612-10 — deducción por más de un pagador

Deducción = máx(0; cuota íntegra autonómica − cuota íntegra estatal), anulada por el art. 612-10.2.

### 3.1 Frontera del umbral declarado `$0`: la diferencia positiva

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Both_Quotas_Zero:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Both_Quotas_Zero:
  # u = $0: 0,00 − 0,00 = 0,00, que no es «positiva» → 0,00. Sin procedimiento especial.
  definition result.regional_gross_tax equals $0.00
  definition result.state_gross_tax equals $0.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Difference_One_Cent:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Difference_One_Cent:
  # u + 0,01: 0,01 − 0,00 = 0,01, positiva → 0,01.
  definition result.regional_gross_tax equals $0.01
  definition result.state_gross_tax equals $0.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Difference_Minus_One_Cent:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Difference_Minus_One_Cent:
  # u − 0,01: 0,00 − 0,01 = −0,01, no positiva → 0,00.
  definition result.regional_gross_tax equals $0.00
  definition result.state_gross_tax equals $0.01
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Quotas_Equal:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Quotas_Equal:
  # «siempre que la diferencia sea positiva» excluye el cero: 1.000,00 − 1.000,00 = 0,00 → 0,00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_gross_tax equals $1,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Regional_One_Cent_Higher:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Regional_One_Cent_Higher:
  # 1.000,01 − 1.000,00 = 0,01, positiva → 0,01.
  definition result.regional_gross_tax equals $1,000.01
  definition result.state_gross_tax equals $1,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_State_One_Cent_Higher:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_State_One_Cent_Higher:
  # 1.000,00 − 1.000,01 = −0,01 → 0,00: la cuota estatal mayor no genera deducción.
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_gross_tax equals $1,000.01
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_State_Far_Higher:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_State_Far_Higher:
  # 500,00 − 2.500,00 = −2.000,00 → 0,00.
  definition result.regional_gross_tax equals $500.00
  definition result.state_gross_tax equals $2,500.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```

### 3.2 Diferencia positiva de importes reales

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Difference_Two_Thousand_Four_Hundred:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Difference_Two_Thousand_Four_Hundred:
  # 12.345,67 − 9.876,54 = 2.469,13, positiva → 2.469,13. Resta exacta al céntimo, sin arrastre.
  definition result.regional_gross_tax equals $12,345.67
  definition result.state_gross_tax equals $9,876.54
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $2,469.13
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_State_Quota_Zero:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_State_Quota_Zero:
  # Cuota estatal cero: 30.000,00 − 0,00 = 30.000,00 → 30.000,00. No hay tope que recorte.
  definition result.regional_gross_tax equals $30,000.00
  definition result.state_gross_tax equals $0.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $30,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Large_Difference_No_Cap:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Large_Difference_No_Cap:
  # 150.000,00 − 40.000,00 = 110.000,00, positiva → 110.000,00: tampoco hay tope en el 612-10.
  definition result.regional_gross_tax equals $150,000.00
  definition result.state_gross_tax equals $40,000.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $110,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Difference_Ten_Cents:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Difference_Ten_Cents:
  # Diferencia de diez céntimos: 100,10 − 100,00 = 0,10 → 0,10.
  definition result.regional_gross_tax equals $100.10
  definition result.state_gross_tax equals $100.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.10
```

### 3.3 Art. 612-10.2 — exclusión por el procedimiento especial de retenciones del art. 89.A) RIRPF

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Special_Procedure_With_Positive_Difference:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Special_Procedure_With_Positive_Difference:
  # Con diferencia positiva (12.345,67 − 9.876,54 = 2.469,13) pero acogido o pudiendo acogerse al
  # procedimiento especial: art. 612-10.2, «no resulta aplicable» → 0,00.
  definition result.regional_gross_tax equals $12,345.67
  definition result.state_gross_tax equals $9,876.54
  definition result.special_withholding_procedure_applies equals true
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Special_Procedure_With_Zero_Difference:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Special_Procedure_With_Zero_Difference:
  # La exclusión no depende del signo: con las cuotas iguales (0,00) el resultado sigue siendo 0,00.
  definition result.regional_gross_tax equals $3,000.00
  definition result.state_gross_tax equals $3,000.00
  definition result.special_withholding_procedure_applies equals true
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Special_Procedure_False_Large_Difference:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Special_Procedure_False_Large_Difference:
  # Mismo hecho que el caso anterior de exclusión, con el booleano a falso: «no resulta aplicable a
  # los contribuyentes que se hayan acogido o se puedan acoger», así que sin el supuesto la
  # deducción vive: 12.345,67 − 9.876,54 = 2.469,13. Este par fija que la exclusión es la única
  # causa de la anulación.
  definition result.regional_gross_tax equals $12,345.67
  definition result.state_gross_tax equals $9,876.54
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $2,469.13
```

## 4. Clase de entrada `negative_money`: importes negativos literales

El suelo `$0` es de la deducción (ADR 003 §4.1). En el art. 612-10 el suelo además lo ordena el texto
(«siempre que la diferencia sea positiva»); en el art. 612-5 lo pone la convención, porque el texto
no admite intereses negativos y el llamador nunca los entrega.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Negative_Interest_One_Cent:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Negative_Interest_One_Cent:
  # Importe negativo literal mínimo: −0,01 de intereses. Una deducción en cuota no puede ser
  # negativa → 0,00.
  definition result.ageur_loan_interest_paid equals -$0.01
  assertion result.master_loan_interest_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_5_Negative_Interest:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMasterLoanInterestDeduction
scope Test_Oracle_Catalonia_Art612_5_Negative_Interest:
  # Importe negativo literal: −1.234,56 de intereses (un abono o una regularización mal imputada).
  # El suelo lleva la deducción a 0,00, no a −1.234,56.
  definition result.ageur_loan_interest_paid equals -$1,234.56
  assertion result.master_loan_interest_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Negative_Regional_Quota_One_Cent:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Negative_Regional_Quota_One_Cent:
  # Importe negativo literal: −0,01 − 0,00 = −0,01, no positiva → 0,00.
  definition result.regional_gross_tax equals -$0.01
  definition result.state_gross_tax equals $0.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_10_Negative_Regional_Quota:
  output result scope Catalonia_master_loan_and_multipayer_deductions.CataloniaMultiplePayersDeduction
scope Test_Oracle_Catalonia_Art612_10_Negative_Regional_Quota:
  # Cuota íntegra autonómica negativa (−500,00, fuera de la precondición del llamador): la resta
  # −500,00 − 0,00 = −500,00 no es positiva → 0,00.
  definition result.regional_gross_tax equals -$500.00
  definition result.state_gross_tax equals $0.00
  definition result.special_withholding_procedure_applies equals false
  assertion result.multiple_payers_deduction = $0.00
```

## 5. Lo que este fichero no prueba, y por qué

- **Escala autonómica.** Ninguno de los dos scopes recibe una base ni una lista de tramos: el art.
  612-10 recibe las cuotas íntegras ya calculadas (arts. 62 a 66 y 73 LIRPF) y el art. 612-5 un
  importe de intereses. Los tramos y la columna «cuota íntegra» del cuadro autonómico se prueban en
  `test_catalonia_scale_oracle.catala_en.md` (W2-CT-01), no aquí.
- **`zero_divisor`.** No hay cociente en el ticket: ni porcentajes que prorrateen, ni divisiones por
  un número de declarantes o de personas. La clase no aplica y el backlog no la declara.
- **`empty_and_singleton_list`.** Ningún input es lista.
- **`boundary_dates`.** Ni el período impositivo ni el devengo entran por estos scopes: el art. 612-5
  habla del «periodo impositivo» pero no recibe fechas, y el 612-10 no nombra ninguna.
- **La remisión al art. 96 LIRPF** (obligación de declarar) es un hecho acreditado del llamador: el
  módulo no lo recalcula y por eso no hay caso con rentas del trabajo ni con número de pagadores.

## 6. Resumen de los casos y de su valor esperado

| # | Scope | Entradas | Deducción esperada | Cálculo a mano |
| ---: | :--- | :--- | ---: | :--- |
| 1 | 612-5 | intereses 0,00 | 0,00 | u = $0 |
| 2 | 612-5 | intereses 0,01 | 0,01 | u + 0,01 |
| 3 | 612-5 | intereses 0,10 | 0,10 | íntegro |
| 4 | 612-5 | intereses 1,00 | 1,00 | íntegro |
| 5 | 612-5 | intereses 120,50 | 120,50 | íntegro |
| 6 | 612-5 | intereses 1.450,00 | 1.450,00 | íntegro |
| 7 | 612-5 | intereses 3.275,40 | 3.275,40 | íntegro (doctorado) |
| 8 | 612-5 | intereses 99.999,99 | 99.999,99 | sin tope |
| 9 | 612-5 | intereses 999,99 | 999,99 | sin tope de 1.000 |
| 10 | 612-5 | intereses 1.000,01 | 1.000,01 | sin tope de 1.000 |
| 11 | 612-5 | intereses −0,01 | 0,00 | suelo $0 |
| 12 | 612-5 | intereses −1.234,56 | 0,00 | suelo $0 |
| 13 | 612-10 | 0,00 / 0,00 / falso | 0,00 | diferencia nula |
| 14 | 612-10 | 0,01 / 0,00 / falso | 0,01 | +0,01 |
| 15 | 612-10 | 0,00 / 0,01 / falso | 0,00 | −0,01 |
| 16 | 612-10 | 1.000,00 / 1.000,00 / falso | 0,00 | diferencia nula |
| 17 | 612-10 | 1.000,01 / 1.000,00 / falso | 0,01 | +0,01 |
| 18 | 612-10 | 1.000,00 / 1.000,01 / falso | 0,00 | −0,01 |
| 19 | 612-10 | 500,00 / 2.500,00 / falso | 0,00 | −2.000,00 |
| 20 | 612-10 | 12.345,67 / 9.876,54 / falso | 2.469,13 | resta exacta |
| 21 | 612-10 | 100,10 / 100,00 / falso | 0,10 | +0,10 |
| 22 | 612-10 | 30.000,00 / 0,00 / falso | 30.000,00 | sin tope |
| 23 | 612-10 | 150.000,00 / 40.000,00 / falso | 110.000,00 | sin tope |
| 24 | 612-10 | 12.345,67 / 9.876,54 / verdadero | 0,00 | art. 612-10.2 |
| 25 | 612-10 | 3.000,00 / 3.000,00 / verdadero | 0,00 | art. 612-10.2 |
| 26 | 612-10 | 12.345,67 / 9.876,54 / falso | 2.469,13 | pareja del 24 |
| 27 | 612-10 | −0,01 / 0,00 / falso | 0,00 | suelo $0 |
| 28 | 612-10 | −500,00 / 0,00 / falso | 0,00 | suelo $0 |
