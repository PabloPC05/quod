> Using CastileLaMancha_investment_deductions

# Tests (Oracle) — W2-CM-12 Deducciones por inversión en acciones o participaciones y en entidades de la economía social (arts. 12 sexies y 12 septies)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de Castilla-La Mancha (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, norma
`BOE-A-2014-1368`, commit `48d5294f256160c6c3bca73b014a17696f623da0`), artículos 12 sexies y 12
septies, líneas 553-580 y 583-608. No se ha leído ni ejecutado el módulo del Coder ni sus tests: si
un caso falla, el hallazgo es que la implementación (o la `catala-metadata` congelada) no reproduce
el BOE, y se escala con el cierre JSON.

El ticket tiene **dos scopes simétricos**, uno por artículo. Los dos reciben una única cantidad
invertida (`money`) y una puerta booleana de requisitos acreditados, y los dos publican una sola
deducción (`money`): el **20 por ciento** de lo invertido, con un **tope de 4.000 euros** y suelo en
`$0`. La estructura es idéntica a propósito, y por eso cada frontera se prueba **dos veces**, una por
scope y con importes distintos, para que un error de copia en uno de los dos no quede oculto por el
otro.

**Este fichero no contiene casos de escala autonómica ni de cadena de excepciones.** Ninguno de los
dos artículos tiene tabla de tramos, columna «Cuota íntegra» ni dos supuestos en prelación: el
art. 12 sexies es un porcentaje con tope y una puerta de requisitos, y el art. 12 septies es el
mismo esquema. La escala del art. 13 bis es el ticket W2-CM-01 y la incompatibilidad del art. 12
septies.4 es una regla entre deducciones, no una `exception` dentro de un scope (ADR 004 §2).

## Texto de partida (cita literal)

- Art. 12 sexies.1: «Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica
  del 20 por ciento de las cantidades invertidas durante el ejercicio por la adquisición de acciones
  o participaciones sociales, como consecuencia de acuerdos de constitución de sociedades o de
  ampliación de capital en las sociedades mercantiles que revistan la forma de Sociedad Anónima,
  Sociedad de Responsabilidad Limitada, Sociedad Anónima Laboral, Sociedad de Responsabilidad
  Limitada Laboral o Sociedad Cooperativa.»
- Art. 12 sexies.1, párrafo segundo: «El límite de deducción aplicable será de 4.000 euros anuales.»
- Art. 12 sexies.2: «Para la aplicación de la deducción deberán cumplirse los siguientes
  requisitos:»
- Art. 12 sexies.2.a): «Que, como consecuencia de la participación adquirida por el contribuyente,
  computada junto con la que posean de la misma entidad su cónyuge o personas unidas al
  contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad
  hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del
  40 por ciento del total del capital social de la entidad o de sus derechos de voto.»
- Art. 12 septies.1: «Los contribuyentes podrán aplicar una deducción de la cuota íntegra autonómica
  del 20 por ciento de las cantidades invertidas durante el periodo impositivo en las aportaciones
  realizadas con la finalidad de ser socio en entidades que formen parte de la economía social a que
  se refiere el apartado siguiente. El importe máximo de esta deducción es de 4.000 euros.»
- Art. 12 septies.2.1: «La participación alcanzada por el contribuyente, computada junto con las del
  cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por
  consanguinidad o afinidad hasta el tercer grado incluido, no podrá ser superior al 40 por ciento
  del capital de la entidad objeto de la inversión o de sus derechos de voto.»
- Art. 12 septies.4: «Esta deducción será incompatible, para las mismas inversiones, con la regulada
  en el artículo 12 sexies.»

## Regla única de cálculo y cuentas a mano

La cadena legal es **un solo producto** por el coeficiente del 20 % y **un solo tope** después:
`20 %` es `0.20` en `decimal` (ADR 003 §3.a), el producto se arrastra en `decimal` y se convierte a
`money` una sola vez, y el tope de 4.000 euros se aplica sobre el producto exacto, antes de redondear
(ADR 003 §3.c.1 y §3.d.1, nota de redondeo de la `catala-metadata` congelada). La conversión final
redondea al céntimo más próximo **alejándose de cero** (ADR 003 §3.d.4), no trunca.

