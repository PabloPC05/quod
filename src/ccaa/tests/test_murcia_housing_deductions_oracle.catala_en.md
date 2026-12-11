> Using Murcia_housing_deductions

# Tests (Oracle) — W2-MU-02 Deducciones por adquisición de vivienda habitual: jóvenes de hasta 40 años y familias numerosas

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket. Los escenarios no se copian entre sí: cada uno repite su propio cálculo desde el BOE.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), art. 1.Uno (líneas 133-158) y art. 1.Quince
(líneas 481-502). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/murcia.json`, con huella
`fdc3180f9fb7c16201e6a255e58debcf9f08f39b816a3a53fb9358a9e28003f5`.

## 0. Texto de los dos artículos (cita literal)

### 0.1 Art. 1.Uno — `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` líneas 133-158

```text
Uno. Deducción por inversión en vivienda habitual.

1\. De acuerdo con lo dispuesto en el artículo 46.1 c), de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las comunidades autónomas de régimen común y ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción por inversión en vivienda habitual del 5 por 100 sobre la base de deducción, que podrán aplicar los contribuyentes con residencia habitual en la Región de Murcia cuya edad sea igual o inferior a 40 años en el momento del devengo del impuesto y cuya base imponible sea inferior a 40.000 euros, siempre que la base imponible del ahorro no supere los 1.800 euros.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda incluidos los gastos originarios que hayan corrido a cargo del contribuyente, y, en el caso de financiación ajena, la amortización, los intereses y demás gastos derivados de la misma.

3\. Para poder aplicar esta deducción, será requisito indispensable que las cantidades satisfechas en el ejercicio por la adquisición de la vivienda que constituya o vaya a constituir la vivienda habitual, lo sean en viviendas de nueva construcción. A estos efectos se considerará vivienda nueva aquella cuya adquisición represente la primera transmisión de la misma con posterioridad a la declaración de obra nueva, siempre que no hayan transcurrido tres años desde ésta.

4\. Se entenderá por vivienda habitual la vivienda en la que el contribuyente resida por un plazo continuado de tres años. No obstante, se entenderá que la vivienda tuvo aquel carácter cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran circunstancias que necesariamente exijan el cambio de vivienda, tales como separación matrimonial, traslado laboral, obtención de primer empleo, de empleo más ventajoso u otros análogos.

5\. Se considerará rehabilitación de vivienda las obras en la misma que cumplan cualquiera de los siguientes requisitos:

a) Que hayan sido calificadas o declaradas como actuación protegida en materia de rehabilitación de viviendas en los términos previstos en el Real Decreto 2066/2008, de 12 de diciembre, por el que se regula el Plan Estatal de Vivienda y Rehabilitación 2009-2012, o con aquellas normas de ámbito estatal o autonómico que las sustituyan.

b) Los establecidos en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas.

6\. La base máxima de esta deducción vendrá constituida por el importe anual establecido como límite para la deducción de vivienda habitual contemplada en la normativa estatal, minorado en aquellas cantidades que constituyan para el contribuyente base de dicha deducción estatal, sin que en ningún caso la diferencia pueda ser negativa.

En todo caso, el importe de la deducción prevista en el apartado 2 del artículo 1, Uno, del presente Texto Refundido no podrá superar los 300 euros anuales.

7\. Las limitaciones a la deducción cuando se hubiera disfrutado de la deducción por otras viviendas habituales anteriores, cuando la enajenación de una vivienda habitual hubiera generado una ganancia patrimonial exenta por reinversión, así como las especialidades en caso de tributación conjunta, serán las establecidas con carácter general en la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

8\. La presente deducción requerirá que el importe comprobado del patrimonio del sujeto pasivo, al finalizar el período de la imposición, exceda del valor que arrojase su comprobación al final del mismo, al menos en la cuantía de las inversiones realizadas, de acuerdo con los requisitos establecidos con carácter general por la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

9\. La presente deducción será incompatible con la deducción por adquisición de nueva vivienda habitual o ampliación de la vivienda habitual actual por familias numerosas, establecida en el apartado Quince del presente artículo.
```

### 0.2 Art. 1.Quince — `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` líneas 481-502

```text
Quince. Deducción por adquisición de nueva vivienda habitual o ampliación de la vivienda habitual actual por familias numerosas.

1\. Se establece para los contribuyentes del impuesto sobre la renta de las personas físicas con residencia habitual en la Región de Murcia que sean miembros de una familia que tenga la condición legal de familia numerosa una deducción en la cuota íntegra autonómica del 10 % de la cantidad destinada a la adquisición de una nueva vivienda habitual. En el caso de familias numerosas de categoría especial el porcentaje de deducción será del 15 %. Para la aplicación de esta deducción deberán cumplirse las siguientes condiciones:

