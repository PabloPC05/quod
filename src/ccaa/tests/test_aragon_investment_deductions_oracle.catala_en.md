> Using Aragon_investment_deductions

# Tests (Oracle) — W2-AR-07 Deducciones por inversión en el segmento de empresas en expansión del MAB, en entidades nuevas y en entidades de la economía social

Oracle ciego del ticket `W2-AR-07` (arts. 110-8, 110-9 y 110-19 del texto refundido de las
disposiciones dictadas por la Comunidad Autónoma de Aragón en materia de tributos cedidos). Los
valores esperados de este fichero están deducidos **a mano** del texto fijado, con la aritmética
escrita junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto
fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículos 110-8, 110-9 y 110-19 completos, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para el art. 68.1 LIRPF al que
remite el art. 110-9.2. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/aragon.json`, con huella
`86c19c330377e3845abd9e7e8cba23f528ba8c89d4dae8174c90ba16026a33b5`.

## 1. El texto que fija las tres deducciones

Artículo 110-8, copiado literalmente del texto fijado:

###### Artículo 110-8. Deducción de la cuota íntegra autonómica del impuesto por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del Mercado Alternativo Bursátil.

1\. En la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, el contribuyente podrá aplicarse una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio en la suscripción de acciones como consecuencia de acuerdos de ampliación de capital por medio del segmento de empresas en expansión del Mercado Alternativo Bursátil. El importe máximo de esta deducción es de 10.000 euros.

2\. Para poder aplicar la deducción a la que se refiere el apartado 1 deben cumplirse los siguientes requisitos:

a. La participación del contribuyente en la sociedad objeto de la inversión no puede ser superior al 10 por 100 de su capital social.

b. Las acciones suscritas deben mantenerse en el patrimonio del contribuyente durante un período de dos años como mínimo.

c. La sociedad objeto de la inversión debe tener el domicilio social y fiscal en Aragón, y no debe tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto por el artículo 4.8.2.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3\. Esta deducción será incompatible, para las mismas inversiones, con la regulada en el artículo 110-9.

Artículo 110-9, copiado literalmente del texto fijado:

###### Artículo 110-9. Deducción por inversión en la adquisición de acciones o participaciones sociales de nuevas entidades o de reciente creación.

1\. Con efectos desde el 1 de enero de 2014, el contribuyente podrá aplicarse una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles a que se refiere el artículo 68.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas.

2\. La aplicación de esta deducción procederá únicamente sobre la cuantía invertida que supere la base máxima de la deducción prevista en el citado artículo 68.1 de la Ley del Impuesto sobre la Renta de las Personas Físicas. El importe máximo de esta deducción es de 4.000 euros.

3\. Sin perjuicio del cumplimiento de lo dispuesto en el apartado anterior, cuando el contribuyente transmita acciones o participaciones y opte por la aplicación de la exención prevista en el apartado 2 del artículo 38 de la Ley del Impuesto sobre la Renta de las Personas Físicas, únicamente formará parte de la base de la deducción correspondiente a las nuevas acciones o participaciones suscritas la parte de la reinversión que exceda del importe total obtenido en la transmisión de aquellas. En ningún caso se podrá practicar deducción por las nuevas acciones o participaciones mientras las cantidades invertidas no superen la citada cuantía.

4\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones previstos en el mencionado artículo 68.1 de la Ley del Impuesto sobre la Renta de las Personas Físicas.

Además de dichos requisitos y condiciones, deberán cumplirse los siguientes:

a) La entidad en la que debe materializarse la inversión deberá tener su domicilio social y fiscal en Aragón.

b) El contribuyente podrá formar parte del consejo de administración de la sociedad en la cual se ha materializado la inversión, sin que, en ningún caso, puedan llevar a cabo funciones ejecutivas ni de dirección ni mantener una relación laboral con la entidad objeto de la inversión.

5\. El incumplimiento de los requisitos y condiciones establecidos en los apartados anteriores comportará los efectos y consecuencias previstos en el artículo 59 del Reglamento del Impuesto sobre la Renta de las Personas Físicas, aprobado por Real Decreto 439/2007, de 30 de marzo.

6\. Esta deducción será incompatible, para las mismas inversiones, con la regulada en el artículo 110-8.

Artículo 110-19, copiado literalmente del texto fijado:

###### Artículo 110-19. Deducción por inversión en entidades de la economía social.

1\. Con efectos desde el 1 de enero de 2016, el contribuyente podrá aplicarse una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de la economía social a que se refiere el apartado siguiente. El importe máximo de esta deducción es de 4.000 euros.

2\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones siguientes:

2.1 La participación alcanzada por el contribuyente computada junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no podrá ser superior al 40 por 100 del capital de la entidad objeto de la inversión o de sus derechos de voto.

2.2 La entidad en la que debe materializarse la inversión tendrá que cumplir los siguientes requisitos:

a) Formar parte de la economía social, en los términos previstos en la Ley 5/2011, de 29 de marzo, de Economía Social.

b) Tener su domicilio social y fiscal en Aragón.

c) Contar, como mínimo, con una persona ocupada con contrato laboral y a jornada completa, y dada de alta en el régimen general de la Seguridad Social.

2.3 Las operaciones en las que sea de aplicación la deducción deberán formalizarse en escritura pública, en la que se hará constar la identidad de los inversores y el importe de la inversión respectiva.

2.4 Las aportaciones habrán de mantenerse en el patrimonio del contribuyente durante un periodo mínimo de cinco años.

2.5 Los requisitos establecidos en las letras a, b y c del apartado 2.2 deberán cumplirse durante un periodo mínimo de cinco años a contar desde la aportación.

3\. El incumplimiento de los requisitos y condiciones establecidos en los apartados 2.1, 2.4 y 2.5 anteriores comportará la pérdida del beneficio fiscal y, en tal caso, el contribuyente deberá incluir en la declaración del impuesto correspondiente al ejercicio en que se haya producido el incumplimiento la parte del impuesto que se hubiera dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

4\. Esta deducción será incompatible, para las mismas inversiones, con las reguladas en los artículos 110-8 y 110.9.

Artículo 68.1 LIRPF, párrafo cuarto del número 1.º, al que remite el art. 110-9.2 para fijar la base
máxima estatal:

La base máxima de deducción será de 100.000 euros anuales y estará formada por el valor de adquisición de las acciones o participaciones suscritas.

## 2. La regla que se prueba

Los tres preceptos tienen la misma forma: un **porcentaje del 20 por 100** sobre una magnitud de
dinero que entrega el llamador y un **tope** en euros sobre el resultado. Con `B` = la entrada del
*scope* y `T` = su tope, la deducción es

`D = max(0, min(0,20 × B, T))`

con un solo redondeo al céntimo, ya con el tope aplicado (`ADR 003` §3.d.1), y suelo en `$0`
(`ADR 003` §4.1). Los tres `scopes` declaran además `internal coefficient` y
`internal maximum_deduction`; ninguno es aseverable desde un test (un test de Catala no puede
definir un `internal` de un subscope), de modo que el 20 % y los topes se prueban **por la salida**,
que es como se fijan al céntimo en los casos de abajo.

| # | `scope` | Entrada `B` | 20 % × `B` exacto | Tope | Esperado | Artículo |
| :-- | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | MAB | 0,00 | 0,000 | 10.000,00 | 0,00 | 110-8.1 y ADR 003 §4.1 |
| 2 | MAB | 0,01 | 0,002 | 10.000,00 | 0,00 | 110-8.1 |
| 3 | MAB | 5.000,00 | 1.000,000 | 10.000,00 | 1.000,00 | 110-8.1 |
| 4 | MAB | 25.000,00 | 5.000,000 | 10.000,00 | 5.000,00 | 110-8.1 |
| 5 | MAB | 1.000,02 | 200,004 | 10.000,00 | 200,00 | 110-8.1 |
| 6 | MAB | 1.000,03 | 200,006 | 10.000,00 | 200,01 | 110-8.1 |
| 7 | MAB | 1.000,06 | 200,012 | 10.000,00 | 200,01 | 110-8.1 |
| 8 | MAB | 49.999,95 | 9.999,990 | 10.000,00 | 9.999,99 | 110-8.1 |
| 9 | MAB | 49.999,99 | 9.999,998 | 10.000,00 | 10.000,00 | 110-8.1 y ADR 003 §3.d.1 |
| 10 | MAB | 50.000,00 | 10.000,000 | 10.000,00 | 10.000,00 | 110-8.1 |
| 11 | MAB | 50.000,01 | 10.000,002 | 10.000,00 | 10.000,00 | 110-8.1 |
| 12 | MAB | 50.000,05 | 10.000,010 | 10.000,00 | 10.000,00 | 110-8.1 |
| 13 | MAB | 500.000,00 | 100.000,000 | 10.000,00 | 10.000,00 | 110-8.1 |
| 14 | MAB | 1.000.000,00 | 200.000,000 | 10.000,00 | 10.000,00 | 110-8.1 |
| 15 | Nuevas | 0,00 | 0,000 | 4.000,00 | 0,00 | 110-9.2 y ADR 003 §4.1 |
| 16 | Nuevas | 0,01 | 0,002 | 4.000,00 | 0,00 | 110-9.2 |
| 17 | Nuevas | 0,02 | 0,004 | 4.000,00 | 0,00 | 110-9.2 |
| 18 | Nuevas | 0,03 | 0,006 | 4.000,00 | 0,01 | 110-9.2 |
| 19 | Nuevas | 1.000,03 | 200,006 | 4.000,00 | 200,01 | 110-9.2 |
| 20 | Nuevas | 10.000,00 | 2.000,000 | 4.000,00 | 2.000,00 | 110-9.2 |
| 21 | Nuevas | 19.999,95 | 3.999,990 | 4.000,00 | 3.999,99 | 110-9.2 |
| 22 | Nuevas | 19.999,99 | 3.999,998 | 4.000,00 | 4.000,00 | 110-9.2 y ADR 003 §3.d.1 |
| 23 | Nuevas | 20.000,00 | 4.000,000 | 4.000,00 | 4.000,00 | 110-9.2 |
| 24 | Nuevas | 20.000,01 | 4.000,002 | 4.000,00 | 4.000,00 | 110-9.2 |
| 25 | Nuevas | 20.000,05 | 4.000,010 | 4.000,00 | 4.000,00 | 110-9.2 |
| 26 | Nuevas | 500.000,00 | 100.000,000 | 4.000,00 | 4.000,00 | 110-9.2 |
| 27 | Economía social | 0,00 | 0,000 | 4.000,00 | 0,00 | 110-19.1 y ADR 003 §4.1 |
| 28 | Economía social | 0,01 | 0,002 | 4.000,00 | 0,00 | 110-19.1 |
| 29 | Economía social | 100,00 | 20,000 | 4.000,00 | 20,00 | 110-19.1 |
| 30 | Economía social | 1.000,03 | 200,006 | 4.000,00 | 200,01 | 110-19.1 |
| 31 | Economía social | 19.999,95 | 3.999,990 | 4.000,00 | 3.999,99 | 110-19.1 |
| 32 | Economía social | 19.999,99 | 3.999,998 | 4.000,00 | 4.000,00 | 110-19.1 y ADR 003 §3.d.1 |
| 33 | Economía social | 20.000,00 | 4.000,000 | 4.000,00 | 4.000,00 | 110-19.1 |
| 34 | Economía social | 20.000,05 | 4.000,010 | 4.000,00 | 4.000,00 | 110-19.1 |
| 35 | Economía social | 250.000,00 | 50.000,000 | 4.000,00 | 4.000,00 | 110-19.1 |
| 36 | MAB | −5.000,00 | −1.000,000 | 10.000,00 | 0,00 | ADR 003 §4.1 |
| 37 | MAB | −0,01 | −0,002 | 10.000,00 | 0,00 | ADR 003 §4.1 |
| 38 | Nuevas | −5.000,00 | −1.000,000 | 4.000,00 | 0,00 | ADR 003 §4.1 |
| 39 | Nuevas | −0,01 | −0,002 | 4.000,00 | 0,00 | ADR 003 §4.1 |
| 40 | Economía social | −1.000,00 | −200,000 | 4.000,00 | 0,00 | ADR 003 §4.1 |
| 41 | Economía social | −0,01 | −0,002 | 4.000,00 | 0,00 | ADR 003 §4.1 |

## 3. Convenciones con las que se calculan los esperados

- **Un solo redondeo, al céntimo más próximo y mitad al alza** (`ADR 003` §3.d.1; el redondeo nativo
  de `money`). Con un tipo del 20 % sobre importes de dos decimales el producto lleva **milésimas**
  (cada céntimo de base aporta 0,002 de producto), pero nunca llega a un medio céntimo exacto, así que
  la frontera del redondeo se prueba con `0,004` (baja) y `0,006` (sube): los casos 5 y 6 en el MAB,
  17 y 18 en nuevas entidades y 30 en economía social fijan las dos orillas. Un truncamiento daría
  200,00 en el caso 6 y 0,00 en el 18, y este fichero espera 200,01 y 0,01.
- **Los topes son techos del resultado, no umbrales de renta.** No hay un importe de base por encima
  del cual la deducción desaparezca: hay un máximo del producto. Por eso cada tope se prueba en
  `u - 0,01`, `u` y `u + 0,01` de **la deducción**, traducidos a la base que los produce con
  `u ÷ 0,20`: `10.000 ÷ 0,20 = 50.000` (casos 8 a 12) y `4.000 ÷ 0,20 = 20.000` (casos 21 a 25 y 31
  a 34). Con bases de dos decimales, `u - 0,01` de la deducción es una base de `49.999,95` o
  `19.999,95` (que dan 9.999,99 y 3.999,99), `u` es `50.000,00` o `20.000,00` (que dan 10.000,00 y
  4.000,00) y `u + 0,01` es `50.000,05` o `20.000,05`, donde el producto exacto es 10.000,01 o
  4.000,01 y **es el tope, y no el redondeo, el que lo deja en 10.000,00 o 4.000,00**: con el tope
  comparado contra el producto exacto en `decimal` el resultado es el del tope (ADR 003 §3.c.2), y el
  caso 11 (`50.000,01`, producto 10.000,002) es el que separa la lectura del tope de la del redondeo
  solo, porque sin tope la salida también sería 10.000,00 y el caso 12 sí discrimina.
- **`u - 0,01` de la base es `u - 0,002` de la deducción en estos tres tipos.** Una base de
  `49.999,99` da 9.999,998, que redondeado es 10.000,00 y no 9.999,99 (caso 9): el céntimo que falta
  en la base no llega a un céntimo de deducción. El caso 8 con `49.999,95` sí baja el céntimo. Los
  casos 9, 22 y 32 fijan que el redondeo se aplica al producto y no al truncamiento.
- **El suelo en `$0` va en cada deducción por separado** (`ADR 003` §4.1 y el `Money.max` de la nota
  de redondeo de la spec): un importe negativo es un dato fuera de dominio del llamador (ADR 003
  §4.4) y el *scope* no devuelve una deducción negativa. Los casos 36 a 41 lo prueban con importes
  negativos literales, incluido el céntimo negativo `−$0.01`, que es el `u - 0,01` del importe cero.
- **`$0` se prueba en `$0.00` y en `$0.01`** (AGENTS.md §3 y `docs/PLAN.md` §3.E): los casos 1 y 2
  en el MAB, 15 y 16 en nuevas entidades y 27 y 28 en economía social. `$0.01` de base produce
  0,002 de deducción, que es `$0.00`: no hay deducción positiva hasta `$0.03` de base (0,006 → 0,01,
  caso 18).
- **El umbral de `$100,000.00` no es una frontera del *scope***. El art. 110-9.2 no recibe la
  inversión bruta sino «la cuantía invertida que supere la base máxima de la deducción prevista en el
  citado artículo 68.1»: la franquicia de 100.000 euros la resta el llamador y el *scope* recibe el
  exceso, que la spec congelada nombra `investment_exceeding_state_maximum_base`. La frontera se
  prueba por tanto **en el exceso**: una inversión de `$100,000.00` da un exceso de `$0.00` (caso 15),
  y una de `$100,000.01` da `$0.01` de exceso (caso 16), las dos con `$0.00` de deducción; `$0.03` de
  exceso (caso 18, inversión de `$100,000.03`) es el primer exceso que produce un céntimo. El lado
  `$99,999.99` de la franquicia es un exceso negativo (`−$0.01`, caso 39), que el suelo en `$0` deja
  en `$0.00`. Es una limitación de la interfaz congelada, no del cálculo, y queda anotada en el
  cierre del ticket.
- **Los requisitos de los apartados 2 no llegan al *scope*.** El 10 por 100 de participación del
  art. 110-8.2.a), la permanencia de dos años del art. 110-8.2.b), el domicilio social y fiscal en
  Aragón y la ausencia de gestión de patrimonio mobiliario o inmobiliario del art. 110-8.2.c), el
  40 por 100 del art. 110-19.2.1, las letras a) a c) del art. 110-19.2.2, la escritura pública del
  art. 110-19.2.3 y las permanencias de cinco años de los arts. 110-19.2.4 y 2.5 son hechos que
  acredita el llamador (`ADR 003` §4.2): la spec congelada no recibe ningún booleano de requisitos,
  así que este fichero no puede probarlos y lo deja anotado. La lectura literal que el llamador debe
  aplicar es que los umbrales son «no superior al 10 por 100» y «no podrá ser superior al 40 por 100»
  (el exactamente igual cumple) frente a «supere la base máxima» del art. 110-9.2 (el exactamente
  igual **no** da base: caso 15).
- **El art. 110-9.3 se resuelve en el llamador.** El acotado de la reinversión del art. 38.2 LIRPF
  («la parte de la reinversión que exceda del importe total obtenido en la transmisión») y la
  exclusión del art. 68.1 LIRPF, párrafo tercero («no formarán parte de la base de deducción las
  cantidades satisfechas … cuando respecto de tales cantidades el contribuyente practique una
  deducción establecida por la Comunidad Autónoma»), se aplican antes de la resta de la franquicia y
  llegan ya depurados en la misma magnitud `investment_exceeding_state_maximum_base` (nota de la spec
  congelada). El *scope* solo multiplica y topa.
- **No hay escala ni cadena de excepciones en este ticket.** Los tres preceptos son un producto
  topado: no traen tabla de tramos, ni columna «Cuota íntegra» que cerrar (las fronteras de la escala
  autonómica son del ticket `aragon_scale`), ni ningún `label` que se haga prevalecer sobre otro. La
  incompatibilidad de los arts. 110-8.3, 110-9.6 y 110-19.4 («para las mismas inversiones») no se
  modela dentro de los *scopes*: la elige el contribuyente y el llamador aporta `$0` en las que no
  aplica (`ADR 004` §2), así que no hay excepción que probar aquí y el cierre del ticket lo anota.
  Tampoco hay divisores, listas ni fechas en las entradas de esta spec.
- **El art. 110-19.4 cita «los artículos 110-8 y 110.9»**, con punto en lugar del guion. Es una
  errata del texto consolidado por «110-9» y no cambia ninguna cuantía: las tres deducciones se
  declaran incompatibles entre sí en los tres preceptos.

## 4. Segmento de empresas en expansión del MAB (art. 110-8): `$0.00` y el céntimo

```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_Zero_Base:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_Zero_Base:
  # Art. 110-8.1, frontera inferior: 20 % × $0.00 = 0,000 → $0.00.
  definition result.investment_in_mab_expansion_segment equals $0.00
  assertion result.mab_expansion_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_One_Cent_Base:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_One_Cent_Base:
  # «$0 se prueba en $0 y en $0.01» (AGENTS.md §3): 20 % × $0.01 = 0,002 de euro, que redondeado al
  # céntimo es $0.00. No hay deducción positiva hasta $0.03 de base (0,006 → 0,01).
  definition result.investment_in_mab_expansion_segment equals $0.01
  assertion result.mab_expansion_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_Five_Thousand:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_Five_Thousand:
  # Art. 110-8.1: «una deducción del 20 por 100 de las cantidades invertidas». 5.000,00 × 20 % =
  # 1.000,00 exactos, muy por debajo del tope de 10.000,00.
  definition result.investment_in_mab_expansion_segment equals $5,000.00
  assertion result.mab_expansion_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_Twenty_Five_Thousand:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_Twenty_Five_Thousand:
  # Caso medio: 25.000,00 × 20 % = 5.000,00, exactamente la mitad del tope de 10.000,00.
  definition result.investment_in_mab_expansion_segment equals $25,000.00
  assertion result.mab_expansion_investment_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_Rounding_Down_Thousandths:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_Rounding_Down_Thousandths:
  # Milésimas que bajan: 1.000,02 × 20 % = 200,004 → $200.00 (y no 200,01).
  definition result.investment_in_mab_expansion_segment equals $1,000.02
  assertion result.mab_expansion_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_Rounding_Up_Thousandths:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_Rounding_Up_Thousandths:
  # Milésimas que suben: 1.000,03 × 20 % = 200,006 → $200.01. Un truncamiento daría 200,00; el
  # redondeo al céntimo más próximo (ADR 003 §3.d.1) da 200,01.
  definition result.investment_in_mab_expansion_segment equals $1,000.03
  assertion result.mab_expansion_investment_deduction = $200.01
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Investment_Rounding_Up_Twelve_Thousandths:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Investment_Rounding_Up_Twelve_Thousandths:
  # 1.000,06 × 20 % = 200,012 → $200.01: doce milésimas también bajan al céntimo 200,01, que fija
  # que el redondeo es al céntimo más próximo y no a la milésima al alza del tipo.
  definition result.investment_in_mab_expansion_segment equals $1,000.06
  assertion result.mab_expansion_investment_deduction = $200.01
