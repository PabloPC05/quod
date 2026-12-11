> Using Madrid_mortgage_interest_deductions

# Tests (Oracle) — W2-M-12 Deducción por el incremento de los costes de la financiación ajena de la vivienda habitual (art. 10) y por intereses de préstamos de jóvenes menores de treinta años (art. 12)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 10, 12 y 18.2.
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es
que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el
cierre JSON, no se ajusta el caso.

## Texto de partida (cita literal)

- Art. 10.1, párrafo primero: «Los contribuyentes que satisfagan sumas en concepto de intereses
  derivados de un préstamo hipotecario constituido para la adquisición de la vivienda habitual
  podrán aplicar una deducción por el incremento de los costes financieros derivado de la variación
  de los tipos de interés.»
- Art. 10.1, párrafo segundo: «Serán requisitos necesarios para la aplicación de esta deducción que
  la adquisición de la vivienda habitual se realice mediante un préstamo hipotecario concertado con
  entidad financiera a tipo de interés variable y se haya efectuado antes del inicio del período
  impositivo y que, en el momento de aplicar la deducción, el inmueble siga teniendo la
  consideración de vivienda habitual del contribuyente.»
- Art. 10.2: «La deducción a practicar será el resultado de aplicar el porcentaje de deducción del
  25 por ciento sobre el exceso correspondiente a los intereses satisfechos en el período
  impositivo, según las condiciones particulares del préstamo hipotecario, sobre los intereses que
  se hubieran satisfecho en el período impositivo si se hubiera aplicado a las citadas condiciones,
  en ese ejercicio, el euríbor correspondiente al mes de diciembre de 2022, con el límite de 300
  euros anuales.»
- Art. 10.3: «Sólo tendrán derecho a la aplicación de la deducción los contribuyentes que hayan
  adquirido una vivienda cuyo precio de adquisición, sin considerar los gastos y tributos
  inherentes a la adquisición, sea igual o inferior a 390.000,00 euros.»
- Art. 10.4: «Esta deducción es incompatible con la deducción que regula el artículo 12.»
- Art. 12.1: «Los contribuyentes menores de treinta años podrán deducirse el 25 por ciento de los
  intereses satisfechos durante el período impositivo por préstamos hipotecarios obtenidos para la
  adquisición de su vivienda habitual, con el límite máximo de deducción de 1.031 euros anuales.»
- Art. 12.2: «La deducción resultará aplicable por los intereses satisfechos hasta el mes anterior a
  aquel en que el contribuyente cumpla los treinta años de edad.»
- Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible,
  entendiendo como tal la suma de la base imponible general y la del ahorro, junto con la
  correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros
  resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar.»

## Cuentas a mano

### Estructura aritmética de los dos *scopes*

Ninguno de los dos artículos tiene escala ni tramos: cada *scope* es **una diferencia o un
producto y un tope**. No hay dos operaciones encadenadas sobre `money`, así que la regla de
redondeo único (ADR 003 §3.d.1 y ADR 004 §7) se cumple calculando la magnitud en `decimal` y
convirtiendo a `money` una sola vez, con redondeo al céntimo más próximo y **mitad al alza**
(ADR 003 §3.d.4).

1. **Art. 10.** El «exceso» del art. 10.2 es una **diferencia de dos importes** que el BOE nombra
   (intereses satisfechos menos intereses al euríbor de diciembre de 2022): es una resta de dos
   `money` y por tanto exacta, sin redondeo (ADR 003 §3.b). Sobre ese exceso se aplica un único
   producto del 25 % y un tope de 300 euros anuales. El exceso puede ser negativo —el euríbor de
   referencia superior al tipo pactado— y entonces no hay deducción: el suelo en `$0` de toda
   deducción en cuota (ADR 003 §4.1).
   `deducción = min(25 % × max($0, intereses − intereses_euríbor), 300,00)`, con el 25 % y el tope
   en `decimal` y una sola conversión a `money` al final.
