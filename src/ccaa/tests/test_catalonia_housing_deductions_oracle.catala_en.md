> Using Catalonia_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CT-06 Deducciones de vivienda habitual: rehabilitación y tramo autonómico de la inversión (arts. 612-4 y 613-1)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket. Los escenarios no se copian entre sí: cada uno lleva su propio cálculo al lado, repetido
desde el BOE, y ningún valor esperado se ha arrastrado del caso vecino.

Texto fijado: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículo 612-4 (líneas 310-314) y artículo 613-1
(líneas 460-478). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cataluna.json`, con huella
`6f9a833401e7d42a2b8d8c869d66a6c261e25ff6b8ee05a473dd4c5172f46290`.

## 0. Texto de los dos artículos (cita literal)

**Artículo 612-4. Deducción por rehabilitación de la vivienda habitual.**

1\. Sin perjuicio de la aplicación del tramo autonómico de la deducción por inversión en la vivienda habitual, de acuerdo con lo que dispone el artículo 78.2 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, en los términos establecidos en la disposición transitoria decimoctava de la misma Ley, se establece una deducción del 1,5 % de las cantidades satisfechas en el periodo impositivo por la rehabilitación de la vivienda que constituya o deba constituir la vivienda habitual de los contribuyentes.

2\. La base máxima de la deducción es de 9.040 euros anuales.

**Artículo 613-1. Deducción por inversión en la vivienda habitual.**

1\. Para los contribuyentes a los que sea aplicable el régimen transitorio de la deducción por inversión en la vivienda habitual regulada en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, los porcentajes de deducción por inversión en vivienda habitual en el tramo autonómico son los siguientes:

a) Con carácter general, el 7,5 %.

b) El 15 % si se trata de las obras de adecuación de la vivienda habitual de personas con discapacidad a las que se refiere el número 4 del artículo 68.1 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio.

2\. Los contribuyentes que han adquirido la vivienda habitual antes del 30 de julio de 2011, o han satisfecho antes de esta fecha cantidades para la construcción de la vivienda habitual y tengan derecho a la deducción por inversión en la vivienda, se aplican el porcentaje del 9 % cuando se encuentren en alguna de les situaciones siguientes:

a) Tener treinta y dos años o menos en la fecha de devengo del impuesto.

b) Haber estado en el paro durante ciento ochenta y tres días o más durante el ejercicio.

c) Tener un grado de discapacidad igual o superior al 65 %.

d) Formar parte de una unidad familiar que incluya por lo menos un hijo en la fecha de devengo del impuesto.

Para poder disfrutar de este porcentaje de deducción, es necesario que la suma de la base imponible general y del ahorro, menos el mínimo personal y familiar, en la declaración del impuesto sobre la renta de las personas físicas del contribuyente correspondiente al ejercicio en el que se aplica la deducción no exceda de 30.000 euros. En el caso de tributación conjunta, este límite se computa de modo individual para cada uno de los contribuyentes que tenga derecho a la deducción por haber realizado inversiones en la vivienda habitual durante el ejercicio.

## 1. Convenciones con las que se fijan los valores esperados

1. **Art. 612-4: el tope del apartado 2 va antes que el porcentaje** (`rounding_notes` del ticket y
   ADR 003 §3.b): la base es `Money.min` de las cantidades satisfechas y `$9,040.00`, en `money`;
   después el 1,5 % se compone en `decimal` y se convierte a `money` una sola vez. El orden importa
   porque el texto topa **la base** («la base máxima de la deducción es de 9.040 euros»), no la
   deducción, y por eso §2 y §3 fijan las dos magnitudes por separado.
2. **Art. 613-1: dos bases y dos porcentajes que no compiten** (ADR 005 §7). El 9 % **sustituye** al
   7,5 % —el texto dice «se aplican el porcentaje del 9 %», no «se incrementa en»— y el 15 % de las
   obras de adecuación del art. 68.1.4 LIRPF se aplica a **su propia base**, que el contrato separa
   en `disability_adaptation_works_amounts_paid`. La cadena es
   `9 % o 7,5 % × inversión + 15 % × obras`, los dos sumandos en `decimal` y una sola conversión a
   `money` (`rounding_notes`). El caso de control obligatorio de ADR 005 §7 está en §7.1:
   10.000,00 € de inversión con las circunstancias del apartado 2 dan **900,00 €** y no 1.650,00 €.
3. **Desigualdades** (ADR 003 §1.1):
   - «Tener treinta y dos años o menos» → `completed_age <= 32`: **32 años cumplidos cumplen** y 33
     no (§8).
   - «Haber estado en el paro durante ciento ochenta y tres días o más» → `>= 183`: **183 cumple**
     y 182 no (§10).
   - «Tener un grado de discapacidad igual o superior al 65 %» → `Fiscal_types.DisabilityLevel.AtLeast65`;
     `Between33And65` no llega al 65 % y `None` tampoco (§11).
   - «no exceda de 30.000 euros» → `<=`: **30.000,00 € cumple** y 30.000,01 € no (§13).
   - «La base máxima de la deducción es de 9.040 euros anuales» → tope `Money.min` sobre la base; la
     base exactamente igual al tope pertenece a la deducción y no se recorta (§2.2).
4. **Edad a la fecha de devengo** (art. 613-1.2.a); ADR 001 y ADR 003 §1.3): es la edad cumplida en
   `accrual_date`, con el aniversario recortado al último día del mes cuando el día de nacimiento no
   existe en el año de vencimiento. Quien cumple los años el mismo día del devengo los tiene
   cumplidos ese día (§8.3 y §8.5) y para los nacidos el 29 de febrero el aniversario es el 28 de
   febrero en los años no bisiestos (§9). Las fechas de devengo que no son 31 de diciembre se
   justifican por el art. 13.2 LIRPF: con fallecimiento en día distinto al 31 de diciembre el
   devengo es la fecha de fallecimiento.
5. **El límite de 30.000 euros se mide sobre un dato por contribuyente** (párrafo final del
   apartado 2 y `global_caps` del fragmento): en tributación conjunta se computa de modo individual,
   así que los casos de este fichero pasan un único `taxpayer_income_minus_allowance` y no una suma
   familiar. No hay ninguna entrada en el contrato que sume rentas.
6. **Importes negativos** (ADR 003 §4.1): toda deducción en cuota es una minoración y su importe
   nunca es negativo, así que una cantidad satisfecha negativa —fuera del dominio del llamador— deja
   la deducción en `$0.00`. Es la evidencia de la clase `negative_money` (§4 y §14).
7. **Redondeo único**: §15 fija la regla del ticket con los dos sumandos del art. 613-1 y con cada
   rama de porcentaje. El caso de suma con dos redondeos se distingue del redondeo único por un
   céntimo y está marcado como tal.
8. **Solo se asertan las salidas.** Las magnitudes que la `catala-metadata` congelada declara
   `internal` —`deduction_base`, `deduction_amount`, `taxpayer_age`, `circumstances_of_section_2_met`,
   `income_limit_met`, `applicable_percentage`, `investment_deduction` y
   `adaptation_works_deduction`— no son asertables desde un test: Catala rechaza
   `Variable … is not a declared output of scope …` (comprobado con `clerk typecheck`). Cada una de
   esas intermedias queda por tanto fijada por el importe que produce, y por eso los bloques usan
   bases redondas de 10.000,00 € con las que 7,5 % (750,00), 9 % (900,00) y su suma indebida
   (1.650,00) se distinguen sin ambigüedad, y por eso la base topada del art. 612-4 se prueba también
   donde el tope muerde de verdad (§2.4 y §2.5) en lugar de solo en el punto exacto del umbral.

## 2. Art. 612-4.2 — la base máxima de 9.040 euros anuales

Con cantidades satisfechas de `$9,040.00` o más la base se queda en `$9,040.00` y el 1,5 % da
siempre `135,60`. La columna «sin tope» es lo que daría aplicar el 1,5 % a las cantidades
satisfechas sin acotar la base y sirve para ver si el tope muerde de verdad.

| Caso | Cantidades | Base con tope | 1,5 % de la base | Sin tope | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| u − 0,01 | `$9,039.99` | 9.039,99 | 135,59985 | 135,59985 | `$135.60` |
| u | `$9,040.00` | 9.040,00 | 135,60 | 135,60 | `$135.60` |
| u + 0,01 | `$9,040.01` | 9.040,00 | 135,60 | 135,60015 | `$135.60` |
| el tope corta 1,00 | `$9,041.00` | 9.040,00 | 135,60 | 135,615 → 135,62 | `$135.60` |
| el tope corta la mitad | `$18,080.00` | 9.040,00 | 135,60 | 271,20 | `$135.60` |

El caso `u + 0,01` no distingue por sí solo —el 1,5 % de 9.040,01 es 135,60015, que también redondea
a 135,60—, así que el tope se prueba donde sí se ve: con `$9,041.00`, donde la diferencia entre la
base topada y la real ya vale un céntimo en el resultado, y con `$18,080.00`, donde sin tope la
deducción sería el doble.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Cap_Under:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Cap_Under:
  # u − 0,01 del tope de la base: 9.039,99 < 9.040,00, no hay recorte.
  # 1,5 % × 9.039,99 = 135,59985 → 135,60 al céntimo.
  definition result.rehabilitation_amounts_paid equals $9,039.99
  assertion result.rehabilitation_deduction = $135.60
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Cap_At:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Cap_At:
  # u del tope: la base es exactamente 9.040,00 y el tope no recorta nada.
  # 1,5 % × 9.040,00 = 135,60 exacto, sin redondeo que aplicar.
  definition result.rehabilitation_amounts_paid equals $9,040.00
  assertion result.rehabilitation_deduction = $135.60
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Cap_Over:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Cap_Over:
  # u + 0,01: el céntimo de exceso no entra en la base, que se queda en 9.040,00.
  # 1,5 % × 9.040,00 = 135,60. Sin tope sería 135,60015, que redondea igual: el valor
  # esperado se sostiene por las dos lecturas y por eso el tope se prueba también abajo.
  definition result.rehabilitation_amounts_paid equals $9,040.01
  assertion result.rehabilitation_deduction = $135.60
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Cap_Cuts_One_Euro:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Cap_Cuts_One_Euro:
  # Un euro por encima del tope y el resultado ya discrimina: con tope, 1,5 % × 9.040,00
  # = 135,60; sin tope, 1,5 % × 9.041,00 = 135,615 → 135,62.
  definition result.rehabilitation_amounts_paid equals $9,041.00
  assertion result.rehabilitation_deduction = $135.60
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Cap_Cuts_Half:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Cap_Cuts_Half:
  # El doble del tope: la base se queda en 9.040,00 y el resultado es el mismo 135,60,
  # mientras que sin tope serían 271,20. El tope es de base, no de deducción.
  definition result.rehabilitation_amounts_paid equals $18,080.00
  assertion result.rehabilitation_deduction = $135.60
```