Con una cantidad en céntimos enteros, el 20 % nunca cae en la mitad exacta de un céntimo —la parte
fraccionaria del producto en céntimos solo puede ser 0, 0,2, 0,4, 0,6 u 0,8—, así que **ningún caso
de este fichero depende de un empate de redondeo**: los de céntimo discriminan redondeo frente a
truncamiento sin más. Se descarta aquí un valor heredado del módulo andaluz: el reparto `4.000 ÷ 0,20`
se escribe con su resultado exacto, `20.000,00`.

| Cantidad invertida | Cuenta (20 %) | Tope de 4.000,00 | `money` |
| :--- | :--- | :--- | ---: |
| $0.00 | 0,00 | — | $0.00 |
| $0.01 | 0,002 → 0,00 | — | $0.00 |
| $0.05 | 0,010 | — | $0.01 |
| $100.00 | 20,00 | — | $20.00 |
| $3,000.00 | 600,00 | — | $600.00 |
| $10,000.00 | 2.000,00 | — | $2,000.00 |
| $12,345.62 | 2.469,124 → 2.469,12 | — | $2,469.12 |
| $12,345.68 | 2.469,136 → 2.469,14 | — | $2,469.14 |
| $19,999.95 | 3.999,99 | — | $3,999.99 |
| $19,999.99 | 3.999,998 → 4.000,00 | — | $4,000.00 |
| $20,000.00 | 4.000,00 exacto | no recorta | $4,000.00 |
| $20,000.01 | 4.000,002 | recorta 0,002 | $4,000.00 |
| $20,000.05 | 4.000,01 | recorta 0,01 | $4,000.00 |
| $100,000.00 | 20.000,00 | recorta 16.000,00 | $4,000.00 |
| $250,000.00 | 50.000,00 | recorta 46.000,00 | $4,000.00 |
| $1,000,000.00 | 200.000,00 | recorta 196.000,00 | $4,000.00 |
| -$0.01 | -0,002 → 0,00 | — | $0.00 |
| -$1,000.00 | -200,00 | — | $0.00 |
| -$5,000.00 | -1.000,00 | — | $0.00 |
| -$50,000.00 | -10.000,00 | — | $0.00 |
| -$100,000.00 | -20.000,00 | — | $0.00 |

Con la puerta de requisitos en `false` la deducción es `$0.00` **sea cual sea la cantidad**, incluida
la que sin la puerta daría el tope: el art. 12 sexies.2 («Para la aplicación de la deducción deberán
cumplirse los siguientes requisitos») y el art. 12 septies.2 («La aplicación de esta deducción está
sujeta al cumplimiento de los requisitos y condiciones siguientes») subordinan la deducción entera,
no una parte de su cuantía.

**Los umbrales del ticket y dónde viven.** El `20 %` es el coeficiente de los dos apartados 1 y su
frontera se escribe en la cantidad que lo activa, `4.000 ÷ 0,20 = 20.000,00`: se prueba en
`$19,999.99`, `$20,000.00` y `$20,000.01`, más `$19,999.95` (el último céntimo de deducción que no
llega al tope) y `$20,000.05` (el primero que lo supera en un céntimo exacto de deducción). El `40 %`
—del art. 12 sexies.2.a) y del art. 12 septies.2.1— **no llega al scope**: la `catala-metadata`
congelada resume los requisitos en el booleano `investment_requirements_met` (ADR 003 §4.2, el
llamador acredita el hecho), así que sus `u - 0.01`, `u` y `u + 0.01` no son alcanzables y se
prueban las dos ramas del booleano. La lectura literal que el llamador debe aplicar queda anotada en
el cierre JSON: el art. 12 sexies.2.a) prohíbe poseer «más del 40 por ciento» —el 40 % exacto no la
incumple— y el art. 12 septies.2.1 prohíbe una participación «superior al 40 por ciento», con el
mismo resultado en el límite.