```

## 5. Tope de 10.000 euros del art. 110-8.1: fronteras en `u - 0,01`, `u` y `u + 0,01`

```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Below_By_A_Cent:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Below_By_A_Cent:
  # Tope 10.000,00, posición u - 0,01: base 10.000 ÷ 0,20 = 50.000,00 menos 0,05 de base da
  # 49.999,95 × 20 % = 9.999,990 → $9,999.99, un céntimo por debajo del tope.
  definition result.investment_in_mab_expansion_segment equals $49,999.95
  assertion result.mab_expansion_investment_deduction = $9,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Rounding_Reaches_It:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Rounding_Reaches_It:
  # 49.999,99 × 20 % = 9.999,998: el producto está por debajo del tope y el redondeo lo lleva al
  # tope, $10,000.00. Un truncamiento daría 9.999,99 y este caso lo descarta; además fija que el
  # redondeo y el tope no se suman (no hay 10.000,01).
  definition result.investment_in_mab_expansion_segment equals $49,999.99
  assertion result.mab_expansion_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_At_Threshold:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_At_Threshold:
  # Tope 10.000,00, posición u: 50.000,00 × 20 % = 10.000,000 exactos → $10,000.00. Es el único
  # punto en que la deducción iguala el tope sin que el tope actúe.
  definition result.investment_in_mab_expansion_segment equals $50,000.00
  assertion result.mab_expansion_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Above_By_A_Cent:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Above_By_A_Cent:
  # Tope 10.000,00, posición u + 0,01: 50.000,01 × 20 % = 10.000,002. El producto ya supera el
  # tope, pero el redondeo solo lo dejaría en 10.000,00; la salida es $10,000.00 por las dos vías.
  definition result.investment_in_mab_expansion_segment equals $50,000.01
  assertion result.mab_expansion_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Discriminating_Excess:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Discriminating_Excess:
  # Tope 10.000,00, posición u + 0,01 en la que el tope es el que decide: 50.000,05 × 20 % =
  # 10.000,010 exactos, que redondeados serían $10,000.01 y sin el tope la salida sería ese céntimo
  # de más. Con «El importe máximo de esta deducción es de 10.000 euros» la salida es $10,000.00.
  definition result.investment_in_mab_expansion_segment equals $50,000.05
  assertion result.mab_expansion_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Far_Above:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_Far_Above:
  # Muy por encima del tope: 500.000,00 × 20 % = 100.000,00, veinte veces el máximo → $10,000.00.
  definition result.investment_in_mab_expansion_segment equals $500,000.00
  assertion result.mab_expansion_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_One_Million:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Cap_Ten_Thousand_One_Million:
  # Un millón de base: 1.000.000,00 × 20 % = 200.000,00 → tope $10,000.00. Fija que el tope no se
  # aplica a la base antes del producto (20 % × 50.000,00 daría lo mismo, pero el orden importa en
  # los casos de milésimas de la sección 4).
  definition result.investment_in_mab_expansion_segment equals $1,000,000.00
  assertion result.mab_expansion_investment_deduction = $10,000.00