a) Que la adquisición de la nueva vivienda habitual tenga lugar dentro de los cinco años siguientes a la fecha en que la familia del sujeto pasivo haya alcanzado la consideración legal de numerosa o, si ya lo fuese con anterioridad, en el plazo de los cino años siguientes al nacimiento o adopción de cada hijo.

Se entenderá comprendido en el supuesto anterior la adquisición de un inmueble contiguo a la vivienda habitual que dentro del plazo indicado anteriormente se una físicamente a esta para formar una única vivienda de mayor superficie, aunque se mantengan registralmente como fincas distintas.

El concepto de vivienda habitual será el fijado por la normativa estatal del impuesto sobre la renta de las personas físicas vigente a 31 de diciembre de 2012.

b) Que dentro del plazo de cinco años desde la adquisición de la nueva vivienda habitual se proceda a la venta de la anterior, salvo que se trate de adquisición de un inmueble para ampliación de la vivienda actual.

c) Que la superficie útil de la vivienda adquirida sea superior en más de un 10 % a la superficie útil de la anterior vivienda habitual.

En el caso de que el inmueble adquirido sea contiguo a la vivienda habitual y se una físicamente a esta, para el cómputo del aumento de superficie se considerará la superficie total resultante de dicha unión. A estos efectos se atenderá a la información que conste en el Catastro.

2\. La base máxima de la deducción es de 5.000 euros anuales y está constituida por las cantidades satisfechas para la adquisición de la vivienda, incluidos los gastos originados a cargo del adquirente y, en caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios, y demás gastos derivados de la misma. Si se aplicaran estos instrumentos de cobertura, los intereses satisfechos por el contribuyente se minoran en las cantidades obtenidas por su aplicación.

3\. La presente deducción se podrá aplicar por un período máximo de quince años a partir del ejercicio en el que se lleve a cabo la adquisición de la nueva vivienda o del inmueble destinado a la ampliación de la vivienda actual.

4\. Cuando se pierda el derecho a las deducciones practicadas por incumplimiento del requisito de la venta de la vivienda anterior o ampliación de la vivienda habitual, en el plazo establecido, el contribuyente estará obligado a sumar a la cuota líquida autonómica devengada en el ejercicio en que se hayan incumplido dicho requisito, las cantidades indebidamente deducidas, más los intereses de demora correspondientes.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Art. 1.Uno.1 — el 5 por 100 se aplica a la base de deducción, no a las cantidades
   satisfechas**: la cadena es `base = min(cantidades, base máxima)` y después
   `deducción = 5 % × base`. El porcentaje se compone en `decimal` y se convierte a `money` una sola
   vez (ADR 003 §3.d, `rounding_notes` del ticket). Por eso §6 fija el 5 % con bases redondas de
   4.000,00 (200,00; un 4 % daría 160,00 y un 6 %, 240,00) y §2 lo usa como moneda de cambio de los
   requisitos de edad y de renta.
2. **Art. 1.Uno.1 — «cuya edad sea igual o inferior a 40 años en el momento del devengo»** es
   `completed_age <= 40` a la fecha de devengo (ADR 002 y ADR 003 §1.3): **40 años cumplidos
   cumplen** y 41 no. La edad es la cumplida en `accrual_date`, con el aniversario recortado al
   último día del mes cuando el día de nacimiento no existe en el año de vencimiento (29 de febrero
   en año no bisiesto → 28 de febrero). Los nacidos el mismo día del devengo tienen los años
   cumplidos ese día.
3. **Art. 1.Uno.1 — «cuya base imponible sea inferior a 40.000 euros»** es una desigualdad
   **estricta** (`<`, ADR 003 §1.1): **40.000,00 incumple**. Y se mide sobre la **base imponible
   general**, no sobre el total: la misma oración contrapone «base imponible» a «base imponible del
   ahorro», que es la que la frase siguiente limita por separado. El contrato de la spec congelada
   lo confirma al recibir `general_tax_base` y `savings_tax_base` como dos entradas distintas.
4. **Art. 1.Uno.1 — «siempre que la base imponible del ahorro no supere los 1.800 euros»** es una
   desigualdad **no estricta** (`<=`): **1.800,00 cumple** y 1.800,01 no (ADR 003 §1.1, fila «no
   supere U»).
5. **Art. 1.Uno.6 — la base máxima se minora, no la deducción**: el texto dice que «la base máxima
   de esta deducción vendrá constituida por el importe anual establecido como límite […] minorado
   en aquellas cantidades que constituyan […] base de dicha deducción estatal», así que
   `base máxima = max(0, 9.040,00 − state_housing_deduction_base)` y la minoración se aplica
   **antes** del 5 %. El suelo explícito «sin que en ningún caso la diferencia pueda ser negativa»
   fija el `$0.00` de §5.8 a §5.11. El límite estatal de 9.040,00 es el del art. 68.1.1.º LIRPF en la
   redacción vigente a 31-12-2012 (Manual 2025, duda D-14 del backlog).