## 3. Art. 612-4.1 — el 1,5 % y la frontera del medio céntimo

Con la base ya acotada, el único cálculo del artículo es `1,5 % × base`. Los casos fijan el
redondeo nativo de `money` (alejándose de cero; ADR 003 §3) y el punto `0` de la escala de
fronteras.

| Caso | Base | 1,5 % × base | En céntimos | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| cero | `$0.00` | 0 | 0 | `$0.00` |
| un céntimo | `$0.01` | 0,00015 | 0,015 | `$0.00` |
| 33 céntimos | `$0.33` | 0,00495 | 0,495 | `$0.00` |
| 34 céntimos | `$0.34` | 0,0051 | 0,51 | `$0.01` |
| un euro | `$1.00` | 0,015 | 1,5 (empate) | `$0.02` |
| base grande | `$3,333.33` | 49,99995 | 4.999,995 | `$50.00` |

Los casos de 33 y 34 céntimos caen a cada lado del medio céntimo (0,495 y 0,51) y el de un euro es
el empate exacto (1,5 céntimos), que se resuelve alejándose de cero y da dos céntimos.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Zero:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Zero:
  # Punto 0 de la frontera: sin cantidades satisfechas no hay deducción.
  definition result.rehabilitation_amounts_paid equals $0.00
  assertion result.rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_One_Cent:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_One_Cent:
  # 1,5 % × 0,01 = 0,00015, muy por debajo del medio céntimo → 0,00.
  definition result.rehabilitation_amounts_paid equals $0.01
  assertion result.rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Thirty_Three_Cents:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Thirty_Three_Cents:
  # 1,5 % × 0,33 = 0,00495 = 0,495 céntimos: no llega al medio céntimo → 0,00.
  definition result.rehabilitation_amounts_paid equals $0.33
  assertion result.rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Thirty_Four_Cents:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Thirty_Four_Cents:
  # 1,5 % × 0,34 = 0,0051 = 0,51 céntimos: pasa el medio céntimo → 0,01.
  definition result.rehabilitation_amounts_paid equals $0.34
  assertion result.rehabilitation_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_One_Euro_Tie:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_One_Euro_Tie:
  # 1,5 % × 1,00 = 0,015 = 1,5 céntimos: empate exacto, que se resuelve alejándose de
  # cero (ADR 003 §3.d) → 0,02.
  definition result.rehabilitation_amounts_paid equals $1.00
  assertion result.rehabilitation_deduction = $0.02
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Large_Base_Under_Cap:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Large_Base_Under_Cap:
  # Base grande sin llegar al tope: 1,5 % × 3.333,33 = 49,99995 → 50,00 al céntimo.
  definition result.rehabilitation_amounts_paid equals $3,333.33
  assertion result.rehabilitation_deduction = $50.00