2. **Art. 12.** Un único producto del 25 % sobre los intereses satisfechos y el tope de 1.031 euros
   anuales, con el mismo suelo en `$0`.
   `deducción = min(25 % × max($0, intereses), 1.031,00)`.

### Umbral `u` de cada tope, en la magnitud de entrada

| Tope del BOE | Se aplica a | Umbral en la entrada | Comprobación |
| ---: | :--- | ---: | :--- |
| 300,00 anuales | 25 % del exceso (art. 10.2) | exceso de **1.200,00** | 1.200,00 × 0,25 = 300,00 y 300,00 ÷ 0,25 = 1.200,00 |
| 1.031,00 anuales | 25 % de los intereses (art. 12.1) | intereses de **4.124,00** | 4.124,00 × 0,25 = 1.031,00 y 1.031,00 ÷ 0,25 = 4.124,00 |
| precio de 390.000,00 | precio de adquisición (art. 10.3) | el propio precio | «igual o inferior» es `<=` (ADR 003 §1.1) |
| 25 % | coeficiente de los dos artículos | no varía | un solo producto, sin escalones |
| 30 años | edad del art. 12.1 | 30 cumplidos | «menor de N años» es `< N` (ADR 003 §1.1) |

Los umbrales del backlog son, por tanto, los cinco: `$300.00`, `$390,000.00`, `$1,031.00`, 25 % y
30 años. Los cuatro puntos de frontera (`0`, `u−0,01`, `u`, `u+0,01`) se prueban en la magnitud de
entrada de cada uno —el exceso en el tope de 300, los intereses en el de 1.031 y el precio en el
del art. 10.3— y en la edad con `u−1`, `u` y `u+1`, porque la edad es un entero (ADR 003 §1.2.4).

### Art. 10 — tope de 300 euros, con el precio y el límite de base imponible cumplidos

El euríbor de diciembre de 2022 entra ya resuelto como importe (`$1,000.00` en toda la tabla, salvo
donde se indica), de modo que el exceso es la columna «intereses satisfechos» menos 1.000,00.

| Intereses satisfechos | Euríbor dic-2022 | Exceso (`decimal`) | 25 % exacto | Tope aplicado | Salida |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1.000,00 | 1.000,00 | 0,00 | 0,00 | 0,00 | $0.00 |
| 1.000,01 | 1.000,00 | 0,01 | 0,0025 | 0,0025 | $0.00 |
| 1.000,02 | 1.000,00 | 0,02 | 0,005 | 0,005 | $0.01 |
| 1.000,03 | 1.000,00 | 0,03 | 0,0075 | 0,0075 | $0.01 |
| 1.004,00 | 1.000,00 | 4,00 | 1,00 | 1,00 | $1.00 |
| 1.400,00 | 1.000,00 | 400,00 | 100,00 | 100,00 | $100.00 |
| 2.199,96 | 1.000,00 | 1.199,96 | 299,99 | 299,99 | $299.99 |
| 2.199,98 | 1.000,00 | 1.199,98 | 299,995 | 299,995 | $300.00 |
| 2.200,00 | 1.000,00 | 1.200,00 | 300,00 | 300,00 | $300.00 |
| 2.200,01 | 1.000,00 | 1.200,01 | 300,0025 | 300,00 | $300.00 |
| 2.300,00 | 1.000,00 | 1.300,00 | 325,00 | 300,00 | $300.00 |
| 5.000,00 | 1.000,00 | 4.000,00 | 1.000,00 | 300,00 | $300.00 |

Los dos céntimos que discriminan: 1.000,02 da 0,005 exacto y la mitad va **al alza** ($0.01, no
$0.00 por redondeo al par ni por truncamiento), y 2.199,98 da 299,995, que llega al tope por
redondeo aunque el producto exacto esté cuatro milésimas por debajo. Con 2.199,96 el producto
exacto (299,99) queda un céntimo por debajo del tope y demuestra que el tope no se aplica antes de
tiempo.

### Art. 10 — precio de adquisición «igual o inferior a 390.000,00 euros»