```

## 6. Entidades nuevas o de reciente creación (art. 110-9): franquicia de 100.000 euros y tope de 4.000

```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Excess_Zero_At_State_Base_Maximum:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Excess_Zero_At_State_Base_Maximum:
  # Art. 110-9.2: la deducción procede «únicamente sobre la cuantía invertida que supere la base
  # máxima de la deducción prevista en el citado artículo 68.1». Con una inversión de $100,000.00 —la
  # base máxima del art. 68.1 LIRPF— el exceso que recibe el scope es $0.00 y la deducción $0.00: el
  # umbral de 100.000,00 es frontera por su lado inferior sin deducción.
  definition result.investment_exceeding_state_maximum_base equals $0.00
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Excess_One_Cent_Above_State_Base:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Excess_One_Cent_Above_State_Base:
  # Inversión de $100,000.01: exceso $0.01. 0,01 × 20 % = 0,002 de euro → $0.00. El primer céntimo
  # por encima de la franquicia todavía no da deducción.
  definition result.investment_exceeding_state_maximum_base equals $0.01
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Excess_Two_Cents_Above_State_Base:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Excess_Two_Cents_Above_State_Base:
  # Inversión de $100,000.02: exceso $0.02. 0,02 × 20 % = 0,004 → $0.00 (el redondeo baja).
  definition result.investment_exceeding_state_maximum_base equals $0.02
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Excess_Three_Cents_First_Cent_Of_Deduction:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Excess_Three_Cents_First_Cent_Of_Deduction:
  # Inversión de $100,000.03: exceso $0.03. 0,03 × 20 % = 0,006 → $0.01. Es el primer importe por
  # encima de la franquicia de 100.000,00 que produce deducción.
  definition result.investment_exceeding_state_maximum_base equals $0.03
  assertion result.new_company_investment_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Excess_Ten_Thousand:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Excess_Ten_Thousand:
  # Exceso de 10.000,00 (inversión de 110.000,00) × 20 % = 2.000,00, por debajo del tope de 4.000.
  definition result.investment_exceeding_state_maximum_base equals $10,000.00
  assertion result.new_company_investment_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Excess_Rounding_Up_Thousandths:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Excess_Rounding_Up_Thousandths:
  # 1.000,03 × 20 % = 200,006 → $200.01.
  definition result.investment_exceeding_state_maximum_base equals $1,000.03
  assertion result.new_company_investment_deduction = $200.01
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Below_By_A_Cent:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Below_By_A_Cent:
  # Tope 4.000,00, posición u - 0,01: 19.999,95 × 20 % = 3.999,990 → $3,999.99.
  definition result.investment_exceeding_state_maximum_base equals $19,999.95
  assertion result.new_company_investment_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Rounding_Reaches_It:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Rounding_Reaches_It:
  # 19.999,99 × 20 % = 3.999,998: el redondeo lo lleva al tope, $4,000.00 (un truncamiento daría
  # 3.999,99).
  definition result.investment_exceeding_state_maximum_base equals $19,999.99
  assertion result.new_company_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_At_Threshold:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_At_Threshold:
  # Tope 4.000,00, posición u: 20.000,00 × 20 % = 4.000,000 exactos → $4,000.00.
  definition result.investment_exceeding_state_maximum_base equals $20,000.00
  assertion result.new_company_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Above_By_A_Cent:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Above_By_A_Cent:
  # Tope 4.000,00, posición u + 0,01 con el tope decidiendo: 20.000,05 × 20 % = 4.000,010, que
  # redondeado sería $4,000.01 y sin el tope la salida sería ese céntimo de más. Con «El importe
  # máximo de esta deducción es de 4.000 euros» la salida es $4,000.00. La posición u + 0,01 en su
  # forma mínima (20.000,01 × 20 % = 4.000,002) da lo mismo por las dos vías.
  definition result.investment_exceeding_state_maximum_base equals $20,000.05
  assertion result.new_company_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Far_Above:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Cap_Four_Thousand_Far_Above:
  # Exceso de 500.000,00 (inversión de 600.000,00) × 20 % = 100.000,00 → tope $4,000.00.
  definition result.investment_exceeding_state_maximum_base equals $500,000.00
  assertion result.new_company_investment_deduction = $4,000.00