```

## 4. Art. 612-4 — evidencia `negative_money`

Una cantidad satisfecha negativa es un dato fuera del dominio del llamador (ADR 003 §4.4), pero la
deducción es una minoración y su importe nunca es negativo (ADR 003 §4.1, regla de las deducciones
de la Oleada 2): la salida se acota en `$0`. Ninguno de estos casos afirma un resultado legal; fijan
que el módulo no devuelve un importe negativo.

| Caso | Cantidades | Base | 1,5 % × base | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| negativo | `-$1,000.00` | −1.000,00 | −15,00 | `$0.00` |
| negativo mínimo | `-$0.01` | −0,01 | −0,00015 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Negative:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Negative:
  # Cantidades negativas (fuera de dominio): 1,5 % × (−1.000,00) = −15,00, acotado a 0.
  definition result.rehabilitation_amounts_paid equals -$1,000.00
  assertion result.rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art612_4_Negative_One_Cent:
  output result scope Catalonia_housing_deductions.CataloniaRehabilitationDeduction
scope Test_Oracle_Catalonia_Art612_4_Negative_One_Cent:
  # El negativo más pequeño del tipo: 1,5 % × (−0,01) = −0,00015, acotado a 0.
  definition result.rehabilitation_amounts_paid equals -$0.01
  assertion result.rehabilitation_deduction = $0.00
```