Con 2.000,00 de intereses y 1.000,00 de referencia el exceso es 1.000,00 y el 25 % son 250,00
exactos, de modo que lo único que cambia entre filas es la puerta del art. 10.3.

| Precio de adquisición | Exceso | 25 % | Salida | Motivo |
| ---: | ---: | ---: | ---: | :--- |
| 0,00 | 1.000,00 | 250,00 | $250.00 | extremo inferior del umbral, muy por debajo |
| 389.999,99 | 1.000,00 | 250,00 | $250.00 | `u−0,01`: por debajo del límite |
| 390.000,00 | 1.000,00 | 250,00 | $250.00 | `u`: «igual o inferior» incluye el valor exacto |
| 390.000,01 | 1.000,00 | 250,00 | $0.00 | `u+0,01`: un céntimo por encima y se pierde el derecho |
| 400.000,00 | 2.000,00 | 500,00 → 300,00 | $0.00 | la puerta del precio anula incluso un exceso que supera el tope |

### Art. 10 — exceso negativo (clase `negative_money`)

| Intereses satisfechos | Euríbor dic-2022 | Exceso | 25 % exacto | Salida |
| ---: | ---: | ---: | ---: | ---: |
| 1.000,00 | 2.000,00 | −1.000,00 | −250,00 | $0.00 |
| 1.999,99 | 2.000,00 | −0,01 | −0,0025 | $0.00 |
| −500,00 | 0,00 | −500,00 | −125,00 | $0.00 |

La primera fila es la clase que declara el ticket: el euríbor de diciembre de 2022 supera el tipo
pactado y el exceso del art. 10.2 sale negativo. La segunda es su frontera (`u−0,01` del suelo: un
céntimo de exceso negativo). La tercera es un importe negativo **literal** en una entrada de
dominio monetario, y su suelo lo manda el ADR 003 §4.1 (una deducción en cuota nunca es negativa),
no el texto del art. 10.

### Art. 12 — tope de 1.031 euros

| Intereses satisfechos | 25 % exacto | Tope aplicado | Salida |
| ---: | ---: | ---: | ---: |
| 0,00 | 0,00 | 0,00 | $0.00 |
| 0,01 | 0,0025 | 0,0025 | $0.00 |
| 0,02 | 0,005 | 0,005 | $0.01 |
| 10,00 | 2,50 | 2,50 | $2.50 |
| 4.123,96 | 1.030,99 | 1.030,99 | $1,030.99 |
| 4.123,98 | 1.030,995 | 1.030,995 | $1,031.00 |
| 4.124,00 | 1.031,00 | 1.031,00 | $1,031.00 |
| 4.124,01 | 1.031,0025 | 1.031,00 | $1,031.00 |
| 5.000,00 | 1.250,00 | 1.031,00 | $1,031.00 |
| 20.000,00 | 5.000,00 | 1.031,00 | $1,031.00 |

### Art. 12 — edad: «menores de treinta años» hasta el mes anterior al que cumpla 30

El art. 12.1 exige «menores de treinta años» y el art. 12.2 acota los meses: la deducción alcanza
a los intereses satisfechos **hasta el mes anterior** a aquel en que se cumplen los 30. El reparto
mensual es del llamador (ADR 003 §2.3), igual que en el art. 8 de esta comunidad: el *scope* recibe
los intereses con derecho a deducción ya sumados. El umbral de edad del contrato es, por tanto, el
del art. 12.1 y su frontera es `completed_age < 30` (ADR 003 §1.1, fila «menor de N años»):

| Edad (años cumplidos) | ¿Menor de treinta? | 2.000,00 de intereses | Salida |
| ---: | :--- | ---: | ---: |
| 0 | sí (extremo inferior) | 500,00 | $500.00 |
| 29 | sí | 500,00 | $500.00 |
| 30 | **no** | — | $0.00 |
| 31 | no | — | $0.00 |

