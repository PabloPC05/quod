> Using Andalucia_company_investment_deduction

# Tests (Oracle) — W2-AN-09 Deducción autonómica por inversión en la adquisición de acciones y participaciones sociales de constitución o ampliación de capital

Oracle ciego del ticket `W2-AN-09` (art. 20 de la Ley 5/2021 de Andalucía). Los valores esperados
de este fichero están deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada
caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículo 20 completo. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/andalucia.json`, con huella
`221a885905d3daff382ff2c0a85934c4a0ddb15dc421e12b54803d702584f5a4`.

## 1. El texto que fija la deducción

Artículo 20, copiado literalmente del texto fijado:

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre
la renta de las personas físicas del 20% de las cantidades invertidas durante el ejercicio en la
adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de
sociedades o de ampliación de capital, cuando se trate de sociedades mercantiles que revistan la
forma de sociedad anónima, sociedad anónima laboral, sociedad de responsabilidad limitada, sociedad
de responsabilidad limitada laboral o sociedad cooperativa.

2\. En todo caso, el límite de deducción aplicable será de 4.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que como consecuencia de la participación adquirida por el contribuyente, computada junto con la
que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de
parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado
incluido, no se llegue a poseer durante ningún día del año natural más del 40% del total del capital
social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que el contribuyente no ejerza funciones ejecutivas ni de dirección ni mantenga una relación
laboral con la entidad objeto de la inversión.

d) Que la adquisición se formalice en escritura pública, en la que conste la identidad de los
inversores y el importe de la inversión.

e) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes
requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Andalucía.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una
actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o
inmobiliario, de acuerdo con lo establecido en el artículo 4.Ocho.Dos.a) de la Ley 19/1991, de 6 de
junio, del Impuesto sobre el Patrimonio.

3.º Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad,
desde el primer ejercicio fiscal ésta cuente al menos con una persona con contrato laboral a jornada
completa, dada de alta en el Régimen correspondiente de la Seguridad Social, y que se mantengan las
condiciones del contrato durante al menos veinticuatro meses.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la
entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación
de capital y la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de
la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores
al menos en una persona, con los requisitos del párrafo 3.º anterior, y dicho incremento se mantenga
durante al menos otros veinticuatro meses.

4\. La deducción prevista en este artículo, con los mismos requisitos de los apartados anteriores,
será del 50%, con un límite de 12.000 euros, en el caso de sociedades creadas o participadas por
universidades o centros de investigación.

## 2. La deducción que se deduce de ese texto

Dos hechos generadores distintos, cada uno con su tipo y su tope, sobre **bases separadas**:

| Apartado | Base | Tipo | Tope |
| :--- | :--- | :--- | :--- |
| 20.1 y 20.2 | `general_investment_base` | 20 % | 4.000 euros anuales |
| 20.4 | `university_or_research_center_investment_base` | 50 % | 12.000 euros |

La deducción del *scope* es, por tanto,

`D = money( max( 0, min(20 % × G; 4.000) + min(50 % × U; 12.000) ) )` cuando se cumplen los
requisitos del apartado 3, y `D = $0.00` cuando no se cumplen, con `G` =
`general_investment_base` y `U` = `university_or_research_center_investment_base`. Los dos sumandos
se arrastran en `decimal`, cada uno con su tope, se suman y se convierten a `money` una sola vez
(ADR 003 §3.c.1 y §3.d.1; ADR 005 §1).

La tabla de casos de este fichero, con la aritmética a la vista:

| # | Caso | `G` | `U` | `req.` | 20 % × `G` | 50 % × `U` | Suma exacta | Esperado | Artículo |
| :-- | :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | Gate, bases a cero | 0,00 | 0,00 | sí | 0,000 | 0,000 | 0,000 | 0,00 | 20.3 |
| 2 | Gate, bases a cero, sin requisitos | 0,00 | 0,00 | no | — | — | — | 0,00 | 20.3 |
| 3 | Gate, bases topadas, sin requisitos | 100.000,00 | 500.000,00 | no | — | — | — | 0,00 | 20.3 |
| 4 | Solo base general | 5.000,00 | 0,00 | sí | 1.000,00 | 0,000 | 1.000,000 | 1.000,00 | 20.1 |
| 5 | Solo base universitaria | 0,00 | 5.000,00 | sí | 0,000 | 2.500,00 | 2.500,000 | 2.500,00 | 20.4 |
| 6 | Misma base en los dos sumandos | 1.000,00 | 1.000,00 | sí | 200,00 | 500,00 | 700,000 | 700,00 | 20.1 y 20.4 |
| 7 | Bases asimétricas | 5.000,00 | 1.000,00 | sí | 1.000,00 | 500,00 | 1.500,000 | 1.500,00 | 20.1 y 20.4 |
| 8 | Tope 4.000, `u - 0,01` | 19.999,95 | 0,00 | sí | 3.999,990 | 0,000 | 3.999,990 | 3.999,99 | 20.2 |
| 9 | Tope 4.000, `u` | 20.000,00 | 0,00 | sí | 4.000,000 | 0,000 | 4.000,000 | 4.000,00 | 20.2 |
| 10 | Tope 4.000, `u + 0,01` | 20.000,01 | 0,00 | sí | 4.000,002 → tope | 0,000 | 4.000,000 | 4.000,00 | 20.2 |
| 11 | Tope 4.000, muy por encima | 1.000.000,00 | 0,00 | sí | 200.000 → tope | 0,000 | 4.000,000 | 4.000,00 | 20.2 |
| 12 | Tope 12.000, `u - 0,01` | 0,00 | 23.999,98 | sí | 0,000 | 11.999,990 | 11.999,990 | 11.999,99 | 20.4 |
| 13 | Tope 12.000, `u` | 0,00 | 24.000,00 | sí | 0,000 | 12.000,000 | 12.000,000 | 12.000,00 | 20.4 |
| 14 | Tope 12.000, `u + 0,01` | 0,00 | 24.000,01 | sí | 0,000 | 12.000,005 → tope | 12.000,000 | 12.000,00 | 20.4 |
| 15 | Tope 12.000, muy por encima | 0,00 | 500.000,00 | sí | 0,000 | 250.000 → tope | 12.000,000 | 12.000,00 | 20.4 |
| 16 | **Control ADR 005 §1** | 30.000,00 | 30.000,00 | sí | 6.000 → tope | 15.000 → tope | 16.000,000 | 16.000,00 | 20.2 y 20.4 |
| 17 | Control, los dos topes en su base | 20.000,00 | 24.000,00 | sí | 4.000,000 | 12.000,000 | 16.000,000 | 16.000,00 | 20.2 y 20.4 |
| 18 | Control, solo tope general | 30.000,00 | 0,00 | sí | 6.000 → tope | 0,000 | 4.000,000 | 4.000,00 | 20.2 |
| 19 | Control, solo tope universitario | 0,00 | 60.000,00 | sí | 0,000 | 30.000 → tope | 12.000,000 | 12.000,00 | 20.4 |
| 20 | Redondeo único, primer juego | 10.000,03 | 10.000,01 | sí | 2.000,006 | 5.000,005 | 7.000,011 | 7.000,01 | 20.1 y 20.4 |
| 21 | Redondeo único, segundo juego | 10.000,09 | 10.000,07 | sí | 2.000,018 | 5.000,035 | 7.000,053 | 7.000,05 | 20.1 y 20.4 |
| 22 | Medio céntimo en el 50 % | 0,00 | 10.000,01 | sí | 0,000 | 5.000,005 | 5.000,005 | 5.000,01 | 20.4 |
| 23 | Milésima en el 20 % | 10.000,03 | 0,00 | sí | 2.000,006 | 0,000 | 2.000,006 | 2.000,01 | 20.1 |
| 24 | Las dos fronteras por debajo | 19.999,95 | 23.999,98 | sí | 3.999,990 | 11.999,990 | 15.999,980 | 15.999,98 | 20.2 y 20.4 |
| 25 | Las dos fronteras por encima | 20.000,01 | 24.000,01 | sí | 4.000,002 → tope | 12.000,005 → tope | 16.000,000 | 16.000,00 | 20.2 y 20.4 |
| 26 | Base general negativa | −5.000,00 | 0,00 | sí | −1.000,00 | 0,000 | −1.000,000 | 0,00 | 20.1 y ADR 003 §4.1 |
| 27 | Base universitaria negativa | 0,00 | −1.000,00 | sí | 0,000 | −500,00 | −500,000 | 0,00 | 20.4 y ADR 003 §4.1 |
| 28 | Las dos bases negativas | −5.000,00 | −1.000,00 | sí | −1.000,00 | −500,00 | −1.500,000 | 0,00 | ADR 003 §4.1 |
| 29 | Suma negativa por la base universitaria | 10.000,00 | −100.000,00 | sí | 2.000,00 | −50.000,00 | −48.000,000 | 0,00 | ADR 003 §4.1 |
| 30 | Suma positiva con base universitaria negativa | 10.000,00 | −1.000,00 | sí | 2.000,00 | −500,00 | 1.500,000 | 1.500,00 | ADR 003 §4.1 |

## 3. Convenciones con las que se calculan los esperados

- **El booleano del apartado 3 es una puerta, no un sumando.** «Para la aplicación de la deducción
  deberán cumplirse los siguientes requisitos» (art. 20.3): sin requisitos acreditados no hay
  deducción aunque las bases estén llenas, y las dos bases del artículo quedan cubiertas porque el
  apartado 4 exige «los mismos requisitos de los apartados anteriores». Los casos 2 y 3 lo fijan con
  las bases a cero y con las bases ya topadas.
- **El tope de 4.000 euros es del sumando del 20 % y el de 12.000 euros del sumando del 50 %.** «En
  todo caso, el límite de deducción aplicable será de 4.000 euros anuales» (20.2) cierra el
  apartado 1, y «será del 50%, con un límite de 12.000 euros» (20.4) fija el del apartado 4. Según
  ADR 005 §1 —con el Manual práctico de Renta 2025 detrás— los dos límites son independientes: la
  deducción es la **suma de los dos sumandos acotados**, no un tope único de 12.000 euros. El caso
  16 es el caso de control obligatorio de ese ADR y del backlog del ticket: 30.000 euros en cada
  base dan `4.000,00 + 12.000,00 = 16.000,00` y **no** 12.000,00.
- **Los topes no son tramos ni umbrales de renta**: no hay un importe de base por encima del cual la
  deducción desaparezca, sino un techo del resultado de cada producto. Por eso cada tope se prueba en
  `u - 0.01`, `u`, `u + 0.01` **del importe de la deducción**, que obliga a traducir la frontera a la
  base que la produce: `4.000 ÷ 0,20 = 20.000` y `12.000 ÷ 0,50 = 24.000`. Con bases de dos
  decimales, `u - 0,01` de la deducción son `19.999,95` y `23.999,98`; `u` son `20.000,00` y
  `24.000,00`; y `u + 0,01` son `20.000,01` y `24.000,01`, donde el producto ya supera el tope en
  una milésima o en un medio céntimo y el tope lo absorbe. Los casos 8 a 15 recorren las tres
  posiciones de cada tope más un valor muy por encima, y el 0 lo cubren los casos 1 y 2.
- **`Decimal.min` con el tope, no redondeo del producto.** El tope se aplica sobre el producto
  exacto en `decimal` (ADR 003 §3.c.2: un `money` intermedio solo es legítimo si él mismo es un
  importe legal, y el producto de un 20 % o un 50 % de la base no lo es). Consecuencia que los casos
  fijan al céntimo: el caso 10 da 4.000,00 y no 4.000,01, y el caso 14 da 12.000,00 y no
  12.000,01 —si el producto se convirtiera a `money` antes de compararlo con el tope, quedaría el
  céntimo de más.
- **Un solo redondeo, al final de la suma.** Los dos sumandos se suman en `decimal` y la conversión a
  `money` es única (ADR 003 §3.d.1, `AGENTS.md` §5.4, ADR 005 §1, nota de redondeo de la
  especificación congelada). Los casos 20 y 21 son los que separan las dos lecturas en los céntimos:
  en el 20 la suma exacta es `2.000,006 + 5.000,005 = 7.000,011` → **7.000,01**, mientras que
  redondear cada sumando antes de sumar daría `2.000,01 + 5.000,01 = 7.000,02`; en el 21 la suma
  exacta es `2.000,018 + 5.000,035 = 7.000,053` → **7.000,05**, y la lectura de dos redondeos daría
  `2.000,02 + 5.000,04 = 7.000,06`.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4). El caso 22 lo aísla en el medio céntimo exacto que produce el 50 %: `10.000,01 × 50 % =
  5.000,005` → **5.000,01**, que descarta tanto el truncamiento (5.000,00) como el redondeo al par
  (5.000,00). El caso 23 hace lo propio con la milésima que produce el 20 %: `10.000,03 × 20 % =
  2.000,006` → **2.000,01**.
- **La deducción se acota en `$0` después de la suma** (nota de redondeo de la especificación
  congelada y ADR 003 §4.1: una deducción en cuota es una minoración y su importe nunca es
  negativo). Una base negativa es un dato fuera de dominio del llamador (ADR 003 §4.4) y el *scope*
  no la corrige más allá de no devolver una deducción negativa. El acotado es **de la suma, no de
  cada sumando**, y el caso 30 lo fija: `10.000,00 × 20 % = 2.000,00` menos `1.000,00 × 50 % =
  500,00` deja `1.500,00` positivos y la salida los conserva; los casos 26 a 29 dejan la suma en
  cero o por debajo y la salida es `$0.00`.
- **El 40 % y los tres años no son parámetros del *scope*.** El apartado 3 a) prohíbe poseer «más
  del 40% del total del capital social … o de sus derechos de voto» y el b) exige que la
  participación «se mantenga un mínimo de tres años», pero la especificación congelada resume las
  letras a) a e) en el booleano `requirements_met` (ADR 003 §4.2: hechos acreditados del llamador).
  El Oracle no puede probar esas dos fronteras en el céntimo o en el día porque no llegan al
  *scope*: lo que prueba es que el booleano es la única vía de las dos bases (casos 2 y 3) y deja
  constancia en el cierre del ticket. La lectura literal que el llamador debe aplicar es que el
  umbral del 40 % es «más del 40 %», de modo que poseer exactamente el 40 % no incumple la letra a).
- **El artículo no tiene escala ni cadena de excepciones.** No hay tabla de tramos, ni columna
  «Cuota íntegra» que cerrar (las fronteras de la escala autonómica son del ticket
  `andalucia_scale`), ni dos `label` que se hagan prevalecer: la estructura son dos productos
  topados, una suma y una puerta booleana. Tampoco hay divisores, listas ni fechas en las entradas,
  así que la única clase de entrada declarada por el ticket, `negative_money`, es la que se cubre en
  la sección 11, con importes negativos literales.

## 4. Apartado 3: el booleano de requisitos como puerta

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Gate_Zero_Both_Bases:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Gate_Zero_Both_Bases:
  # Frontera inferior de las dos bases: G = U = $0.00 con los requisitos acreditados.
  # 20 % × 0 = 0 y 50 % × 0 = 0 → 0 + 0 = 0.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Gate_Zero_Both_Bases_Requirements_Not_Met:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Gate_Zero_Both_Bases_Requirements_Not_Met:
  # «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos» (20.3):
  # sin requisitos, las bases a cero no producen deducción. Este caso y el anterior fijan que el
  # $0.00 de la salida no procede de la puerta cuando los requisitos sí se cumplen.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Gate_Capped_Bases_Requirements_Not_Met:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Gate_Capped_Bases_Requirements_Not_Met:
  # El booleano cierra las dos bases y no solo la general, porque el 20.4 exige «los mismos
  # requisitos de los apartados anteriores»: con G = $100,000.00 y U = $500,000.00, que sin la
  # puerta darían 4.000,00 + 12.000,00 = 16.000,00, la salida es $0.00.
  definition result.general_investment_base equals $100,000.00
  definition result.university_or_research_center_investment_base equals $500,000.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

## 5. Los dos tipos sobre bases separadas (20.1 y 20.4)

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_1_General_Twenty_Percent:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_1_General_Twenty_Percent:
  # Art. 20.1: «del 20% de las cantidades invertidas durante el ejercicio».
  # 5.000,00 × 20 % = 1.000,00 exactos, por debajo del tope de 4.000,00.
  definition result.general_investment_base equals $5,000.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_University_Fifty_Percent:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_University_Fifty_Percent:
  # Art. 20.4: «será del 50%» para sociedades creadas o participadas por universidades o centros
  # de investigación. La misma base de 5.000,00 da 5.000,00 × 50 % = 2.500,00, no 1.000,00: el
  # 50 % sustituye al 20 % sobre su propia base y no se suma a él (ADR 005 §1).
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $5,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Rates_On_Equal_Bases:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Rates_On_Equal_Bases:
  # Las dos bases valen 1.000,00 y cada una lleva su tipo: 1.000,00 × 20 % = 200,00 y
  # 1.000,00 × 50 % = 500,00 → 200,00 + 500,00 = 700,00.
  definition result.general_investment_base equals $1,000.00
  definition result.university_or_research_center_investment_base equals $1,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $700.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Rates_Asymmetric_Bases:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Rates_Asymmetric_Bases:
  # Bases asimétricas sin tocar ningún tope: 5.000,00 × 20 % = 1.000,00 y
  # 1.000,00 × 50 % = 500,00 → 1.000,00 + 500,00 = 1.500,00. Si los dos sumandos se cruzaran,
  # el resultado sería otro: cada base se grava con su porcentaje y solo con el suyo.
  definition result.general_investment_base equals $5,000.00
  definition result.university_or_research_center_investment_base equals $1,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $1,500.00
```