## 5. Art. 613-1.1.a) — «Con carácter general, el 7,5 %»

Base de inversión `$10,000.00` en todo el bloque: 7,5 % × 10.000,00 = 750,00 y 9 % × 10.000,00 =
900,00, de modo que el resultado dice en cuál de las dos ramas ha caído el módulo sin mirar nada
más. El contribuyente del caso base nace el `|1985-01-01|` (41 años el 31-12-2026), no está en paro,
no tiene discapacidad y no tiene hijos en la unidad familiar: ninguna circunstancia del apartado 2.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_General_75:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_General_75:
  # Sin ninguna circunstancia del apartado 2: «con carácter general, el 7,5 %».
  # 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Acquisition_Alone_Does_Nothing:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Acquisition_Alone_Does_Nothing:
  # El apartado 2 exige las dos cosas: haber adquirido antes del 30-07-2011 **y** estar en
  # una de las situaciones de las letras a) a d). Sin la segunda, el booleano de adquisición
  # no cambia el porcentaje: 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```

## 6. Art. 613-1.1.b) — el 15 % de las obras de adecuación, con base propia

El 15 % se aplica a las cantidades satisfechas en las obras de adecuación de la vivienda habitual de
personas con discapacidad del art. 68.1.4 LIRPF, que entran por su propia entrada. Se prueba primero
solo, con la base de la inversión a cero, para fijar que **no depende** de la base del 7,5 %/9 %; y
después junto a ella, para fijar que se **suma** sin desplazarla (ADR 005 §7).

La discapacidad que exige el art. 68.1.4 LIRPF para estas obras —un grado igual o superior al 33 %—
**no es** la del 65 % de la letra c) del apartado 2, que es `disability_level` y solo sirve para el
9 %. Por eso los casos de esta sección llevan `disability_level` en `None` y aun así esperan la
deducción del 15 %: si el módulo la condicionara al `AtLeast65`, los tres fallarían.

| Caso | Inversión | Porcentaje de la inversión | Obras | 15 % × obras | Esperado |
| :--- | ---: | --- | ---: | ---: | ---: |
| solo obras | `$0.00` | 7,5 % (0,00) | `$2,000.00` | 300,00 | `$300.00` |
| obras + 7,5 % | `$10,000.00` | 7,5 % (750,00) | `$2,000.00` | 300,00 | `$1,050.00` |
| las dos bases a cero | `$0.00` | 9 % (0,00) | `$0.00` | 0,00 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Adaptation_Works_Own_Base:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Adaptation_Works_Own_Base:
  # Solo obras de adecuación: 15 % × 2.000,00 = 300,00. La deducción existe aunque no se
  # haya satisfecho nada por la inversión en la vivienda: son dos bases distintas.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.disability_adaptation_works_amounts_paid equals $2,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Works_Plus_General_75:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Works_Plus_General_75:
  # Las dos bases a la vez en la rama general: 7,5 % × 10.000,00 = 750,00 más
  # 15 % × 2.000,00 = 300,00 → 1.050,00. El 15 % no desplaza al 7,5 %.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $2,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $1,050.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Both_Bases_Zero:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Both_Bases_Zero:
  # Punto 0 de las dos fronteras: sin inversión y sin obras no hay deducción, ni siquiera
  # con el 9 % aplicable.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $0.00