```

## 7. Entidades de la economía social (art. 110-19): `$0.00` y tope de 4.000

```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Zero_Contribution:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Zero_Contribution:
  # Art. 110-19.1, frontera inferior: 20 % × $0.00 = 0,000 → $0.00.
  definition result.social_economy_contributions equals $0.00
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_One_Cent_Contribution:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_One_Cent_Contribution:
  # 20 % × $0.01 = 0,002 → $0.00: el céntimo de aportación no genera deducción.
  definition result.social_economy_contributions equals $0.01
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Hundred_Contribution:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Hundred_Contribution:
  # Aportación de 100,00 × 20 % = 20,00 exactos.
  definition result.social_economy_contributions equals $100.00
  assertion result.social_economy_investment_deduction = $20.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Rounding_Up_Thousandths:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Rounding_Up_Thousandths:
  # 1.000,03 × 20 % = 200,006 → $200.01 (un truncamiento daría 200,00).
  definition result.social_economy_contributions equals $1,000.03
  assertion result.social_economy_investment_deduction = $200.01
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Below_By_A_Cent:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Below_By_A_Cent:
  # Tope 4.000,00, posición u - 0,01: 19.999,95 × 20 % = 3.999,990 → $3,999.99.
  definition result.social_economy_contributions equals $19,999.95
  assertion result.social_economy_investment_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Rounding_Reaches_It:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Rounding_Reaches_It:
  # 19.999,99 × 20 % = 3.999,998 → el redondeo lo lleva al tope, $4,000.00.
  definition result.social_economy_contributions equals $19,999.99
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_At_Threshold:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_At_Threshold:
  # Tope 4.000,00, posición u: 20.000,00 × 20 % = 4.000,000 exactos → $4,000.00.
  definition result.social_economy_contributions equals $20,000.00
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Above_By_A_Cent:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Above_By_A_Cent:
  # Tope 4.000,00, posición u + 0,01 con el tope decidiendo: 20.000,05 × 20 % = 4.000,010, que
  # redondeado sería $4,000.01; el tope lo deja en $4,000.00.
  definition result.social_economy_contributions equals $20,000.05
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Far_Above:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Cap_Four_Thousand_Far_Above:
  # Aportación de 250.000,00 × 20 % = 50.000,00 → tope $4,000.00. Con este tope, la aportación a
  # partir de la cual la deducción ya es siempre el máximo es 20.000,00.
  definition result.social_economy_contributions equals $250,000.00
  assertion result.social_economy_investment_deduction = $4,000.00