## 6. Frontera del tope de 4.000 euros (art. 20.2)

La frontera se escribe en la base que produce el tope: `4.000 ÷ 0,20 = 20.000,00`.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_3999_99:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_3999_99:
  # u - 0,01 de la deducción: 19.999,95 × 20 % = 3.999,990 → 3.999,99, una unidad por debajo del
  # tope, que por tanto no actúa.
  definition result.general_investment_base equals $19,999.95
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_4000_00:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_4000_00:
  # u del tope: 20.000,00 × 20 % = 4.000,000. El producto coincide con el límite de 20.2 y el
  # resultado es 4.000,00.
  definition result.general_investment_base equals $20,000.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_4000_01:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_4000_01:
  # u + 0,01: 20.000,01 × 20 % = 4.000,002, que el tope de 4.000 euros absorbe hasta 4.000,00.
  # Este caso separa el tope aplicado sobre el producto exacto en `decimal` del tope aplicado
  # sobre un producto ya redondeado a `money`: el segundo daría 4.000,01.
  definition result.general_investment_base equals $20,000.01
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_Far_Above:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_2_Cap_Far_Above:
  # Muy por encima del tope: 1.000.000,00 × 20 % = 200.000,00 → el límite de 20.2 deja 4.000,00.
  definition result.general_investment_base equals $1,000,000.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