**Clases de entrada.** La única clase declarada por el ticket es `negative_money`, y se cubre con
importes negativos literales en los dos scopes, en las tres magnitudes del rango negativo (`-$0.01`,
`-$1,000.00` y `-$100,000.00`) y con la puerta en las dos posiciones. `zero_divisor`,
`empty_and_singleton_list` y `boundary_dates` no aplican: la interfaz congelada no tiene divisores,
listas ni fechas que el scope reciba. El `$0` del importe se prueba en `$0.00` y en `$0.01`.

**Lo que el contrato no puede devolver y por eso no se prueba.** Los apartados 3 de los dos
artículos (integración en la cuota íntegra del ejercicio del incumplimiento, con intereses de
demora) son una regularización de ejercicios anteriores: no hay `input` de deducciones practicadas
en años previos ni de intereses en la `catala-metadata` congelada, y el scope no publica ningún
importe de regularización. Queda anotado como duda en el cierre JSON, no como caso.

## 1. Art. 12 sexies — `CastileLaManchaCompanySharesInvestmentDeduction`

### 1.1 El 20 por ciento de lo invertido

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Zero_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Zero_Amount:
  # Art. 12 sexies.1: sin cantidad invertida no hay base de la deducción. `$0` del importe.
  definition result.shares_investment_amounts equals $0.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_One_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_One_Cent:
  # Art. 12 sexies.1: 0,01 × 0,20 = 0,002 euros, que al céntimo más próximo es 0,00.
  definition result.shares_investment_amounts equals $0.01
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_First_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_First_Cent:
  # Art. 12 sexies.1: el primer céntimo de deducción aparece con 0,05 invertidos: 0,05 × 0,20 =
  # 0,01 exacto. Fija que la clase `negative_money` no arrastra un suelo que se coma el importe.
  definition result.shares_investment_amounts equals $0.05
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_One_Hundred:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_One_Hundred:
  # Art. 12 sexies.1: 100,00 × 20 % = 20,00. El 20 % se aplica sobre la cantidad, no sobre el tope.
  definition result.shares_investment_amounts equals $100.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Ten_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Ten_Thousand:
  # Art. 12 sexies.1: 10.000,00 × 20 % = 2.000,00, por debajo del tope de 4.000 euros.
  definition result.shares_investment_amounts equals $10,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Round_Down:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Round_Down:
  # Art. 12 sexies.1 y ADR 003 §3.d.4: 12.345,62 × 20 % = 2.469,124 → 2.469,12, hacia el céntimo
  # más próximo.
  definition result.shares_investment_amounts equals $12,345.62
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $2,469.12
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Round_Up:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Round_Up:
  # Art. 12 sexies.1 y ADR 003 §3.d.4: 12.345,68 × 20 % = 2.469,136 → 2.469,14. El caso separa el
  # redondeo del truncamiento (que daría 2.469,13) sin empate de medio céntimo.
  definition result.shares_investment_amounts equals $12,345.68
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $2,469.14
```

### 1.2 La frontera del tope de 4.000 euros del art. 12 sexies.1

El tope se alcanza con `4.000 ÷ 0,20 = 20.000,00` invertidos. Los tres puntos obligatorios son
`$19,999.99`, `$20,000.00` y `$20,000.01`, y se añaden las dos versiones en céntimos exactos de
deducción —`$19,999.95` da 3.999,99 y `$20,000.05` da 4.000,01 antes del tope— para que el límite se
vea por los dos lados sin depender del redondeo.

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Below_Cents:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Below_Cents:
  # Art. 12 sexies.1: 19.999,95 × 20 % = 3.999,99, el último producto que queda por debajo del
  # límite de 4.000 euros anuales en un céntimo exacto de deducción.
  definition result.shares_investment_amounts equals $19,999.95
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Minus_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Minus_Cent:
  # Frontera u - 0,01 del tope, con u = 20.000,00: 19.999,99 × 20 % = 3.999,998, que al céntimo
  # más próximo es 4.000,00; el tope no recorta nada.
  definition result.shares_investment_amounts equals $19,999.99
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_At_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_At_Threshold:
  # Frontera u del tope: 20.000,00 × 20 % = 4.000,00 exacto, que es exactamente «el límite de
  # deducción aplicable» del art. 12 sexies.1, párrafo segundo: el límite se aplica en su valor
  # exacto sin merma.
  definition result.shares_investment_amounts equals $20,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Plus_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Plus_Cent:
  # Frontera u + 0,01 del tope: 20.000,01 × 20 % = 4.000,002, que el límite recorta a 4.000,00. El
  # tope se aplica sobre el producto exacto en `decimal` y no sobre un producto ya redondeado
  # (ADR 003 §3.c.1): redondear primero daría 4.000,00 igualmente, pero acotar en `money` antes de
  # redondear es lo que el caso siguiente separa.
  definition result.shares_investment_amounts equals $20,000.01
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Above_Cents:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Above_Cents:
  # Art. 12 sexies.1: 20.000,05 × 20 % = 4.000,01, el primer producto que supera el límite en un
  # céntimo exacto de deducción, y la deducción se queda en 4.000,00.
  definition result.shares_investment_amounts equals $20,000.05
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Far_Above:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Far_Above:
  # Art. 12 sexies.1: 100.000,00 × 20 % = 20.000,00 y el límite deja 4.000,00. El tope es del
  # contribuyente y del ejercicio, no una fracción de la inversión.
  definition result.shares_investment_amounts equals $100,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Million:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies1_Cap_Million:
  # Art. 12 sexies.1: 1.000.000,00 × 20 % = 200.000,00 → 4.000,00. El tope no escala ni se
  # prorratea con la inversión.
  definition result.shares_investment_amounts equals $1,000,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $4,000.00
```

