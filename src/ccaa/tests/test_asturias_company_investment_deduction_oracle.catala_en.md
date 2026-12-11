> Using Asturias_company_investment_deduction

# Tests (Oracle) — W2-AS-19 Deducción por inversión en acciones y participaciones sociales de nuevas entidades o de reciente creación (art. 14 octodecies)

Oracle ciego del ticket `W2-AS-19` (art. 14 octodecies de la Ley del Principado de Asturias, en la
redacción que le da el apartado 8 del art. 39 de la Ley 8/2024, de 27 de diciembre). Los valores
esperados de este fichero están deducidos **a mano** del texto fijado, con la aritmética escrita
junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/asturias/BOE-A-2015-945.md` líneas 801–825 (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo 14 octodecies completo. La interfaz que se
prueba es la `catala-metadata` congelada en `docs/wave2_backlog/asturias.json`, con huella
`f48cbadc64065973f00ad1e7bbac5d9f895d003b786a16f4f2efe16d6cbecf82`.

## 1. El texto que fija la deducción

Artículo 14 octodecies, copiado literalmente del texto fijado:

###### Artículo 14 octodecies. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 30 por ciento de las cantidades invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de sociedad anónima, sociedad de responsabilidad limitada y sociedad cooperativa, incluidas las sociedades laborales.

2\. El límite de deducción aplicable será de 6.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 por ciento del total del capital social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

– Que tenga su domicilio social y fiscal en el Principado de Asturias.

– Que tenga la condición de microempresa o pequeña y mediana empresa.

– Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.ocho.dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

– Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente, al menos, con una persona contratada con contrato laboral y a jornada completa y dada de alta en el Régimen General de la Seguridad Social.

– Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y que la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos anteriores, y dicho incremento se mantenga durante al menos otros veinticuatro meses. Para el cálculo de la plantilla media total de la entidad y de su incremento se tomarán las personas empleadas en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

    <small>Se añade por el 39.8 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

## 2. El cálculo que se espera, escrito a mano

El artículo tiene dos únicas magnitudes: un tipo del 30 por ciento sobre «las cantidades invertidas
durante el ejercicio» (apartado 1) y un tope «de 6.000 euros anuales» (apartado 2). La salida es,
por tanto, `min(0,30 × investment_amount; 6.000,00)` cuando el llamador acredita los requisitos del
apartado 3 y `0,00` cuando no los acredita. Toda la cadena se arrastra en `decimal` y se convierte a
`money` una sola vez (ADR 003 §3.d.1: «toda magnitud legal compuesta por más de una operación se
calcula en `decimal` y se convierte a `money` una sola vez»), con el redondeo nativo de `money`, al
céntimo más próximo y mitad alejándose de cero (`src/core/fiscal_types.catala_en.md` §4).

| # | Qué prueba | `investment_amount` | `requirements_met` | 30 % exacto | Comparado con el tope | Salida (céntimos) | Artículo |
| ---: | :--- | ---: | :---: | ---: | :--- | ---: | :--- |
| 1 | Puerta, inversión cero | 0,00 | sí | 0,000 | 0,000 | **0,00** | 14 octodecies.1 y .2 |
| 2 | Puerta, inversión cero sin requisitos | 0,00 | no | 0,000 | 0,000 | **0,00** | 14 octodecies.3 |
| 3 | Puerta, inversión topada sin requisitos | 100.000,00 | no | 30.000,000 | ≥ tope, pero puerta cerrada | **0,00** | 14 octodecies.3 |
| 4 | Inversión topada con requisitos | 100.000,00 | sí | 30.000,000 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 5 | Inversión media sin requisitos | 3.000,00 | no | 900,000 | 900,000 | **0,00** | 14 octodecies.3 |
| 6 | 30 % limpio | 1.000,00 | sí | 300,000 | 300,000 | **300,00** | 14 octodecies.1 |
| 7 | 30 % sobre importe pequeño | 20,00 | sí | 6,000 | 6,000 | **6,00** | 14 octodecies.1 |
| 8 | 30 % exacto en múltiplo de 10 | 10.000,00 | sí | 3.000,000 | 3.000,000 | **3.000,00** | 14 octodecies.1 |
| 9 | Milésima que redondea hacia arriba | 3.333,33 | sí | 999,999 | 999,999 | **1.000,00** | 14 octodecies.1 |
| 10 | Medio céntimo con dígito par | 10.000,15 | sí | 3.000,045 | 3.000,045 | **3.000,05** | 14 octodecies.1 |
| 11 | Medio céntimo con dígito impar | 10.000,05 | sí | 3.000,015 | 3.000,015 | **3.000,02** | 14 octodecies.1 |
| 12 | Milésima que redondea hacia abajo | 1.000,01 | sí | 300,003 | 300,003 | **300,00** | 14 octodecies.1 |
| 13 | Milésima por encima del céntimo | 6.666,67 | sí | 2.000,001 | 2.000,001 | **2.000,00** | 14 octodecies.1 |
| 14 | Un céntimo de inversión | 0,01 | sí | 0,003 | 0,003 | **0,00** | 14 octodecies.1 |
| 15 | Dos céntimos de inversión | 0,02 | sí | 0,006 | 0,006 | **0,01** | 14 octodecies.1 |
| 16 | Tres céntimos de inversión | 0,03 | sí | 0,009 | 0,009 | **0,01** | 14 octodecies.1 |
| 17 | Cinco céntimos, medio céntimo exacto | 0,05 | sí | 0,015 | 0,015 | **0,02** | 14 octodecies.1 |
| 18 | Tope, `u − 0,01` de la deducción | 19.999,97 | sí | 5.999,991 | 5.999,991 | **5.999,99** | 14 octodecies.2 |
| 19 | Tope, `u` de la deducción | 20.000,00 | sí | 6.000,000 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 20 | Tope, `u + 0,01` de la inversión | 20.000,03 | sí | 6.000,009 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 21 | Producto que redondea hasta el tope | 19.999,99 | sí | 5.999,997 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 22 | Muy por encima del tope | 50.000,00 | sí | 15.000,000 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 23 | Inversión de un millón | 1.000.000,00 | sí | 300.000,000 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 24 | Inversión negativa | −1.000,00 | sí | −300,000 | suelo 0,00 | **0,00** | ADR 003 §4.1 |
| 25 | Inversión negativa sin requisitos | −1.000,00 | no | −300,000 | suelo 0,00 | **0,00** | ADR 003 §4.1 |
| 26 | Un céntimo negativo | −0,01 | sí | −0,003 | suelo 0,00 | **0,00** | ADR 003 §4.1 |
| 27 | Inversión negativa grande | −100.000,00 | sí | −30.000,000 | suelo 0,00 | **0,00** | ADR 003 §4.1 |
| 28 | Inversión que supera el tope justo | 30.000,00 | sí | 9.000,000 | tope 6.000,00 | **6.000,00** | 14 octodecies.2 |
| 29 | Inversión que produce el 30 % justo | 6.000,00 | sí | 1.800,000 | 1.800,000 | **1.800,00** | 14 octodecies.1 |

## 3. Convenciones con las que se calculan los esperados

- **El booleano del apartado 3 es una puerta, no un sumando.** «Para la aplicación de la deducción
  deberán cumplirse los siguientes requisitos» (art. 14 octodecies.3): sin requisitos acreditados no
  hay deducción aunque la inversión esté llena. Los casos 2, 3 y 5 fijan la puerta con las tres
  posiciones de la inversión —cero, por encima del tope y en una franja intermedia que sin puerta
  daría 900,00— y los casos 1, 4 y 6 fijan que el `$0.00` y los importes positivos no vienen de la
  puerta cuando los requisitos sí se cumplen.
- **El tope de 6.000 euros es del resultado del 30 %, no un umbral de inversión.** «El límite de
  deducción aplicable será de 6.000 euros anuales» (14 octodecies.2) acota la deducción, así que la
  frontera se traduce a la inversión que la produce: `6.000 ÷ 0,30 = 20.000`. Con importes de dos
  decimales, `u − 0,01` de la deducción son 19.999,97 (caso 18), `u` son 20.000,00 (caso 19) y la
  inversión que ya supera el tope en una milésima es 20.000,03 (caso 20), donde el tope absorbe el
  exceso. El punto `u + 0,01` de la **deducción**, 6.000,01, no es alcanzable: el tope del apartado 2
  lo impide por construcción, y el caso 20 es el que lo demuestra. Los casos 22, 23 y 28 recorren
  valores muy por encima del tope y el 0 lo cubren los casos 1, 2, 14 y 24 a 27.
- **El tope se aplica sobre el producto exacto en `decimal`, no sobre un `money` intermedio**
  (ADR 003 §3.c.2: un `money` intermedio solo es legítimo cuando el importe intermedio es él mismo un
  importe legal, y el 30 % de una inversión no lo es). El caso 18 lo fija al céntimo: el producto
  exacto es 5.999,991 y la salida es 5.999,99; el caso 21, en cambio, da **6.000,00** porque
  5.999,997 redondea al tope, y no 5.999,99 ni 6.000,01.
- **Un solo redondeo, al final.** No hay suma ni cadena de operaciones sobre `money`: el 30 % se
  calcula y se acota en `decimal` y la conversión a `money` es única (ADR 003 §3.d.1, `AGENTS.md`
  §5.4). Los casos 9 a 13 son los que separan el redondeo del truncamiento en la milésima:
  999,999 → **1.000,00** (truncar daría 999,99), 300,003 → **300,00** (truncar daría lo mismo, pero
  redondear por operación sobre un `money` intermedio daría 300,00 igualmente: el caso que discrimina
  es el 9) y 2.000,001 → **2.000,00**.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4). Los casos 10, 11 y 17 lo aíslan en un medio céntimo exacto: `10.000,15 × 30 % = 3.000,045` →
  **3.000,05**, que descarta tanto el truncamiento (3.000,04) como el redondeo al par (3.000,04 por
  ser el 4 par); `10.000,05 × 30 % = 3.000,015` → **3.000,02**, que descarta el truncamiento
  (3.000,01); y `0,05 × 30 % = 0,015` → **0,02**.
- **La deducción se acota en `$0`** (ADR 003 §4.1, regla de las deducciones de la Oleada 2: «toda
  deducción en cuota … es una minoración y su importe nunca es negativo: si una entrada fuera de
  dominio … diera un resultado negativo, la salida se acota en `$0`»). Una inversión negativa es un
  dato fuera de dominio del llamador (ADR 003 §4.4) y el *scope* no la corrige más allá de no
  devolver una deducción negativa: los casos 24 a 27 dejan el producto en cero o por debajo y la
  salida es `$0.00`.
- **El tope es por contribuyente y no hay prorrateo.** La nota del backlog cita el Manual práctico de
  Renta 2025: «en los supuestos de tributación conjunta el citado límite se aplicará a las
  inversiones realizadas por cada uno de los miembros de la unidad familiar que cumplan los
  requisitos». Por eso el *scope* no recibe número de contribuyentes ni divide por nada: el caso 4
  (100.000,00 de inversión de un solo contribuyente) y el caso 28 (30.000,00) topan en 6.000,00 sin
  reparto, y **no hay divisor que pueda valer cero** en este artículo.
- **El 40 % del capital y los tres años no son parámetros del *scope*.** El apartado 3 a) prohíbe
  poseer «más del 40 por ciento del total del capital social … o de sus derechos de voto» y el b)
  exige que la participación «se mantenga un mínimo de tres años», y el c) añade domicilio, tamaño,
  actividad económica y plantilla; la especificación congelada resume las tres letras en el booleano
  `company_investment_requirements_met` (ADR 003 §4.2: hechos acreditados del llamador). El Oracle no
  puede probar esas dos fronteras en el céntimo del porcentaje ni en el día del plazo porque no
  llegan al *scope*: lo que prueba es que el booleano es la única vía de la deducción (casos 1 a 5) y
  deja constancia en el cierre del ticket. La lectura literal que el llamador debe aplicar es que el
  umbral del 40 % es «más del 40 por ciento», de modo que poseer exactamente el 40 % no incumple la
  letra a), y que los tres años son un mínimo, de modo que tres años exactos cumplen la letra b).
- **El artículo no tiene escala autonómica ni cadena de excepciones.** No hay tabla de tramos ni
  columna «Cuota íntegra» que cerrar: la escala del art. 2 y su caso de control de 11.377,61 frente
  a los 11.377,62 del BOE son del ticket `W2-AS-01` (ADR 007 §5) y este artículo no la toca. Tampoco
  hay dos `label` que se hagan prevalecer: la única condición es el booleano del apartado 3, y el
  artículo no declara incompatibilidad con ninguna otra deducción. No hay listas, ni fechas, ni
  edades en las entradas, así que la única clase de entrada declarada por el ticket,
  `negative_money`, es la que cubre la sección 8 con importes negativos literales, y las clases
  `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no tienen campo donde aplicarse.