## 7. Frontera del tope de 12.000 euros (art. 20.4)

La frontera se escribe en la base que produce el tope: `12.000 ÷ 0,50 = 24.000,00`.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_11999_99:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_11999_99:
  # u - 0,01 de la deducción: 23.999,98 × 50 % = 11.999,990 → 11.999,99, justo por debajo del
  # límite de 12.000 euros del apartado 4.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $23,999.98
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $11,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_12000_00:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_12000_00:
  # u del tope: 24.000,00 × 50 % = 12.000,000, exactamente el límite del apartado 4.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $24,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_12000_01:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_12000_01:
  # u + 0,01: 24.000,01 × 50 % = 12.000,005, que el tope absorbe hasta 12.000,00. El medio céntimo
  # del producto se descarta con el tope y no se redondea a 12.000,01.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $24,000.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $12,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_Far_Above:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_4_Cap_Far_Above:
  # Muy por encima del tope: 500.000,00 × 50 % = 250.000,00 → el límite de 12.000 euros deja
  # 12.000,00.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $500,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $12,000.00
```

## 8. Caso de control de ADR 005 §1: los dos límites son independientes

El caso obligatorio del ADR y del backlog del ticket, más las dos versiones en las que solo uno de
los dos topes llega a actuar.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_ADR005_30000_And_30000:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_ADR005_30000_And_30000:
  # Caso de control obligatorio de ADR 005 §1 (y nota de la especificación congelada):
  # min(20 % × 30.000,00; 4.000,00) = min(6.000,00; 4.000,00) = 4.000,00
  # min(50 % × 30.000,00; 12.000,00) = min(15.000,00; 12.000,00) = 12.000,00
  # 4.000,00 + 12.000,00 = 16.000,00, y NO 12.000,00 (la lectura anterior, con un tope único de
  # 12.000 euros, daría 12.000,00: es exactamente lo que este caso descarta).
  definition result.general_investment_base equals $30,000.00
  definition result.university_or_research_center_investment_base equals $30,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $16,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_Both_Caps_At_Their_Base_Limit:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_Both_Caps_At_Their_Base_Limit:
  # Las dos bases en su frontera exacta y las dos a la vez: 20.000,00 × 20 % = 4.000,000 y
  # 24.000,00 × 50 % = 12.000,000 → 4.000,00 + 12.000,00 = 16.000,00. Confirma que el tope
  # general no se come el sumando universitario ni al revés.
  definition result.general_investment_base equals $20,000.00
  definition result.university_or_research_center_investment_base equals $24,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $16,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_General_Cap_Only:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_General_Cap_Only:
  # Solo actúa el tope de 20.2: 30.000,00 × 20 % = 6.000,00 → 4.000,00, más el sumando
  # universitario, que vale cero. La salida es 4.000,00 y no 6.000,00.
  definition result.general_investment_base equals $30,000.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_University_Cap_Only:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Control_University_Cap_Only:
  # Solo actúa el tope de 20.4: 60.000,00 × 50 % = 30.000,00 → 12.000,00, sin que el tope
  # general de 4.000 euros lo recorte por ser «en todo caso»: el 20.2 habla del límite de la
  # deducción del apartado 1, no de la suma de las dos (ADR 005 §1).
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $60,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $12,000.00
```