### 1.3 La puerta de requisitos del art. 12 sexies.2

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Cap_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Cap_Amount:
  # Art. 12 sexies.2: «Para la aplicación de la deducción deberán cumplirse los siguientes
  # requisitos». Con 100.000,00 invertidos y los requisitos incumplidos la deducción es 0,00
  # aunque sin la puerta daría el tope entero.
  definition result.shares_investment_amounts equals $100,000.00
  definition result.investment_requirements_met equals false
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Small_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Small_Amount:
  # Art. 12 sexies.2: el incumplimiento anula también la deducción pequeña, la que no toca el
  # tope: 10.000,00 daría 2.000,00 con los requisitos cumplidos y da 0,00 sin ellos.
  definition result.shares_investment_amounts equals $10,000.00
  definition result.investment_requirements_met equals false
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Cap_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Cap_Threshold:
  # Art. 12 sexies.2: en la frontera exacta del tope (20.000,00) la puerta sigue mandando y la
  # deducción es 0,00, no 4.000,00. El orden tope/puerta no cambia el resultado, pero deja fijado
  # que la puerta no es un sumando que se reste después.
  definition result.shares_investment_amounts equals $20,000.00
  definition result.investment_requirements_met equals false
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Zero_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Art121Sexies2_Requirements_False_Zero_Amount:
  # Art. 12 sexies.2 con cantidad cero: sin inversión y sin requisitos la deducción es 0,00. Las
  # dos vías del cero coinciden y el caso no depende del orden de la puerta y del suelo.
  definition result.shares_investment_amounts equals $0.00
  definition result.investment_requirements_met equals false
  assertion result.company_shares_investment_deduction = $0.00
```

### 1.4 Clase `negative_money` — el suelo en `$0` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Negative_Minus_One_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Negative_Minus_One_Cent:
  # Clase `negative_money`, magnitud mínima: -0,01 × 20 % = -0,002, que ni siquiera llega a un
  # céntimo negativo; la deducción es 0,00.
  definition result.shares_investment_amounts equals -$0.01
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Negative_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Negative_Thousand:
  # Clase `negative_money`: -1.000,00 × 20 % = -200,00 y una deducción en cuota nunca es negativa
  # (ADR 003 §4.1: el suelo en `$0` es de toda deducción).
  definition result.shares_investment_amounts equals -$1,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Negative_Five_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Negative_Five_Thousand:
  # Clase `negative_money`: -5.000,00 × 20 % = -1.000,00 → 0,00.
  definition result.shares_investment_amounts equals -$5,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Negative_Hundred_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Negative_Hundred_Thousand:
  # Clase `negative_money`: -100.000,00 × 20 % = -20.000,00; su valor absoluto supera el tope de
  # 4.000 euros, así que el caso separa el suelo del tope: el tope no puede rescatar un negativo.
  definition result.shares_investment_amounts equals -$100,000.00
  definition result.investment_requirements_met equals true
  assertion result.company_shares_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Sexies_Negative_With_Requirements_False:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaCompanySharesInvestmentDeduction
scope Test_Oracle_W2CM12_Sexies_Negative_With_Requirements_False:
  # Clase `negative_money` con la puerta cerrada: -1.000,00 y los requisitos incumplidos dan 0,00
  # por las dos vías a la vez.
  definition result.shares_investment_amounts equals -$1,000.00
  definition result.investment_requirements_met equals false
  assertion result.company_shares_investment_deduction = $0.00
```