## 4. Apartado 3: el booleano de requisitos como puerta

```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Zero_Investment:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Zero_Investment:
  # Frontera inferior del importe: inversión $0.00 con los requisitos acreditados.
  # 30 % × 0,00 = 0,000, muy por debajo del tope de 6.000,00 → $0.00.
  definition result.investment_amount equals $0.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Zero_Investment_Unmet:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Zero_Investment_Unmet:
  # «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos» (14
  # octodecies.3): con la inversión a cero y los requisitos sin acreditar la salida sigue siendo
  # $0.00. Este caso y el anterior fijan que el $0.00 no procede de la puerta cuando los
  # requisitos sí se cumplen.
  definition result.investment_amount equals $0.00
  definition result.company_investment_requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Capped_Investment_Unmet:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Capped_Investment_Unmet:
  # Con $100,000.00 de inversión el 30 % da 30.000,00 y el tope del 14 octodecies.2 lo dejaría en
  # 6.000,00; sin los requisitos del apartado 3 la salida es $0.00.
  definition result.investment_amount equals $100,000.00
  definition result.company_investment_requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Mid_Investment_Unmet:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Gate_Mid_Investment_Unmet:
  # Inversión en una franja intermedia: 3.000,00 × 30 % = 900,00, sin llegar al tope. Sin los
  # requisitos acreditados la salida es $0.00 y no $900.00: la puerta no solo actúa junto al tope.
  definition result.investment_amount equals $3,000.00
  definition result.company_investment_requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

## 5. El 30 por ciento del apartado 1 (redondeo en la milésima)

```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Exact:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Exact:
  # Art. 14 octodecies.1: «una deducción del 30 por ciento de las cantidades invertidas».
  # 1.000,00 × 30 % = 300,000 exactos, por debajo del tope de 6.000,00 → $300.00.
  definition result.investment_amount equals $1,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Small:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Small:
  # 20,00 × 30 % = 6,000 → $6.00. Ningún importe mínimo de inversión en el artículo.
  definition result.investment_amount equals $20.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Thousands:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Thousands:
  # 10.000,00 × 30 % = 3.000,000 exactos → $3,000.00, la mitad justa del tope.
  definition result.investment_amount equals $10,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Third_Thousandth_Rounds_Up:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Third_Thousandth_Rounds_Up:
  # 3.333,33 × 30 % = 999,999 → redondeo al céntimo más próximo → $1,000.00.
  # Un truncamiento en unidades daría 999,99: el caso separa las dos lecturas.
  definition result.investment_amount equals $3,333.33
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Half_Cent_Half_Away_From_Zero:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Half_Cent_Half_Away_From_Zero:
  # 10.000,15 × 30 % = 3.000,045 exactos: medio céntimo con el dígito de las centésimas par.
  # El redondeo del §4 de Fiscal_types es mitad alejándose de cero → $3,000.05, que descarta el
  # truncamiento (3.000,04) y el redondeo al par (3.000,04).
  definition result.investment_amount equals $10,000.15
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $3,000.05
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Half_Cent_Odd_Digit:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Half_Cent_Odd_Digit:
  # 10.000,05 × 30 % = 3.000,015 exactos (medio céntimo con dígito impar) → $3,000.02.
  # El truncamiento daría 3.000,01.
  definition result.investment_amount equals $10,000.05
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $3,000.02
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thousandth_Rounds_Down:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thousandth_Rounds_Down:
  # 1.000,01 × 30 % = 300,003 → $300.00 (la milésima no alcanza el medio céntimo).
  definition result.investment_amount equals $1,000.01
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thousandth_Above_Cent:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thousandth_Above_Cent:
  # 6.666,67 × 30 % = 2.000,001 → $2,000.00 (una milésima por encima del céntimo exacto).
  definition result.investment_amount equals $6,666.67
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $2,000.00
```

## 6. El cero y la frontera del céntimo (`$0` y `$0.01`)

```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_One_Cent:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_One_Cent:
  # Frontera inferior positiva: 0,01 × 30 % = 0,003 → $0.00. No hay importe mínimo de inversión
  # en el artículo, así que un céntimo invertido produce una deducción de cero céntimos.
  definition result.investment_amount equals $0.01
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Two_Cents:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Two_Cents:
  # 0,02 × 30 % = 0,006 → primer céntimo de deducción → $0.01.
  definition result.investment_amount equals $0.02
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Three_Cents:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Three_Cents:
  # 0,03 × 30 % = 0,009 → $0.01.
  definition result.investment_amount equals $0.03
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Five_Cents_Half_Cent:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Five_Cents_Half_Cent:
  # 0,05 × 30 % = 0,015 exactos: medio céntimo, mitad alejándose de cero → $0.02.
  definition result.investment_amount equals $0.05
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.02
```

## 7. El tope de 6.000 euros del apartado 2

```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Minus_One_Cent:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Minus_One_Cent:
  # «El límite de deducción aplicable será de 6.000 euros anuales» (14 octodecies.2). La frontera
  # inferior de la deducción, 5.999,99, se obtiene con 19.999,97 de inversión:
  # 19.999,97 × 30 % = 5.999,991 → $5,999.99, todavía por debajo del tope.
  definition result.investment_amount equals $19,999.97
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $5,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Exact:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Exact:
  # La inversión que produce justo el tope: 6.000 ÷ 0,30 = 20.000.
  # 20.000,00 × 30 % = 6.000,000 = tope → $6,000.00, el máximo legal de la deducción.
  definition result.investment_amount equals $20,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Plus_One_Cent:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Plus_One_Cent:
  # La inversión una milésima por encima del tope: 20.000,03 × 30 % = 6.000,009. El tope absorbe el
  # exceso y la salida es $6,000.00. El punto siguiente de la deducción, $6,000.01, no es alcanzable
  # por construcción: el apartado 2 lo prohíbe.
  definition result.investment_amount equals $20,000.03
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Product_Rounds_To_Cap:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Product_Rounds_To_Cap:
  # 19.999,99 × 30 % = 5.999,997, que redondea al céntimo más próximo y da exactamente 6.000,00.
  # Es el caso que fija que el tope se compara con el producto exacto y que el redondeo llega al
  # céntimo y no a la unidad: la salida es $6,000.00 y no $5,999.99 ni $6,000.01.
  definition result.investment_amount equals $19,999.99
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Absorbs_Far_Above:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Absorbs_Far_Above:
  # 50.000,00 × 30 % = 15.000,00, muy por encima del tope → $6,000.00.
  definition result.investment_amount equals $50,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_One_Million:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_One_Million:
  # 1.000.000,00 × 30 % = 300.000,00 → $6,000.00: el tope es anual y por contribuyente, sin
  # prorrateo (nota del backlog con el Manual práctico de Renta 2025), así que el importe no se
  # reparte ni crece con la inversión.
  definition result.investment_amount equals $1,000,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Thirty_Thousand:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_2_Cap_Thirty_Thousand:
  # 30.000,00 × 30 % = 9.000,00, que supera el tope en 3.000,00 → $6,000.00.
  definition result.investment_amount equals $30,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $6,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Of_Six_Thousand:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_1_Thirty_Percent_Of_Six_Thousand:
  # La inversión igual al tope no se confunde con la deducción máxima: 6.000,00 × 30 % = 1.800,00.
  # El tope es de la deducción, no de la inversión.
  definition result.investment_amount equals $6,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $1,800.00