La fila de 30 años es la que exige el contrato del llamador y queda anotada como duda en el cierre
del rol: para el año en que se cumplen los 30 el llamador debe aportar la edad anterior al mes del
cumpleaños (29) y los intereses de enero al mes anterior al cumpleaños, que es lo que pide el
art. 12.2 y lo que la AEAT describe como contribuyente que cumple la circunstancia de edad «a lo
largo del período impositivo» (Manual práctico de Renta 2025, Comunidad de Madrid, deducción
10.12.14). Con esa convención `u = 30` no es un año deducible, que es lo que asertan los casos.

### Art. 12 — intereses negativos (clase `negative_money`)

| Edad | Intereses satisfechos | 25 % exacto | Salida |
| ---: | ---: | ---: | ---: |
| 25 | −1.000,00 | −250,00 | $0.00 |
| 25 | −0,01 | −0,0025 | $0.00 |

## Clases de entrada del ticket

`edge_classes: ["negative_money"]`, `edge_classes_strict: true`. Se cubre con un importe negativo
literal (`-$500.00` en `interest_paid` del art. 10 y `-$1,000.00`/`-$0.01` en el del art. 12), con
el exceso negativo propio del art. 10.2 y con la frontera de un céntimo del suelo. Las clases
`zero_divisor`, `empty_and_singleton_list` y `boundary_dates` **no aplican a este ticket**: la
`catala-metadata` congelada no tiene divisores, ni listas, ni fechas (la edad entra como entero y
el reparto mensual del art. 12.2 lo hace el llamador), así que no se inventan escenarios para
ellas.

## Cadena de excepciones y puertas

El texto hace prevalecer dos supuestos sobre la regla del art. 10 y los dos llegan como entradas
booleanas ya resueltas:

1. **Art. 10.4 — incompatibilidad con el art. 12:** «Esta deducción es incompatible con la
   deducción que regula el artículo 12.» El contribuyente elige; cuando consta que aplica la del
   art. 12, la del art. 10 vale cero aunque el exceso sea máximo y el precio esté por debajo del
   límite.
2. **Art. 18.2 — límite de base imponible:** el art. 18.2 enumera los artículos 10, 10 bis, 10 ter,
   11, 11 bis, 13 y 13 bis, no el 12. La deducción del art. 12 no tiene, por tanto, entrada de
   límite en su *scope* y aquí no se le pasa ninguna; el art. 10 sí, y sin él la deducción es cero.

Los escenarios `Art10_Incompatibility_*` y `Art10_Income_Limit_*` prueban cada puerta por separado
y las tres a la vez. El art. 12 no recibe ninguna de las dos porque su propio artículo no las
contiene y el art. 10.4 se protege en la puerta del art. 10 (la rama que impide sumar las dos
deducciones).

## Escala autonómica y columna «cuota íntegra»

El prompt del rol pide también los tramos de la escala autonómica en sus límites y la coherencia de
la columna «cuota íntegra» del cuadro del BOE, pero los arts. 10 y 12 de este ticket no contienen
escala ni cuota íntegra: la escala es el art. 1 y su ticket es W2-M-01
(`Madrid_regional_gross_tax`), ya cubierto en `test_madrid_regional_gross_tax_oracle.catala_en.md`.
Aquí no se duplica ni se inventa.