6. **Art. 1.Uno.6, párrafo segundo — el tope de 300 euros topa la deducción, no la base**: la cadena
   es `deducción = min(5 % × base, 300,00)`. Consecuencia importante para la auditoría: **el tope de
   300 deja plana toda la región de bases por encima de 6.000,00** (5 % × 6.000,00 = 300,00), de modo
   que el umbral de 9.040,00 **no es observable por la salida** —5 % × 9.040,00 = 452,00, siempre
   topado a 300,00—. Por eso §5 prueba el tope de la base con las cantidades (donde el tope no muerde
   todavía o donde el resultado es plano a propósito, y se dice cuál es cuál) y lo prueba de verdad a
   través de la **minoración** (§5.5 y §5.6), y §6 prueba el tope de 300 donde sí discrimina
   (base 6.000,20 daría `$300.01` sin tope).
7. **Art. 1.Quince.1 y .2 — 10 % general y 15 % especial sobre una base topada en 5.000,00**: la
   cadena es `base = min(cantidades, 5.000,00)` y `deducción = porcentaje × base`, con el porcentaje
   compuesto en `decimal` y una sola conversión a `money` (`rounding_notes`). No hay tope de 300 en
   esta deducción: el del art. 1.Uno.6 es «el importe de la deducción prevista en el apartado 2 del
   artículo 1, Uno», y el art. 1.Quince tiene su propia base máxima en su apartado 2. Las categorías
   del enumerado `MurciaLargeFamilyCategory` son excluyentes: `General` → 10 % y `Special` → 15 %,
   nunca la suma.
8. **Toda deducción en cuota tiene suelo `$0`** (ADR 003 §4.1) y el suelo se aplica a la deducción
   final, no a la base: una cantidad satisfecha negativa —fuera del dominio del llamador— deja la
   deducción en `$0.00`. Es la evidencia de la clase `negative_money` que declara el ticket (§3.5,
   §5.12, §6.9 y §7.15).
9. **Solo se asertan las salidas.** Las magnitudes que la `catala-metadata` congelada declara
   `internal` —`taxpayer_age`, `age_requirement_met`, `income_limit_met`, `maximum_deduction_base`,
   `maximum_deduction` y `coefficient`— no son asertables desde un test: cada una queda fijada por el
   importe que produce, y por eso los bloques usan bases con las que 5 %, 10 % y 15 % se distinguen
   sin ambigüedad.
10. **Cada umbral se prueba en `u − 0,01`, `u` y `u + 0,01`**, y los importes de `$0` en `$0` y
    `$0.01` (§6.7, §6.8, §7.13 y §7.14), según `AGENTS.md` §3.

## 2. Art. 1.Uno.1 — el requisito de edad (≤ 40 años a la fecha de devengo)

Moneda de cambio de todo el bloque: cantidades satisfechas `$4,000.00`, base estatal `$0.00`, base
general `$30,000.00` (cumple `< 40.000,00`), base del ahorro `$1,000.00` (cumple `<= 1.800,00`).
Con los requisitos cumplidos, `base = min(4.000,00, max(0, 9.040,00 − 0,00)) = 4.000,00`,
`5 % × 4.000,00 = 200,00` y el tope de 300,00 no muerde → **`$200.00`**. Cuando la edad incumple,
la deducción es **`$0.00`**.