```

## 7. Art. 613-1.2 y ADR 005 §7 — el 9 % sustituye al 7,5 %, no se suma

Caso de control obligatorio de ADR 005 §7. Con la vivienda adquirida antes del 30-07-2011, una
circunstancia del apartado 2 (aquí la edad: nacido el `|1996-06-15|`, 30 años el 31-12-2026) y la
renta dentro del límite, el porcentaje es el 9 %. Leerlo como un incremento daría
750,00 + 900,00 = 1.650,00; la lectura correcta es 900,00.

| Caso | Adquisición antes del 30-07-2011 | Circunstancia | Porcentaje | Deducción |
| :--- | :--- | :--- | ---: | ---: |
| control ADR 005 §7 | sí | 30 años | 9 % | `$900.00` |
| falta la adquisición | no | 30 años | 7,5 % | `$750.00` |
| 9 % + obras | sí | 30 años | 9 % y 15 % | `$1,200.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Nine_Replaces_75:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Nine_Replaces_75:
  # Caso de control de ADR 005 §7: 9 % × 10.000,00 = 900,00. Si el 9 % se sumara al 7,5 %
  # el resultado sería 1.650,00, que es justo lo que el ADR descarta.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Nine_Requires_Acquisition:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Nine_Requires_Acquisition:
  # El mismo contribuyente de 30 años pero sin haber adquirido antes del 30-07-2011:
  # la circunstancia del apartado 2 se cumple y no sirve de nada sin la adquisición.
  # 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Nine_Plus_Adaptation_Works:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Nine_Plus_Adaptation_Works:
  # El 9 % y el 15 % conviven porque tienen bases distintas: 9 % × 10.000,00 = 900,00
  # más 15 % × 2.000,00 = 300,00 → 1.200,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $2,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $1,200.00
```

## 8. Art. 613-1.2.a) — «Tener treinta y dos años o menos en la fecha de devengo»

`completed_age <= 32` con la edad cumplida en `accrual_date`. Los cinco casos llevan la misma
inversión `$10,000.00`, la adquisición antes del 30-07-2011 a `true` y la renta en `$20,000.00`, así
que lo único que cambia el resultado es la edad: 900,00 con la circunstancia cumplida y 750,00 sin
ella.

| Nacimiento | Devengo | Edad | ¿≤ 32? | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `\|1995-01-01\|` | `\|2026-12-31\|` | 31 | sí (u − 1) | `$900.00` |
| `\|1994-01-01\|` | `\|2026-12-31\|` | 32 | sí (u) | `$900.00` |
| `\|1994-12-31\|` | `\|2026-12-31\|` | 32 (el mismo día) | sí | `$900.00` |
| `\|1993-01-01\|` | `\|2026-12-31\|` | 33 | no (u + 1) | `$750.00` |
| `\|1993-12-31\|` | `\|2026-12-31\|` | 33 (el mismo día) | no | `$750.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Age_31:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Age_31:
  # u − 1: 31 años cumplidos el 31-12-2026 → la letra a) se cumple → 9 % × 10.000,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Age_32:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Age_32:
  # u: «treinta y dos años o menos» incluye el valor exacto (ADR 003 §1.1).
  # 32 años cumplidos el 01-01-2026 → 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1994-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Age_32_On_Accrual_Day:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Age_32_On_Accrual_Day:
  # El aniversario cae en la fecha de devengo: los 32 años están cumplidos ese mismo día,
  # así que la circunstancia se cumple y el porcentaje es el 9 %.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1994-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Age_33:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Age_33:
  # u + 1: 33 años cumplidos y ninguna otra circunstancia del apartado 2 → 7,5 %.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1993-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Age_33_On_Accrual_Day:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Age_33_On_Accrual_Day:
  # Cumple los 33 justo el día del devengo: ya no está en el «o menos» de la letra a).
  # 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1993-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```

## 9. ADR 001 y `boundary_dates` — los nacidos el 29 de febrero en la frontera de 32 años

Para el aniversario de quien nace el 29 de febrero en un año no bisiesto, ADR 001 fija el 28 de
febrero: es la regla del art. 5.1 del Código Civil y la de `Fiscal_types.CompletedAge`. Los tres
casos usan la misma persona —nacida el `|1988-02-29|`— y la misma inversión `$10,000.00`, y los
devengos del 27 y del 28 de febrero de 2021 son fechas de fallecimiento (art. 13.2 LIRPF).

| Nacimiento | Devengo | Edad | ¿≤ 32? | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| `\|1988-02-29\|` | `\|2020-02-29\|` (bisiesto) | 32 | sí (u) | `$900.00` |
| `\|1988-02-29\|` | `\|2021-02-27\|` | 32 | sí | `$900.00` |
| `\|1988-02-29\|` | `\|2021-02-28\|` | 33 | no | `$750.00` |