```

## 8. Clase de entrada `negative_money`: importes negativos literales

```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Investment:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Investment:
  # Una «cantidad invertida» negativa está fuera de dominio (ADR 003 §4.4) y el scope no la
  # corrige: solo se acota la salida en $0 (ADR 003 §4.1, regla de las deducciones de la Oleada 2).
  # −1.000,00 × 30 % = −300,000 → $0.00.
  definition result.investment_amount equals -$1,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Investment_Unmet:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Investment_Unmet:
  # Inversión negativa con los requisitos sin acreditar: las dos causas cierran la deducción y la
  # salida es $0.00. No se espera un importe negativo en ningún caso.
  definition result.investment_amount equals -$1,000.00
  definition result.company_investment_requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Cent:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Cent:
  # Frontera inferior del signo: −0,01 × 30 % = −0,003, que redondea a −0,00 y se acota en $0.00.
  definition result.investment_amount equals -$0.01
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Investment_Large:
  output result scope Asturias_company_investment_deduction.AsturiasCompanyInvestmentDeduction
scope Test_Oracle_Asturias_Company_Investment_Deduction_Art14Octodecies_Negative_Investment_Large:
  # −100.000,00 × 30 % = −30.000,000, que el suelo de $0 absorbe → $0.00. Que el importe sea
  # grande en valor absoluto no cambia el resultado.
  definition result.investment_amount equals -$100,000.00
  definition result.company_investment_requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```