```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_40_On_Accrual:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_40_On_Accrual:
  # u de los 40 años, cumplidos el mismo día del devengo: nacido el 31-12-1986,
  # devengo 31-12-2026 → 40 años cumplidos ese día. «Igual o inferior a 40» incluye
  # el valor exacto (ADR 003 §1.3), así que la condición se cumple.
  # base = min(4.000,00; 9.040,00) = 4.000,00; 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_41_On_Accrual:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_41_On_Accrual:
  # u + 1 año: nacido el 31-12-1985, devengo 31-12-2026 → 41 años cumplidos. El
  # requisito de edad no se cumple y no hay deducción por muchas cantidades que
  # haya: 0,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_40_Turned_Day_Before:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_40_Turned_Day_Before:
  # u − 1 día: el aniversario 40 cayó el 30-12-2026, un día antes del devengo:
  # 40 años cumplidos → se cumple. 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_39:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_39:
  # Un año por debajo del umbral: nacido el 31-12-1987 → 39 años el 31-12-2026.
  # El límite de edad no es el que aprieta; la deducción es plena: 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1987-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_40_End_Of_February:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_40_End_Of_February:
  # Devengo en fin de mes que no es 31 de diciembre (fallecimiento, art. 13.2
  # LIRPF): 28-02-2026. Nacido el 28-02-1986 → 40 años justos ese día → cumple.
  # base 4.000,00; 5 % = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-02-28|
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_41_End_Of_February:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_41_End_Of_February:
  # El mismo 28-02-2026 con un año de más: nacido el 28-02-1985 → 41 años → el
  # requisito no se cumple, 0,00. Es la pareja de frontera del caso anterior.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1985-02-28|
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_Leap_Day_Birth:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_Leap_Day_Birth:
  # Nacido el 29-02-1988 (bisiesto) con devengo 28-02-2026, fin de mes y año no
  # bisiesto: el aniversario se recorta al 28 de febrero (ADR 003, D-2) y la edad
  # es 38 cumplidos, por debajo del umbral → cumple. 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_40_On_Leap_Day:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_40_On_Leap_Day:
  # Nacido el 29-02-1984 con devengo 29-02-2024, los dos bisiestos: el aniversario
  # 40 existe y cae en el propio devengo → 40 años cumplidos → cumple. 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1984-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_40_Mid_Year:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_40_Mid_Year:
  # Devengo a mitad de año (30-06-2026) y aniversario 40 ese mismo día: la edad se
  # mide en el devengo, no al cierre del ejercicio → 40 cumplidos → cumple.
  # 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Age_41_Mid_Year:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Age_41_Mid_Year:
  # Mismo devengo con un año de más: nacido el 30-06-1985 → 41 años → 0,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1985-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```

## 3. Art. 1.Uno.1 — el límite de la base imponible general (< 40.000 euros)

Constantes: cantidades `$4,000.00`, base estatal `$0.00`, nacido `|1986-12-31|`, devengo
`|2026-12-31|`, base del ahorro `$1,000.00` (cumple). Con la base general dentro del límite,
`5 % × 4.000,00 = 200,00`.

```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_General_Base_U_Minus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_General_Base_U_Minus:
  # u − 0,01 de los 40.000 euros: 39.999,99 < 40.000,00 → el límite se cumple
  # porque la desigualdad es estricta. 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_General_Base_U:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_General_Base_U:
  # u exacto de los 40.000 euros: el texto dice «sea inferior a 40.000 euros», una
  # desigualdad estricta (ADR 003 §1.1), así que 40.000,00 NO cumple → 0,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_General_Base_U_Plus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_General_Base_U_Plus:
  # u + 0,01: 40.000,01 supera el límite y no hay deducción, 0,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_General_Base_Zero:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_General_Base_Zero:
  # Extremo inferior del límite: base imponible general 0,00, muy por debajo de
  # 40.000,00 → cumple. La deducción no depende de que haya base tributable, sino
  # de las cantidades satisfechas: 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_General_Base_Negative:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_General_Base_Negative:
  # Base imponible general negativa (art. 50 LIRPF la admite): -1.234,56 es
  # «inferior a 40.000» con cualquier lectura, así que el requisito se cumple y
  # la deducción es 200,00. Evidencia de la clase negative_money en una entrada
  # de base.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$1,234.56
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```

## 4. Art. 1.Uno.1 — el límite de la base imponible del ahorro (≤ 1.800 euros)

Constantes: cantidades `$4,000.00`, base estatal `$0.00`, base general `$30,000.00` (cumple),
nacido `|1986-12-31|`, devengo `|2026-12-31|`.

```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Savings_Base_U_Minus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Savings_Base_U_Minus:
  # u − 0,01 de los 1.800 euros: 1.799,99 no supera el límite → cumple.
  # 5 % × 4.000,00 = 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,799.99
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Savings_Base_U:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Savings_Base_U:
  # u exacto: «no supere los 1.800 euros» es <= (ADR 003 §1.1), así que 1.800,00
  # CUMPLE —al contrario que el límite de 40.000, que es estricto—. 200,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,800.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Savings_Base_U_Plus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Savings_Base_U_Plus:
  # u + 0,01: 1.800,01 supera el límite de la base del ahorro → sin deducción,
  # 0,00, aunque la base general esté muy por debajo de 40.000,00.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,800.01
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Savings_Base_Zero:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Savings_Base_Zero:
  # Extremo inferior: base del ahorro 0,00 → no supera 1.800,00 → cumple, 200,00.
  # Es además una definition de un campo «…base» a cero, evidencia de blindaje del
  # divisor/base sin dividir por ella.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $200.00
```

## 5. Art. 1.Uno.6 — la base máxima de 9.040 euros y su minoración por la base estatal

Regla que se prueba: `base máxima = max(0, 9.040,00 − base estatal)` y
`base = min(cantidades, base máxima)`. Constantes de requisitos en todo el bloque: nacido
`|1986-12-31|`, devengo `|2026-12-31|`, base general `$30,000.00`, base del ahorro `$1,000.00`.