## 9. Redondeo único de la suma

Los cuatro casos que separan «sumar en `decimal` y redondear una vez» de «redondear cada sumando y
sumar».

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Single_Step_First:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Single_Step_First:
  # 10.000,03 × 20 % = 2.000,006 y 10.000,01 × 50 % = 5.000,005.
  # Suma exacta 2.000,006 + 5.000,005 = 7.000,011 → un único redondeo → 7.000,01.
  # Redondear cada sumando antes de sumar daría 2.000,01 + 5.000,01 = 7.000,02.
  definition result.general_investment_base equals $10,000.03
  definition result.university_or_research_center_investment_base equals $10,000.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $7,000.01
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Single_Step_Second:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Single_Step_Second:
  # 10.000,09 × 20 % = 2.000,018 y 10.000,07 × 50 % = 5.000,035.
  # Suma exacta 7.000,053 → un único redondeo → 7.000,05.
  # Redondear cada sumando antes de sumar daría 2.000,02 + 5.000,04 = 7.000,06.
  definition result.general_investment_base equals $10,000.09
  definition result.university_or_research_center_investment_base equals $10,000.07
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $7,000.05
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Half_Cent_University:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Half_Cent_University:
  # Medio céntimo exacto en el sumando del 50 %: 10.000,01 × 50 % = 5.000,005 → 5.000,01. El
  # céntimo se alcanza alejándose de cero (ADR 003 §3.d.1), no truncando ni redondeando al par.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals $10,000.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $5,000.01
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Thousandth_General:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Rounding_Thousandth_General:
  # Milésima en el sumando del 20 %: 10.000,03 × 20 % = 2.000,006 → 2.000,01. El único redondeo
  # es el de la salida, porque el otro sumando vale cero.
  definition result.general_investment_base equals $10,000.03
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $2,000.01
```

## 10. Las dos fronteras a la vez

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Thresholds_Below:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Thresholds_Below:
  # u - 0,01 de los dos topes simultáneamente: 19.999,95 × 20 % = 3.999,990 y
  # 23.999,98 × 50 % = 11.999,990 → 3.999,99 + 11.999,99 = 15.999,98, sin que ninguno de los dos
  # topes actúe.
  definition result.general_investment_base equals $19,999.95
  definition result.university_or_research_center_investment_base equals $23,999.98
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $15,999.98
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Thresholds_Above:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Both_Thresholds_Above:
  # u + 0,01 de los dos topes simultáneamente: 20.000,01 × 20 % = 4.000,002 y
  # 24.000,01 × 50 % = 12.000,005, los dos absorbidos por su tope → 4.000,00 + 12.000,00 =
  # 16.000,00. El céntimo y el medio céntimo de los productos no llegan a la salida.
  definition result.general_investment_base equals $20,000.01
  definition result.university_or_research_center_investment_base equals $24,000.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $16,000.00
```