## 2. Art. 12 septies — `CastileLaManchaSocialEconomyInvestmentDeduction`

Misma estructura y mismos umbrales que el art. 12 sexies, con importes de prueba distintos para que
un error de copia entre los dos scopes no quede cubierto por el otro. El apartado 1 dice «El importe
máximo de esta deducción es de 4.000 euros» —tope de la **deducción**, no de la aportación— y el
apartado 2.2.c) exige «una persona ocupada con contrato laboral y a jornada completa», que es un
requisito acreditado del llamador en el booleano.

### 2.1 El 20 por ciento de las aportaciones

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Zero_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Zero_Amount:
  # Art. 12 septies.1: sin aportación no hay deducción. `$0` del importe.
  definition result.social_economy_investment_amounts equals $0.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_One_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_One_Cent:
  # Art. 12 septies.1: 0,01 × 20 % = 0,002 → 0,00 al céntimo más próximo.
  definition result.social_economy_investment_amounts equals $0.01
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_First_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_First_Cent:
  # Art. 12 septies.1: 0,05 × 20 % = 0,01 exacto, primer céntimo alcanzable.
  definition result.social_economy_investment_amounts equals $0.05
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_One_Hundred:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_One_Hundred:
  # Art. 12 septies.1: 100,00 × 20 % = 20,00.
  definition result.social_economy_investment_amounts equals $100.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Three_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Three_Thousand:
  # Art. 12 septies.1: 3.000,00 × 20 % = 600,00, por debajo del máximo de 4.000 euros.
  definition result.social_economy_investment_amounts equals $3,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Round_Up:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Round_Up:
  # Art. 12 septies.1 y ADR 003 §3.d.4: 12.345,68 × 20 % = 2.469,136 → 2.469,14; truncar daría
  # 2.469,13.
  definition result.social_economy_investment_amounts equals $12,345.68
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $2,469.14
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Round_Down:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Round_Down:
  # Art. 12 septies.1 y ADR 003 §3.d.4: 12.345,62 × 20 % = 2.469,124 → 2.469,12.
  definition result.social_economy_investment_amounts equals $12,345.62
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $2,469.12
```

### 2.2 La frontera del máximo de 4.000 euros del art. 12 septies.1

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Below_Cents:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Below_Cents:
  # Art. 12 septies.1: 19.999,95 × 20 % = 3.999,99, último producto por debajo del máximo de
  # 4.000 euros en un céntimo exacto de deducción.
  definition result.social_economy_investment_amounts equals $19,999.95
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Minus_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Minus_Cent:
  # Frontera u - 0,01 del máximo, con u = 20.000,00: 19.999,99 × 20 % = 3.999,998 → 4.000,00, sin
  # recorte.
  definition result.social_economy_investment_amounts equals $19,999.99
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_At_Threshold:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_At_Threshold:
  # Frontera u del máximo: 20.000,00 × 20 % = 4.000,00 exacto, «el importe máximo de esta
  # deducción» del art. 12 septies.1 aplicado en su valor exacto.
  definition result.social_economy_investment_amounts equals $20,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Plus_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Plus_Cent:
  # Frontera u + 0,01 del máximo: 20.000,01 × 20 % = 4.000,002, recortado a 4.000,00. El máximo se
  # aplica sobre el producto exacto en `decimal` (ADR 003 §3.c.1).
  definition result.social_economy_investment_amounts equals $20,000.01
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Above_Cents:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Above_Cents:
  # Art. 12 septies.1: 20.000,05 × 20 % = 4.000,01, primer producto que supera el máximo en un
  # céntimo exacto de deducción → 4.000,00.
  definition result.social_economy_investment_amounts equals $20,000.05
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Quarter_Million:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies1_Cap_Quarter_Million:
  # Art. 12 septies.1: 250.000,00 × 20 % = 50.000,00 → 4.000,00.
  definition result.social_economy_investment_amounts equals $250,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```