**Aviso para la auditoría:** el tope de 300 euros del párrafo segundo del art. 1.Uno.6 deja plana
la salida para toda base superior a 6.000,00, así que §5.2 a §5.4 valen todos `$300.00` por dos
motivos distintos (el tope de la base y el tope de la deducción) y **no distinguen** la frontera de
9.040,00 por sí solos: lo que prueban es que el tope de la base no produce un importe superior a
300,00. La frontera de 9.040,00 se discrimina de verdad por la **minoración**, en §5.5 y §5.6
(202,00 y 150,00 frente a los 300,00 que daría ignorar la base estatal), y en §5.7 a §5.11, donde
la diferencia no puede ser negativa.

```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Amounts_Way_Over:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Amounts_Way_Over:
  # Cantidades 12.000,00 y base estatal 0,00: base máxima = 9.040,00 − 0,00 =
  # 9.040,00; base = min(12.000,00; 9.040,00) = 9.040,00; 5 % × 9.040,00 = 452,00
  # → topado a 300,00. Sin tope de base serían 5 % × 12.000,00 = 600,00, también
  # topado: el esperado 300,00 es el que fija el tope de la deducción.
  definition result.housing_investment_amounts equals $12,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_U_Minus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_U_Minus:
  # u − 0,01 del tope de la base: cantidades 9.039,99 < 9.040,00, la base no se
  # recorta: 5 % × 9.039,99 = 451,9995 → 452,00 al céntimo, y el tope de 300,00 lo
  # reduce a 300,00.
  definition result.housing_investment_amounts equals $9,039.99
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_U:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_U:
  # u exacto del tope de la base: 9.040,00 pertenece a la deducción sin recorte
  # (ADR 003 §1.2, el límite es del tramo inferior). 5 % × 9.040,00 = 452,00
  # exacto → topado a 300,00.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_U_Plus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_U_Plus:
  # u + 0,01: 9.040,01 excede el tope de la base, que se queda en 9.040,00;
  # 5 % = 452,00 → topado a 300,00. Si el módulo no topara la base, 5 % ×
  # 9.040,01 = 452,0005 → 452,00, también topado: el caso se sostiene por las dos
  # lecturas y por eso el tope se discrimina en §5.5 y §5.6.
  definition result.housing_investment_amounts equals $9,040.01
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_202:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_202:
  # La minoración del art. 1.Uno.6, tal como la escribe el texto: base máxima =
  # 9.040,00 − 5.000,00 = 4.040,00; base = min(12.000,00; 4.040,00) = 4.040,00;
  # 5 % × 4.040,00 = 202,00. DISCIPLINA la lectura: la minoración se hace sobre la
  # base, no restando el 5 % de la base estatal (que daría 600,00 − 250,00 =
  # 350,00 → 300,00) ni ignorándola (600,00 → 300,00).
  definition result.housing_investment_amounts equals $12,000.00
  definition result.state_housing_deduction_base equals $5,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $202.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_Limitada_Por_Cantidades:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_Limitada_Por_Cantidades:
  # El otro término del min: cantidades 3.000,00 < base máxima 9.040,00 − 5.000,00
  # = 4.040,00, así que la base es la cantidad satisfecha y no el tope:
  # 5 % × 3.000,00 = 150,00.
  definition result.housing_investment_amounts equals $3,000.00
  definition result.state_housing_deduction_base equals $5,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U_Minus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U_Minus:
  # u − 0,01 de la base estatal: 9.040,00 − 9.039,99 = 0,01 de base máxima;
  # base = min(12.000,00; 0,01) = 0,01; 5 % × 0,01 = 0,0005 → 0,00 al céntimo.
  definition result.housing_investment_amounts equals $12,000.00
  definition result.state_housing_deduction_base equals $9,039.99
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U:
  # u de la base estatal: 9.040,00 − 9.040,00 = 0,00 de base máxima; la base es 0 y
  # la deducción 0,00, por muchas cantidades que se hayan satisfecho (12.000,00).
  definition result.housing_investment_amounts equals $12,000.00
  definition result.state_housing_deduction_base equals $9,040.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U_Plus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U_Plus:
  # u + 0,01: 9.040,00 − 9.040,01 = −0,01, y el texto manda que «en ningún caso la
  # diferencia pueda ser negativa» → base máxima 0,00 → deducción 0,00.
  definition result.housing_investment_amounts equals $12,000.00
  definition result.state_housing_deduction_base equals $9,040.01
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U_Plus_Cantidades_Minimas:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_U_Plus_Cantidades_Minimas:
  # El suelo del art. 1.Uno.6 con la cantidad mínima satisfecha: base estatal
  # 9.040,01 y cantidades 0,01 → base máxima 0,00, base 0,00, deducción 0,00. No
  # hay ninguna combinación en la que la diferencia negativa devuelva un importe.
  definition result.housing_investment_amounts equals $0.01
  definition result.state_housing_deduction_base equals $9,040.01
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Minorada_Mayor_Que_El_Tope:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Minorada_Mayor_Que_El_Tope:
  # Base estatal 20.000,00, muy por encima del límite estatal: la diferencia
  # 9.040,00 − 20.000,00 = −10.960,00 se acota a 0,00 → deducción 0,00.
  definition result.housing_investment_amounts equals $12,000.00
  definition result.state_housing_deduction_base equals $20,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Cap_Base_Estatal_Negativa:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Cap_Base_Estatal_Negativa:
  # Base estatal negativa (-1.234,56), fuera del dominio legal —no hay cantidades
  # negativas que constituyan base de la deducción estatal—: 9.040,00 − (−1.234,56)
  # = 10.274,56, pero las cantidades satisfechas (4.000,00) son menores, así que la
  # base es 4.000,00 y la deducción 200,00 con cualquiera de las dos lecturas (con
  # o sin acotar la base estatal a cero). Evidencia de negative_money.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals -$1,234.56
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```