El tercero es el que discrimina: si el aniversario se corriera al 1 de marzo en los años no
bisiestos, el 28-02-2021 tendría 32 años y la deducción sería 900,00 en vez de 750,00.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Leap_Day_Birth_At_32:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Leap_Day_Birth_At_32:
  # Nacido el 29-02-1988 y devengo en el 29-02-2020: cumple 32 exactamente ese día.
  # La letra a) se cumple → 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2020-02-29|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Leap_Day_Before_Anniversary:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Leap_Day_Before_Anniversary:
  # El día anterior al aniversario recortado: 2021-02-27, todavía 32 años → 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2021-02-27|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Leap_Day_Anniversary_Feb_28:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Leap_Day_Anniversary_Feb_28:
  # En 2021, año no bisiesto, el aniversario es el 28 de febrero (ADR 001): ese día
  # cumple 33 y sale del «o menos» de la letra a). 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2021-02-28|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```

## 10. Art. 613-1.2.b) — «ciento ochenta y tres días o más» en el paro

`>= 183`. Contribuyente nacido el `|1985-01-01|` (41 años), sin discapacidad y sin hijos en la
unidad familiar, para que la única circunstancia posible sea la del paro.

| Días en paro | ¿≥ 183? | Esperado |
| ---: | :--- | ---: |
| 182 | no (u − 1) | `$750.00` |
| 183 | sí (u) | `$900.00` |
| 184 | sí (u + 1) | `$900.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Unemployed_182:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Unemployed_182:
  # u − 1: 182 días no llegan a los 183 → 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 182
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Unemployed_183:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Unemployed_183:
  # u: «ciento ochenta y tres días o más» incluye el valor exacto → 9 %.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 183
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Unemployed_184:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Unemployed_184:
  # u + 1: 184 días siguen cumpliendo → 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 184
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```

## 11. Art. 613-1.2.c) — «un grado de discapacidad igual o superior al 65 %»

El *scope* recibe el grado resuelto en `Fiscal_types.DisabilityLevel`: `AtLeast65` es el 65 % o más
y `Between33And65` se queda por debajo.

| Grado | ¿≥ 65 %? | Esperado |
| :--- | :--- | ---: |
| `None` | no | `$750.00` |
| `Between33And65` | no | `$750.00` |
| `AtLeast65` | sí | `$900.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Disability_None:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Disability_None:
  # Sin discapacidad acreditada la letra c) no se cumple → 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Disability_Between33And65:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Disability_Between33And65:
  # Del 33 % al 64 % no llega al 65 %: la letra c) no se cumple → 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals Between33And65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Disability_AtLeast65:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Disability_AtLeast65:
  # «igual o superior al 65 %» es DisabilityLevel.AtLeast65 → 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals AtLeast65
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```

## 12. Art. 613-1.2.d) — «unidad familiar que incluya por lo menos un hijo»

El *scope* recibe el hecho ya resuelto a la fecha de devengo. La frontera es el propio booleano: con
un hijo la circunstancia se cumple, sin hijos no.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Family_With_Child:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Family_With_Child:
  # Unidad familiar con al menos un hijo a la fecha de devengo → letra d) cumplida
  # → 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals true
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Family_Without_Child:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Family_Without_Child:
  # Sin hijos en la unidad familiar la letra d) no se cumple → 7,5 % = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```

## 13. Art. 613-1.2, párrafo final — «no exceda de 30.000 euros»

`<=`. Los casos llevan la circunstancia de la edad cumplida (nacido el `|1996-06-15|`, 30 años el
31-12-2026) y la adquisición antes del 30-07-2011 a `true`, de modo que el único dato que cambia es
la renta. El último caso demuestra que estar por debajo del límite **no basta** para el 9 %: la
letra del apartado 2 sigue siendo necesaria.

| Renta menos mínimo | ¿≤ 30.000? | Porcentaje | Esperado |
| ---: | :--- | ---: | ---: |
| `$0.00` | sí (punto 0) | 9 % | `$900.00` |
| `$29,999.99` | sí (u − 0,01) | 9 % | `$900.00` |
| `$30,000.00` | sí (u) | 9 % | `$900.00` |
| `$30,000.01` | no (u + 0,01) | 7,5 % | `$750.00` |
| `$10,000.00` con 41 años y sin circunstancias | sí | 7,5 % | `$750.00` |
| `$30,000.01` con obras de `$2,000.00` | no | 7,5 % y 15 % | `$300.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Income_Zero:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Income_Zero:
  # Punto 0 de la frontera de renta: 0,00 no excede de 30.000 → el 9 % se mantiene y
  # 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Income_Under:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Income_Under:
  # u − 0,01: 29.999,99 no excede de 30.000 → 9 % × 10.000,00 = 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $29,999.99
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Income_At_Limit:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Income_At_Limit:
  # u: «no exceda de 30.000 euros» incluye el valor exacto (ADR 003 §1.1).
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  assertion result.primary_residence_investment_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Income_Over:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Income_Over:
  # u + 0,01: el céntimo de exceso deja el porcentaje en el 7,5 % general. La letra a)
  # se cumple, pero el párrafo final del apartado 2 lo frena: 750,00 y no 900,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Income_Limit_Not_Enough:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Income_Limit_Not_Enough:
  # Renta muy por debajo del límite y ninguna circunstancia del apartado 2: el
  # porcentaje sigue siendo el 7,5 % general. 7,5 % × 10.000,00 = 750,00.
  definition result.housing_investment_amounts_paid equals $10,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  assertion result.primary_residence_investment_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Income_Limit_Does_Not_Touch_Works:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Income_Limit_Does_Not_Touch_Works:
  # El párrafo final dice «para poder disfrutar de este porcentaje», y «este» es el 9 % del
  # apartado 2: el límite de 30.000 no alcanza al 15 % de las obras. Con la renta por encima
  # del límite y la inversión a cero: 7,5 % × 0,00 + 15 % × 2.000,00 = 300,00.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.disability_adaptation_works_amounts_paid equals $2,000.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $30,000.01
  assertion result.primary_residence_investment_deduction = $300.00
```