## Artículo 10 — tope de 300 euros

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Excess_Zero:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Excess_Zero:
  # Extremo inferior del umbral del exceso: 1.000,00 − 1.000,00 = 0,00 y el 25 % de 0 es 0.
  definition result.interest_paid equals $1,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Excess_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Excess_One_Cent:
  # Exceso de 0,01: 0,01 × 25 % = 0,0025 y el céntimo más próximo es 0,00.
  definition result.interest_paid equals $1,000.01
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Excess_Two_Cents_Half_Up:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Excess_Two_Cents_Half_Up:
  # Exceso de 0,02: 0,02 × 25 % = 0,005, medio céntimo exacto, que va al alza (ADR 003 §3.d.4).
  # Con redondeo al par o con truncamiento saldría $0.00: este es el céntimo que discrimina.
  definition result.interest_paid equals $1,000.02
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Excess_Three_Cents:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Excess_Three_Cents:
  # Exceso de 0,03: 0,03 × 25 % = 0,0075, que redondea a 0,01 (tercera cifra 7, sube).
  definition result.interest_paid equals $1,000.03
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Quarter_Exact:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Quarter_Exact:
  # Coeficiente exacto del art. 10.2: exceso de 4,00 y 4,00 × 25 % = 1,00. Un 20 % daría 0,80 y un
  # 30 % daría 1,20, así que el caso fija el porcentaje legal.
  definition result.interest_paid equals $1,004.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $1.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Quarter_Large:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Quarter_Large:
  # Exceso de 400,00: 400,00 × 25 % = 100,00 exactos, todavía muy por debajo del tope de 300.
  definition result.interest_paid equals $1,400.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Cap_Minus_Four_Cents:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Cap_Minus_Four_Cents:
  # Exceso de 1.199,96 y 1.199,96 × 25 % = 299,99 exactos: un céntimo por debajo del tope, que por
  # tanto no actúa. Es el `u−0,01` del tope en la salida.
  definition result.interest_paid equals $2,199.96
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Cap_Minus_Two_Cents:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Cap_Minus_Two_Cents:
  # Exceso de 1.199,98 y 1.199,98 × 25 % = 299,995: el producto exacto está por debajo del tope y
  # el redondeo lo lleva justo al tope. Discrimina el redondeo único en decimal (ADR 003 §3.d.1).
  definition result.interest_paid equals $2,199.98
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Cap_Exact:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Cap_Exact:
  # `u` del tope: exceso de 1.200,00 y 1.200,00 × 25 % = 300,00 exactos.
  definition result.interest_paid equals $2,200.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Cap_Plus_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Cap_Plus_One_Cent:
  # `u+0,01`: exceso de 1.200,01 y 1.200,01 × 25 % = 300,0025. El tope recorta 0,0025.
  definition result.interest_paid equals $2,200.01
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Cap_Binds:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Cap_Binds:
  # Exceso de 1.300,00: 325,00 exactos y el tope recorta 25,00.
  definition result.interest_paid equals $2,300.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Cap_Binds_Large:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Cap_Binds_Large:
  # Exceso de 4.000,00: 1.000,00 y el tope recorta 700,00, diez veces el importe de la cuota.
  definition result.interest_paid equals $5,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $300.00
```

## Artículo 10 — precio de adquisición «igual o inferior a 390.000,00 euros»

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Price_Zero:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Price_Zero:
  # Extremo inferior del umbral del precio: 0,00 es «igual o inferior a 390.000,00». Exceso de
  # 1.000,00 y 25 % = 250,00.
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $0
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Price_Minus_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Price_Minus_One_Cent:
  # `u−0,01` del precio: 389.999,99 está por debajo del límite y la deducción es 250,00.
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $389,999.99
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Price_Exact:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Price_Exact:
  # `u` del precio: 390.000,00 exactos. El texto dice «igual o inferior», de modo que el valor
  # exacto entra (ADR 003 §1.1, fila «igual o inferior a U»: `<=`).
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $390,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Price_Plus_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Price_Plus_One_Cent:
  # `u+0,01`: 390.000,01 y se pierde el derecho del art. 10.3 aunque el exceso sea positivo.
  definition result.interest_paid equals $2,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $390,000.01
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Price_Gate_Beats_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Price_Gate_Beats_Cap:
  # Precio muy por encima del límite con un exceso que por sí solo agotaría el tope (2.000,00 ×
  # 25 % = 500,00): la puerta del precio deja la deducción en cero.
  definition result.interest_paid equals $3,000.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $400,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

## Artículo 10 — exceso negativo (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Negative_Excess:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Negative_Excess:
  # Clase negative_money del ticket: el euríbor de diciembre de 2022 (2.000,00) supera los intereses
  # satisfechos (1.000,00) y el exceso del art. 10.2 es −1.000,00. No hay deducción: suelo en $0.
  definition result.interest_paid equals $1,000.00
  definition result.interest_at_december_2022_euribor equals $2,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Negative_Excess_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Negative_Excess_One_Cent:
  # Frontera del suelo: exceso de −0,01 y 25 % = −0,0025, que tampoco puede deducirse.
  definition result.interest_paid equals $1,999.99
  definition result.interest_at_december_2022_euribor equals $2,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Negative_Interest_Paid:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Negative_Interest_Paid:
  # Importe negativo literal en una entrada monetaria: 1.000,00 de referencia sobre −500,00 de
  # intereses da un exceso de −500,00 y el 25 % sería −125,00. El suelo en $0 de toda deducción en
  # cuota es el ADR 003 §4.1, no el art. 10.
  definition result.interest_paid equals -$500.00
  definition result.interest_at_december_2022_euribor equals $0
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

## Artículo 10.4 — incompatibilidad con el art. 12

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Incompatible_With_Article_12:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Incompatible_With_Article_12:
  # Art. 10.4: el contribuyente aplica la deducción del art. 12 y entonces la del art. 10 vale
  # cero, aunque el exceso (1.200,00) agote el tope y el precio esté holgadamente por debajo.
  definition result.interest_paid equals $2,200.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals true
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Incompatibility_Not_Applied:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Incompatibility_Not_Applied:
  # El otro lado del art. 10.4: con `article_12_deduction_applied` en falso, el mismo exceso de
  # 400,00 da 100,00. La incompatibilidad solo actúa cuando consta la elección por el art. 12.
  definition result.interest_paid equals $1,400.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $100.00
```