## 6. Art. 1.Uno.6, párrafo segundo — el tope de 300 euros y el 5 por 100 exacto

Constantes: base estatal `$0.00` (base máxima 9.040,00, nunca vinculante en este bloque), nacido
`|1986-12-31|`, devengo `|2026-12-31|`, base general `$30,000.00`, base del ahorro `$1,000.00`.
El tope de 300,00 muerde a partir de una base de 6.000,00 (5 % × 6.000,00 = 300,00).

**Cómo se leen los tres puntos del tope de `$300.00`.** El tope acota el importe de la deducción
«en todo caso», así que la propia norma hace inalcanzable el vecino superior como *salida*: ninguna
base produce `$300.01` de deducción. El punto `u + 0,01` del tope se ejerce por tanto sobre la
magnitud que el tope recorta, que es un importe en euros deducido de la ley: 5 % × 6.000,20 =
`$300.01`, rebajado por el párrafo segundo a `$300.00`. Los tres puntos del umbral quedan así:
`$299.99` (§6.1, base 5.999,80, el tope no muerde), `$300.00` (§6.2, base 6.000,00, tope exacto) y
`$300.01` → `$300.00` (§6.3, base 6.000,20, primer céntimo que el tope recorta; §6.4 un euro de
recorte, 300,05 → 300,00).

```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Deduction_Cap_U_Minus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Deduction_Cap_U_Minus:
  # u − 0,01 del tope de la deducción: base 5.999,80 (todas las cantidades entran);
  # 5 % × 5.999,80 = 299,99 exacto, por debajo del tope → 299,99.
  definition result.housing_investment_amounts equals $5,999.80
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $299.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Deduction_Cap_U:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Deduction_Cap_U:
  # u del tope: base 6.000,00; 5 % × 6.000,00 = 300,00 exacto, el límite del
  # párrafo segundo del art. 1.Uno.6 se alcanza sin recorte → 300,00.
  definition result.housing_investment_amounts equals $6,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Deduction_Cap_U_Plus:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Deduction_Cap_U_Plus:
  # u + 0,01 del tope y este caso SÍ lo discrimina: base 6.000,20 (todas las
  # cantidades entran, la base máxima de 9.040,00 no muerde) → 5 % × 6.000,20 =
  # $300.01 sin tope, y el párrafo segundo del art. 1.Uno.6 lo rebaja al límite
  # → 300,00. Es el primer céntimo que el tope recorta, y el único sitio donde
  # 300,01 es observable: como importe anterior al tope, nunca como salida.
  definition result.housing_investment_amounts equals $6,000.20
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Deduction_Cap_Cuts_One_Euro:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Deduction_Cap_Cuts_One_Euro:
  # Un euro de recorte: base 6.001,00 → 5 % = 300,05 sin tope; topado a 300,00.
  definition result.housing_investment_amounts equals $6,001.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Percentage_5_Exact:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Percentage_5_Exact:
  # Valor exacto del porcentaje del art. 1.Uno.1: base 4.000,00 y «del 5 por 100»
  # → 200,00. Con un 4 % saldrían 160,00 y con un 6 %, 240,00: el caso fija el 5 %.
  definition result.housing_investment_amounts equals $4,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Percentage_5_Rounding:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Percentage_5_Rounding:
  # Redondeo único (ADR 003 §3.d): base 1.234,57; 5 % = 61,7285 → 61,73 en la única
  # conversión a money. Dos redondeos encadenados darían 61,73 igual, pero con base
  # 1.234,59 → 61,7295 → 61,73, y 61,72 si se redondea dos veces: aquí se fija el
  # valor correcto.
  definition result.housing_investment_amounts equals $1,234.57
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $61.73
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Amounts_Zero:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Amounts_Zero:
  # Extremo inferior de las cantidades: 0,00 satisfechos, todos los requisitos
  # cumplidos → base 0,00 y deducción 0,00. No hay deducción sin inversión.
  definition result.housing_investment_amounts equals $0.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Amounts_One_Cent:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Amounts_One_Cent:
  # El céntimo: base 0,01 → 5 % × 0,01 = 0,0005 → 0,00 al céntimo. La deducción no
  # puede redondear hacia arriba un céntimo de inversión.
  definition result.housing_investment_amounts equals $0.01
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Uno_Amounts_Negative:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction
scope Test_Oracle_W2MU02_Uno_Amounts_Negative:
  # Cantidades satisfechas negativas, fuera del dominio del llamador: la base sería
  # min(−1.234,56; 9.040,00) = −1.234,56 y 5 % × −1.234,56 = −61,73, que el suelo
  # del ADR 003 §4.1 deja en 0,00. Evidencia exigida por la clase negative_money.
  definition result.housing_investment_amounts equals -$1,234.56
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  assertion result.housing_investment_deduction = $0.00
```