## 14. Art. 613-1 — evidencia `negative_money`

Cantidades satisfechas negativas: dato fuera del dominio del llamador (ADR 003 §4.4) y deducción
acotada en `$0` porque una minoración en cuota no puede ser negativa (ADR 003 §4.1). El caso de las
obras aísla la rama del 15 %, que es la que podría devolver un importe negativo sin pasar por la
base de la inversión.

| Caso | Inversión | Obras | Cálculo | Esperado |
| :--- | ---: | ---: | :--- | ---: |
| inversión negativa | `-$1,000.00` | `$0.00` | 7,5 % × (−1.000,00) = −75,00 | `$0.00` |
| obras negativas | `$0.00` | `-$500.00` | 15 % × (−500,00) = −75,00 | `$0.00` |
| inversión negativa mínima | `-$0.01` | `$0.00` | 7,5 % × (−0,01) = −0,00075 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Negative_Investment:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Negative_Investment:
  # Inversión negativa en la rama general: 7,5 % × (−1.000,00) = −75,00, acotado a 0.
  definition result.housing_investment_amounts_paid equals -$1,000.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Negative_Works:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Negative_Works:
  # Obras negativas con la base de la inversión a cero: 15 % × (−500,00) = −75,00, acotado.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.disability_adaptation_works_amounts_paid equals -$500.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Negative_One_Cent_Investment:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Negative_One_Cent_Investment:
  # El negativo más pequeño del tipo: 7,5 % × (−0,01) = −0,00075, acotado a 0.
  definition result.housing_investment_amounts_paid equals -$0.01
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $0.00
```

## 15. Redondeo único de la suma de los dos sumandos

`rounding_notes` del ticket y ADR 003 §3.c.1: los dos productos se componen en `decimal` y se suman
en `decimal`; la conversión a `money` se hace una sola vez. El primer caso es el que discrimina:
9 % × 1.000,50 = 90,045 y 15 % × 1.000,10 = 150,015, cuya suma es **240,06 exactos**; redondeando
cada sumando por separado saldría 90,05 + 150,02 = 240,07.

| Caso | Inversión | Obras | Sumandos en decimal | Suma | Esperado |
| :--- | ---: | ---: | :--- | ---: | ---: |
| suma exacta con 9 % | `$1,000.50` | `$1,000.10` | 90,045 + 150,015 | 240,06 | `$240.06` |
| empate en el 15 % | `$0.00` | `$1,000.10` | 0 + 150,015 | 150,015 → 150,02 | `$150.02` |
| empate en el 7,5 % | `$1,001.00` | `$0.00` | 75,075 + 0 | 75,075 → 75,08 | `$75.08` |
| empate en el 9 % | `$1,000.50` | `$0.00` | 90,045 + 0 | 90,045 → 90,05 | `$90.05` |

Los tres empates caen exactamente en el medio céntimo y se resuelven alejándose de cero (ADR 003 §3
y `src/core/fiscal_types.catala_en.md` §4), que es la única convención de redondeo que el repositorio
fija con tests; no hay regla de la AEAT en `sources/` y no se inventa (ADR 001, «Redondeos»).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Single_Rounding_Sum:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Single_Rounding_Sum:
  # 9 % × 1.000,50 = 90,045 y 15 % × 1.000,10 = 150,015; la suma es 240,06 exactos con un
  # solo redondeo. Redondeando cada sumando antes de sumar saldría 240,07.
  definition result.housing_investment_amounts_paid equals $1,000.50
  definition result.disability_adaptation_works_amounts_paid equals $1,000.10
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $240.06
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Rounding_Tie_At_15:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Rounding_Tie_At_15:
  # 15 % × 1.000,10 = 150,015: empate exacto en el medio céntimo → 150,02.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.disability_adaptation_works_amounts_paid equals $1,000.10
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $150.02
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Rounding_Tie_At_75:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Rounding_Tie_At_75:
  # 7,5 % × 1.001,00 = 75,075: empate exacto en el medio céntimo → 75,08.
  definition result.housing_investment_amounts_paid equals $1,001.00
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals false
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $75.08
```
```catala
#[test]
declaration scope Test_Oracle_Catalonia_Art613_1_Rounding_Tie_At_9:
  output result scope Catalonia_housing_deductions.CataloniaPrimaryResidenceInvestmentDeduction
scope Test_Oracle_Catalonia_Art613_1_Rounding_Tie_At_9:
  # 9 % × 1.000,50 = 90,045: empate exacto en el medio céntimo → 90,05.
  definition result.housing_investment_amounts_paid equals $1,000.50
  definition result.disability_adaptation_works_amounts_paid equals $0.00
  definition result.acquisition_or_payments_before_30_july_2011 equals true
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.days_registered_as_unemployed equals 0
  definition result.disability_level equals None
  definition result.family_unit_includes_at_least_one_child equals false
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  assertion result.primary_residence_investment_deduction = $90.05
```