```

## 8. La clase `negative_money`: importes negativos literales

Un importe negativo es un dato fuera de dominio del llamador (`ADR 003` §4.4) y el *scope* no
devuelve una deducción negativa: el suelo en `$0` de cada deducción (`ADR 003` §4.1) lo deja en
`$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Negative_Investment:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Negative_Investment:
  # Importe negativo literal: −5.000,00 × 20 % = −1.000,00, que el suelo en $0 deja en $0.00.
  definition result.investment_in_mab_expansion_segment equals -$5,000.00
  assertion result.mab_expansion_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Negative_One_Cent:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Negative_One_Cent:
  # El céntimo negativo, u - 0,01 del importe cero: −0,01 × 20 % = −0,002 → $0.00 y nunca −$0.00.
  definition result.investment_in_mab_expansion_segment equals -$0.01
  assertion result.mab_expansion_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Negative_Excess:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Negative_Excess:
  # Exceso negativo literal: una inversión de $99,999.99 —el lado u - 0,01 de la franquicia de
  # 100.000,00— deja un exceso de −$0.01, y −0,01 × 20 % = −0,002 → $0.00. El llamador no debería
  # entregarlo, pero el scope no devuelve una deducción negativa.
  definition result.investment_exceeding_state_maximum_base equals -$0.01
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Negative_Excess_Large:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Negative_Excess_Large:
  # −5.000,00 × 20 % = −1.000,00 → $0.00.
  definition result.investment_exceeding_state_maximum_base equals -$5,000.00
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Negative_Contribution:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Negative_Contribution:
  # Aportación negativa literal: −1.000,00 × 20 % = −200,00 → $0.00.
  definition result.social_economy_contributions equals -$1,000.00
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Negative_One_Cent:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Negative_One_Cent:
  # Aportación de −$0.01: −0,002 → $0.00.
  definition result.social_economy_contributions equals -$0.01
  assertion result.social_economy_investment_deduction = $0.00