## 7. Art. 1.Quince — 10 % general y 15 % especial sobre una base máxima de 5.000 euros

Regla que se prueba: `base = min(cantidades, 5.000,00)` y
`deducción = 10 % × base` (categoría `General`) o `15 % × base` (categoría `Special`), compuesta en
`decimal` y convertida a `money` una sola vez. **No hay tope de 300** en este scope: el tope del
párrafo segundo del art. 1.Uno.6 es de «la deducción prevista en el apartado 2 del artículo 1, Uno».

**Aviso para la auditoría:** con base 4.999,99 el 10 % da 499,999 → 500,00 y el 15 % da 749,9985 →
750,00, es decir, el céntimo de exceso del tope de 5.000,00 **no** es observable en los importes
redondos; el tope se discrimina donde la diferencia supera el céntimo (§7.6 con 5.001,00 → 500,00
frente a 500,10, y §7.9 con 5.002,00 → 750,00 frente a 750,30).

```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_General_10_Exact:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_General_10_Exact:
  # Valor exacto del 10 % del art. 1.Quince.1 para la categoría general: base
  # min(4.000,00; 5.000,00) = 4.000,00; 10 % × 4.000,00 = 400,00. Con el 15 % de la
  # especial saldrían 600,00: el caso fija la categoría general.
  definition result.housing_acquisition_amounts equals $4,000.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_15_Exact:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_15_Exact:
  # Valor exacto del 15 % de la categoría especial con la misma base: 10 % daría
  # 400,00 y 14 %, 560,00; «el porcentaje de deducción será del 15 %» → 600,00.
  definition result.housing_acquisition_amounts equals $4,000.00
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_General_Cap_U:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_General_Cap_U:
  # u del tope de la base del art. 1.Quince.2: cantidades 5.000,00 pertenecen a la
  # deducción sin recorte (ADR 003 §1.2). 10 % × 5.000,00 = 500,00.
  definition result.housing_acquisition_amounts equals $5,000.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_General_Cap_U_Plus:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_General_Cap_U_Plus:
  # u + 0,01: la base se queda en 5.000,00 (el céntimo de exceso no entra) y el
  # 10 % da 500,00. Sin tope serían 500,001 → 500,00: el caso acompaña a §7.6, que
  # es el que discrimina.
  definition result.housing_acquisition_amounts equals $5,000.01
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_General_Cap_U_Minus:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_General_Cap_U_Minus:
  # u − 0,01: base 4.999,99 sin recorte; 10 % × 4.999,99 = 499,999 → 500,00.
  definition result.housing_acquisition_amounts equals $4,999.99
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_General_Cap_Discriminates:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_General_Cap_Discriminates:
  # Aquí el tope de 5.000,00 se ve: con tope, 10 % × 5.000,00 = 500,00; sin tope,
  # 10 % × 5.001,00 = 500,10. El esperado prueba que el tope muerde sobre la base.
  definition result.housing_acquisition_amounts equals $5,001.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_Cap_U:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_Cap_U:
  # El tope de 5.000,00 con la categoría especial: 15 % × 5.000,00 = 750,00. No hay
  # tope de 300 en esta deducción, así que el importe pasa de 300,00 sin recorte.
  definition result.housing_acquisition_amounts equals $5,000.00
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_Cap_U_Plus:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_Cap_U_Plus:
  # u + 0,01 en especial: base topada a 5.000,00 → 15 % = 750,00 (sin tope serían
  # 750,0015 → 750,00, de ahí la pareja discriminante de §7.9).
  definition result.housing_acquisition_amounts equals $5,000.01
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_Cap_Discriminates:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_Cap_Discriminates:
  # Tope discriminante en especial: con tope, 15 % × 5.000,00 = 750,00; sin tope,
  # 15 % × 5.002,00 = 750,30.
  definition result.housing_acquisition_amounts equals $5,002.00
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_Cap_U_Minus:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_Cap_U_Minus:
  # u − 0,01 en especial: base 4.999,99; 15 % × 4.999,99 = 749,9985 → 750,00.
  definition result.housing_acquisition_amounts equals $4,999.99
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_Way_Over:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_Way_Over:
  # Cantidades 12.000,00, muy por encima del tope: base 5.000,00; 15 % = 750,00.
  # Sin tope serían 1.800,00, así que el caso fija que el tope es de base y que la
  # deducción no se acota además a 300,00.
  definition result.housing_acquisition_amounts equals $12,000.00
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_General_Rounding:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_General_Rounding:
  # Redondeo único del 10 %: base 1.234,57; 10 % = 123,457 → 123,46 (una sola
  # conversión a money, ADR 003 §3.d).
  definition result.housing_acquisition_amounts equals $1,234.57
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $123.46
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Special_Rounding:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Special_Rounding:
  # Redondeo único del 15 %: base 1.234,57; 15 % = 185,1855 → 185,19. Dos
  # redondeos encadenados darían 185,18, así que el caso separa las dos lecturas.
  definition result.housing_acquisition_amounts equals $1,234.57
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $185.19
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Amounts_Zero:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Amounts_Zero:
  # Extremo inferior: 0,00 destinados a la adquisición → base 0,00 y deducción
  # 0,00 en las dos categorías. La condición legal de familia numerosa no crea por
  # sí sola un importe a deducir.
  definition result.housing_acquisition_amounts equals $0.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Amounts_One_Cent_Special:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Amounts_One_Cent_Special:
  # El céntimo en la categoría especial: 15 % × 0,01 = 0,0015 → 0,00.
  definition result.housing_acquisition_amounts equals $0.01
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU02_Quince_Amounts_Negative:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction
scope Test_Oracle_W2MU02_Quince_Amounts_Negative:
  # Cantidades negativas: base min(−1.234,56; 5.000,00) = −1.234,56 y
  # 10 % × −1.234,56 = −123,46, que el suelo del ADR 003 §4.1 deja en 0,00.
  # Evidencia de negative_money en el segundo scope.
  definition result.housing_acquisition_amounts equals -$1,234.56
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $0.00
```