## 16. Precondiciones que no se prueban (fuera del dominio del llamador)

Estos supuestos no se afirman con `#[test]` porque el texto no los regula y ADR 003 §4.4 los deja
como error de quien llama:

1. **Renta negativa.** Un `taxpayer_income_minus_allowance` menor que cero no existe en un
   contribuyente real: el mínimo personal y familiar se aplica solo sobre la parte positiva de la
   base (arts. 50.3 y 56.2 LIRPF, con la lectura de ADR 003 §4.1) y el resultado no puede ser
   negativo. Los casos de §13 usan el punto `0` y no un importe negativo.
2. **Vivienda adquirida después del 30-07-2011 sin derecho al régimen transitorio.** El apartado 1
   del art. 613-1 presupone que el contribuyente está «en el régimen transitorio de la deducción por
   inversión en la vivienda habitual» de la disposición transitoria decimoctava LIRPF; el *scope* no
   lo comprueba y el booleano solo distingue el 9 % del 7,5 %.
3. **Reparto de las cantidades entre las dos bases.** Qué parte de lo satisfecho es inversión y qué
   parte son obras de adecuación lo decide el llamador con los justificantes; el *scope* no repara
   en que la misma cantidad entre por las dos entradas.
4. **Recuperación de deducciones por vivienda de ejercicios anteriores.** No está en los dos
   artículos del ticket.

## 17. Recapitulación de los escenarios

| Sección | Artículo | Escenarios |
| :--- | :--- | ---: |
| §2 | 612-4.2 base máxima de 9.040 | 5 |
| §3 | 612-4.1 el 1,5 % y el medio céntimo | 6 |
| §4 | 612-4 `negative_money` | 2 |
| §5 | 613-1.1.a) el 7,5 % general | 2 |
| §6 | 613-1.1.b) el 15 % con base propia | 3 |
| §7 | 613-1.2 el 9 % sustituye al 7,5 % | 3 |
| §8 | 613-1.2.a) 32 años | 5 |
| §9 | ADR 001, 29 de febrero (`boundary_dates`) | 3 |
| §10 | 613-1.2.b) 183 días | 3 |
| §11 | 613-1.2.c) 65 % | 3 |
| §12 | 613-1.2.d) hijo en la unidad familiar | 2 |
| §13 | 613-1.2 párrafo final, 30.000 euros | 6 |
| §14 | 613-1 `negative_money` | 3 |
| §15 | Redondeo único de la suma | 4 |
| **Total** | | **50** |

Cada frontera de dinero lleva los puntos `u − 0,01`, `u` y `u + 0,01` escritos en el nombre o en el
comentario del caso, para que `scripts/check_boundaries.py` los cruce con los umbrales del backlog:
la base de 9.040 en §2.1-§2.3 y la renta de 30.000 en §13.2-§13.4, más el punto `0` de las dos
(§3.1 y §13.1). Los cuatro porcentajes (1,5 %, 7,5 %, 15 % y 9 %) no se prueban como `u ± 0,01`
porque no son importes: se prueban cambiando de rama con la misma base (§5 frente a §7) y con el
tope que cada uno agota (§2 y §15). Los umbrales de edad y de días se prueban en sus valores enteros
contiguos (31/32/33 en §8 y 182/183/184 en §10). Ninguno de los dos artículos contiene una escala
autonómica ni listas de entrada, así que las clases `empty_and_singleton_list` y `zero_divisor` no se
declaran en este ticket y la coherencia de la columna «cuota íntegra» de una tabla de escala es del
ticket W2-CT-01 (`test_catalonia_scale_oracle.catala_en.md`).