```

## 9. La clase `zero_divisor`: el `$0.00` en la magnitud que hace de base

Los tres *scopes* no dividen por ninguna entrada (el 20 por 100 es una constante de la ley, no un
divisor que llegue del llamador), pero la clase `zero_divisor` del ticket se evidencia en la magnitud
que sí es una base: `investment_exceeding_state_maximum_base` a `$0.00`, que es el valor de la
entrada cuando la inversión iguala exactamente la base máxima estatal. Los tres casos de esta sección
reafirman los de las secciones 6 y 7 y dejan el `$0.00` de la base escrito como `definition` propia,
que es lo que la clase exige.

```catala
#[test]
declaration scope Test_Oracle_Aragon_New_Company_Zero_Base_No_Division:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction
scope Test_Oracle_Aragon_New_Company_Zero_Base_No_Division:
  # Único divisor del 20 por 100 es el 100 del tipo, constante legal: con la base a $0.00 no hay
  # cociente que blindar y el producto es 0 → $0.00.
  definition result.investment_exceeding_state_maximum_base equals $0.00
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Mab_Expansion_Zero_Base_No_Division:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction
scope Test_Oracle_Aragon_Mab_Expansion_Zero_Base_No_Division:
  # Base a $0.00 en el MAB: 20 % × 0 = 0 → $0.00, sin ningún divisor del llamador en juego.
  definition result.investment_in_mab_expansion_segment equals $0.00
  assertion result.mab_expansion_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_Social_Economy_Zero_Base_No_Division:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction
scope Test_Oracle_Aragon_Social_Economy_Zero_Base_No_Division:
  # Aportación a $0.00: 20 % × 0 = 0 → $0.00.
  definition result.social_economy_contributions equals $0.00
  assertion result.social_economy_investment_deduction = $0.00
```