## 8. Resumen de las fronteras cubiertas

| Umbral (backlog) | `u − 0,01` | `u` | `u + 0,01` | Valor exacto / porcentaje |
| :--- | :--- | :--- | :--- | :--- |
| `$40,000.00` (base imponible general, `<`) | §3.1 → 200,00 | §3.2 → 0,00 | §3.3 → 0,00 | estricta: el límite incumple |
| `$1,800.00` (base del ahorro, `<=`) | §4.1 → 200,00 | §4.2 → 200,00 | §4.3 → 0,00 | no estricta: el límite cumple |
| `$9,040.00` (base máxima del art. 1.Uno.6) | §5.2 → 300,00 | §5.3 → 300,00 | §5.4 → 300,00 | plano por el tope de 300; discriminado en §5.5/§5.6 |
| `$300.00` (tope de la deducción) | §6.1 → 299,99 | §6.2 → 300,00 | §6.3 → `$300.01` sin tope, topado a 300,00 | §6.3 discrimina el tope; §6.4, un euro de recorte |
| `$5,000.00` (base máxima del art. 1.Quince.2) | §7.5 / §7.10 | §7.3 / §7.7 | §7.4 / §7.8 | discriminado en §7.6 y §7.9 |
| `5 %` (art. 1.Uno.1) | — | §6.5 → 200,00 sobre 4.000,00 | — | §6.6 fija el redondeo |
| `10 %` (art. 1.Quince.1, general) | — | §7.1 → 400,00 sobre 4.000,00 | — | §7.12 fija el redondeo |
| `15 %` (art. 1.Quince.1, especial) | — | §7.2 → 600,00 sobre 4.000,00 | — | §7.13 fija el redondeo |
| `$0` y `$0.01` | — | §6.7, §7.14 | §6.8, §5.10, §7.15 | suelo `$0` del ADR 003 §4.1 |
| `negative_money` | — | §3.5, §5.12, §6.9, §7.15 | — | importe negativo literal en las tres entradas de dinero |
| `boundary_dates` | — | §2.5, §2.7, §2.8 | — | fin de mes (`|2026-12-31|`, `|2026-02-28|`) y 29 de febrero bisiesto (`|1988-02-29|`) |