## 11. Clase de entrada `negative_money`: importes negativos literales

El acotado en `$0` es de la suma (ADR 003 §4.1 y nota de redondeo de la especificación congelada),
y el caso 30 lo prueba en su lado positivo.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_General_Base:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_General_Base:
  # Importe negativo literal en la base general: -5.000,00 × 20 % = -1.000,00, que la suma deja
  # en negativo y la deducción no puede serlo → $0.00.
  definition result.general_investment_base equals -$5,000.00
  definition result.university_or_research_center_investment_base equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_University_Base:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_University_Base:
  # Importe negativo literal en la base universitaria: -1.000,00 × 50 % = -500,00 → $0.00.
  definition result.general_investment_base equals $0.00
  definition result.university_or_research_center_investment_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_Both_Bases:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_Both_Bases:
  # Las dos bases negativas: -1.000,00 + (-500,00) = -1.500,00 → $0.00.
  definition result.general_investment_base equals -$5,000.00
  definition result.university_or_research_center_investment_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_University_Sum_Negative:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_University_Sum_Negative:
  # Suma negativa con las dos bases en juego: 10.000,00 × 20 % = 2.000,00 y
  # -100.000,00 × 50 % = -50.000,00 → 2.000,00 - 50.000,00 = -48.000,00 → $0.00.
  definition result.general_investment_base equals $10,000.00
  definition result.university_or_research_center_investment_base equals -$100,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_University_Sum_Positive:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_Oracle_Andalucia_Company_Investment_Deduction_Art20_Negative_University_Sum_Positive:
  # El acotado es de la suma y no de cada sumando: 10.000,00 × 20 % = 2.000,00 y
  # -1.000,00 × 50 % = -500,00 → 1.500,00 positivos, que la salida conserva. Acotar cada sumando
  # en $0 daría 2.000,00 y acotar la suma solo si es negativa da 1.500,00; este caso es el que
  # separa las dos lecturas y fija la de ADR 003 §4.1 con la nota de redondeo de la especificación.
  definition result.general_investment_base equals $10,000.00
  definition result.university_or_research_center_investment_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $1,500.00
```