## Artículo 18.2 — límite de base imponible

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_Income_Limit_Not_Met:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_Income_Limit_Not_Met:
  # Art. 18.2: el art. 10 está en la enumeración del límite de base imponible. Sin el límite la
  # deducción es cero aunque el exceso agote el tope y el precio cumpla.
  definition result.interest_paid equals $2,200.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $300,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals false
  definition result.article_12_deduction_applied equals false
  assertion result.mortgage_cost_increase_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art10_All_Gates_Failing:
  output result scope Madrid_mortgage_interest_deductions.MadridMortgageCostIncreaseDeduction
scope Test_Oracle_Madrid_W2M12_Art10_All_Gates_Failing:
  # Las tres puertas a la vez: precio por encima del límite, límite de base imponible incumplido y
  # deducción del art. 12 aplicada. Ninguna excepción anula a la otra: el resultado es $0 y no un
  # conflicto.
  definition result.interest_paid equals $2,200.00
  definition result.interest_at_december_2022_euribor equals $1,000.00
  definition result.acquisition_price equals $390,000.01
  definition result.articles_10_to_13_bis_income_limit_met equals false
  definition result.article_12_deduction_applied equals true
  assertion result.mortgage_cost_increase_deduction = $0
```

## Artículo 12 — tope de 1.031 euros

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Interest_Zero:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Interest_Zero:
  # Extremo inferior del umbral: 0,00 de intereses con edad 0, que cumple «menores de treinta años».
  # 25 % de 0 = 0.
  definition result.taxpayer_age equals 0
  definition result.interest_paid equals $0
  assertion result.young_mortgage_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Interest_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Interest_One_Cent:
  # 0,01 × 25 % = 0,0025 y el céntimo más próximo es 0,00.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $0.01
  assertion result.young_mortgage_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Interest_Two_Cents_Half_Up:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Interest_Two_Cents_Half_Up:
  # 0,02 × 25 % = 0,005, medio céntimo exacto al alza (ADR 003 §3.d.4). El caso discrimina la mitad
  # al alza frente al redondeo al par y al truncamiento, que darían $0.00.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $0.02
  assertion result.young_mortgage_interest_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Interest_Ten:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Interest_Ten:
  # 10,00 × 25 % = 2,50 exactos, sin tope y sin fracción de céntimo.
  definition result.taxpayer_age equals 29
  definition result.interest_paid equals $10.00
  assertion result.young_mortgage_interest_deduction = $2.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Cap_Minus_Four_Cents:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Cap_Minus_Four_Cents:
  # 4.123,96 × 25 % = 1.030,99 exactos: un céntimo por debajo del tope, que no actúa.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $4,123.96
  assertion result.young_mortgage_interest_deduction = $1,030.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Cap_Minus_Two_Cents:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Cap_Minus_Two_Cents:
  # 4.123,98 × 25 % = 1.030,995: el producto exacto está por debajo del tope y el redondeo único lo
  # lleva justo al tope.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $4,123.98
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Cap_Exact:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Cap_Exact:
  # `u` del tope: 4.124,00 × 25 % = 1.031,00 exactos.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $4,124.00
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Cap_Plus_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Cap_Plus_One_Cent:
  # `u+0,01`: 4.124,01 × 25 % = 1.031,0025 y el tope recorta 0,0025.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $4,124.01
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Cap_Binds:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Cap_Binds:
  # 5.000,00 × 25 % = 1.250,00 y el tope recorta 219,00.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $5,000.00
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Cap_Binds_Large:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Cap_Binds_Large:
  # 20.000,00 × 25 % = 5.000,00 y el tope recorta 3.969,00.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals $20,000.00
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

## Artículo 12 — umbral de edad: menores de treinta años

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Age_Zero:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Age_Zero:
  # Extremo inferior de la edad: 0 años cumple «menores de treinta» y 2.000,00 × 25 % = 500,00.
  definition result.taxpayer_age equals 0
  definition result.interest_paid equals $2,000.00
  assertion result.young_mortgage_interest_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Age_TwentyNine:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Age_TwentyNine:
  # `u−1` de la edad: 29 años es «menor de treinta» y la deducción es 500,00.
  definition result.taxpayer_age equals 29
  definition result.interest_paid equals $2,000.00
  assertion result.young_mortgage_interest_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Age_Thirty:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Age_Thirty:
  # El año en que se cumplen 30 años sí da derecho: el art. 12.2 concede la deducción por los
  # intereses satisfechos «hasta el mes anterior a aquel en que el contribuyente cumpla los treinta
  # años de edad», y el llamador aporta ya limitados esos intereses (Manual de Renta 2025, 10.12.15,
  # y consulta CTE 31-25/R). No es la fila genérica «menor de N años» de ADR 003 §1.1: el precepto
  # regula expresamente el año del cumpleaños. Recálculo de auditoría (2026-12-11).
  definition result.taxpayer_age equals 30
  definition result.interest_paid equals $2,000.00
  assertion result.young_mortgage_interest_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Age_ThirtyOne:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Age_ThirtyOne:
  # `u+1` de la edad: 31 años tampoco y el resultado sigue en cero.
  definition result.taxpayer_age equals 31
  definition result.interest_paid equals $2,000.00
  assertion result.young_mortgage_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Age_Threshold_With_Cap:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Age_Threshold_With_Cap:
  # Con intereses que por sí solos agotan el tope (5.000,00 × 25 % = 1.250,00), a los 30 años la
  # deducción es el tope de 1.031,00: el año del cumpleaños está cubierto por el art. 12.2. Recálculo
  # de auditoría (2026-12-11).
  definition result.taxpayer_age equals 30
  definition result.interest_paid equals $5,000.00
  assertion result.young_mortgage_interest_deduction = $1,031.00
```

## Artículo 12 — intereses negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Negative_Interest_Paid:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Negative_Interest_Paid:
  # Importe negativo literal: −1.000,00 × 25 % = −250,00 y el suelo en $0 del ADR 003 §4.1 lo deja
  # en cero.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals -$1,000.00
  assertion result.young_mortgage_interest_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M12_Art12_Negative_Interest_One_Cent:
  output result scope Madrid_mortgage_interest_deductions.MadridYoungMortgageInterestDeduction
scope Test_Oracle_Madrid_W2M12_Art12_Negative_Interest_One_Cent:
  # Frontera del suelo: −0,01 × 25 % = −0,0025, que tampoco puede deducirse.
  definition result.taxpayer_age equals 25
  definition result.interest_paid equals -$0.01
  assertion result.young_mortgage_interest_deduction = $0
```