### 2.3 La puerta de requisitos del art. 12 septies.2

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies2_Requirements_False_Cap_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies2_Requirements_False_Cap_Amount:
  # Art. 12 septies.2: «La aplicación de esta deducción está sujeta al cumplimiento de los
  # requisitos y condiciones siguientes». 100.000,00 aportados sin cumplirlos dan 0,00 y no el
  # máximo de 4.000 euros.
  definition result.social_economy_investment_amounts equals $100,000.00
  definition result.investment_requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies2_Requirements_False_Small_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies2_Requirements_False_Small_Amount:
  # Art. 12 septies.2: 5.000,00 darían 1.000,00 con los requisitos cumplidos y dan 0,00 sin ellos.
  definition result.social_economy_investment_amounts equals $5,000.00
  definition result.investment_requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Art122Septies2_Requirements_False_Zero_Amount:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Art122Septies2_Requirements_False_Zero_Amount:
  # Art. 12 septies.2 con cantidad cero: 0,00 por las dos vías.
  definition result.social_economy_investment_amounts equals $0.00
  definition result.investment_requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```

### 2.4 Clase `negative_money` — el suelo en `$0` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Negative_Minus_One_Cent:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Negative_Minus_One_Cent:
  # Clase `negative_money`, magnitud mínima: -0,01 × 20 % = -0,002 → 0,00.
  definition result.social_economy_investment_amounts equals -$0.01
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Negative_Five_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Negative_Five_Thousand:
  # Clase `negative_money`: -5.000,00 × 20 % = -1.000,00 → 0,00 (ADR 003 §4.1).
  definition result.social_economy_investment_amounts equals -$5,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Negative_Hundred_Thousand:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Negative_Hundred_Thousand:
  # Clase `negative_money`: -100.000,00 × 20 % = -20.000,00; en valor absoluto supera el máximo de
  # 4.000 euros y aun así la deducción no puede ser negativa ni positiva: 0,00.
  definition result.social_economy_investment_amounts equals -$100,000.00
  definition result.investment_requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2CM12_Septies_Negative_With_Requirements_False:
  output result scope CastileLaMancha_investment_deductions.CastileLaManchaSocialEconomyInvestmentDeduction
scope Test_Oracle_W2CM12_Septies_Negative_With_Requirements_False:
  # Clase `negative_money` con la puerta cerrada: -50.000,00 y los requisitos incumplidos dan 0,00.
  definition result.social_economy_investment_amounts equals -$50,000.00
  definition result.investment_requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```

## 3. Simetría de los dos artículos

Los dos scopes publican la misma cuantía para la misma cantidad invertida, porque los dos apartados 1
fijan el mismo 20 por ciento y el mismo máximo de 4.000 euros. Un caso de cada scope por separado no
lo demuestra —los tests de este fichero son independientes y no pueden instanciar dos scopes a la
vez—, así que la simetría se fija por pareja de escenarios con el mismo importe y el comentario de
cada uno: `$100.00` da `$20.00` (secciones 1.1 y 2.1), `$12,345.68` da `$2,469.14` (1.1 y 2.1),
`$19,999.95` da `$3,999.99` (1.2 y 2.2), `$20,000.00` da `$4,000.00` (1.2 y 2.2) y
`-$5,000.00` da `$0.00` (1.4 y 2.4). Si los dos artículos se modelan con topes distintos o con
coeficientes distintos en uno de los dos scopes, alguna de las cinco parejas falla.
