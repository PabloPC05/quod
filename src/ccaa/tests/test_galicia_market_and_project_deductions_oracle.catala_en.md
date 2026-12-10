> Using Galicia_market_and_project_deductions

# Tests (Oracle) — W2-GA-08 Deducción por inversión en el mercado alternativo bolsista y en proyectos de especial interés

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado de
la Comunidad Autónoma de Galicia (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests. La spec que se prueba es la `catala-metadata` congelada por el Planner (huella
`dcf22dacdceab0ff83387754f4f005a3f42e7eb46984c926d34f527a8a4480ff`).

## Texto de partida (cita literal)

- Art. 5.Once.1, párrafo primero: «Los contribuyentes podrán deducir en la cuota íntegra autonómica,
  y con un límite de 4.000 euros, el 15 % de las cantidades invertidas durante el ejercicio en la
  adquisición de acciones como consecuencia de acuerdos de ampliación de capital suscritos por medio
  del segmento de empresas en expansión del mercado alternativo bolsista, aprobado por acuerdo del
  Consejo de Ministros de 30 de diciembre de 2005».
- Art. 5.Once.1, párrafo segundo: «La deducción total calculada conforme al párrafo anterior se
  prorrateará por partes iguales en el ejercicio en que se realice la inversión y en los tres
  ejercicios siguientes».
- Art. 5.Once.2: «Para poder aplicar la deducción a que se refiere el apartado 1 han de cumplirse los
  requisitos siguientes: a) La participación conseguida por el contribuyente en la sociedad objeto de
  la inversión no puede ser superior al 10 % de su capital social. b) Las acciones adquiridas deben
  mantenerse en el patrimonio del contribuyente durante un periodo de tres años, como mínimo. c) La
  sociedad objeto de la inversión debe tener el domicilio social y fiscal en Galicia, y no debe tener
  como actividad principal la gestión de un patrimonio mobiliario o inmobiliario […]. d) Las
  operaciones en que sea de aplicación la deducción deben formalizarse en escritura pública, en la
  cual ha de especificarse la identidad de los inversores y el importe de la inversión respectiva».
- Art. 5.Once.3: «El incumplimiento de los requisitos anteriores comporta la pérdida del beneficio
  fiscal».
- Art. 5.Once.4: «La deducción contenida en este apartado resultará incompatible, para las mismas
  inversiones, con las deducciones previstas en los apartados 9 y 10 anteriores».
- Art. 5.Veintiuno: «Los contribuyentes podrán deducir en la cuota íntegra autonómica el 20 % de las
  cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales,
  a consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, de aquellas
  entidades que tengan por objeto social exclusivo la realización de proyectos que sean declarados de
  especial interés público, social o económico, a los que se refieren los artículos 17 y 20 de la Ley
  2/2024, de 7 de noviembre, de promoción de los beneficios sociales y económicos de los proyectos que
  utilizan los recursos naturales de Galicia. El porcentaje de deducción prevista en este epígrafe se
  aplicará sobre una base máxima de 10.000 euros para cada entidad, con independencia de que la
  inversión se realice en uno o en varios periodos impositivos. Esta deducción es incompatible con
  cualquier otra prevista en este artículo y que resulte de aplicación por la misma inversión en
  capital».

## Las dos naturalezas del tope, que es el nudo del ticket

Los dos artículos topan cosas distintas y confundirlos es el error de moldeado más probable:

1. **Art. 5.Once: el tope acota la deducción, no la base.** El texto dice «con un límite de 4.000
   euros, el 15 % de las cantidades invertidas»: los 4.000 euros son el máximo del 15 %, de modo que
   una base de 4.000,01 € no topa en nada —su 15 % es 600,0015 → $600.00—. El tope solo empieza a
   morder a partir de una base de 4.000 ÷ 0,15 = 26.666,666… €.
2. **Art. 5.Veintiuno: el tope acota la base.** El texto dice «se aplicará sobre una base máxima de
   10.000 euros para cada entidad»: la base se recorta a 10.000,00 € y la deducción máxima posible es
   su 20 %, $2,000.00. Una base de 10.000,01 € ya está topada y la deducción no crece ni un céntimo.

### Art. 5.Once: el prorrateo es posterior al tope y es de cuatro ejercicios

El párrafo segundo prorratea «la deducción total calculada conforme al párrafo anterior», y el
párrafo anterior es el que lleva el límite de 4.000 euros. Por tanto el orden legal es
**producto → tope → prorrateo**, no «prorrateo y luego tope»: la deducción de cada uno de los cuatro
ejercicios es como máximo 4.000 ÷ 4 = $1,000.00, y no $4,000.00. El caso de base $40,000.00 lo
discrimina sin ambigüedad: el 15 % es $6,000.00, el tope lo deja en $4,000.00 y el prorrateo en
$1,000.00 por ejercicio; dividir primero y topar después daría $1,500.00 y no topar nunca daría
$4,000.00.

«En el ejercicio en que se realice la inversión y en los tres ejercicios siguientes» son **cuatro
ejercicios**, así que el divisor es 4, literal del texto. El `output` del scope es el importe de **un
ejercicio**, no el total: con una base de $10,000.00 la salida es $375.00 (1.500,00 ÷ 4) y no
$1,500.00.

El reparto se compone en `decimal` y se convierte a `money` una sola vez (`rounding_notes` del ticket
y ADR 003 §3.d.1), pero **también el producto del 15 % se arrastra sin redondear**: la «deducción
total» del párrafo segundo no es un importe que el texto fije en euros —el BOE la define por remisión
(«calculada conforme al párrafo anterior») y el Manual práctico de Renta 2025 de la AEAT solo añade
que «el límite máximo de la deducción es de 4.000 euros» y que «la deducción total así calculada se
prorrateará por partes iguales en el ejercicio en el que se realice la inversión y en los tres
ejercicios siguientes», sin ejemplo y sin dos decimales—, así que el ADR 003 §3.c.2 no la alcanza: su
`money` intermedio es un importe que la ley fija o nombra como base, no el producto derivado que la
ley solo divide. La cadena es, por tanto, `salida = redondeo(1,00 × min(0,15 × B, 4.000,00) ÷ 4)`,
con el tope entrando en `decimal` sobre la misma cadena exacta (4.000,00 no tiene fracción de
céntimo, así que `Decimal.min` no pierde precisión) y con un único redondeo en el último paso.
Redondear antes la «deducción total» encadenaría dos redondeos sobre una magnitud que el texto
describe como única (§3.c.3) y se aparta de la AEAT, que arrastra la cadena y redondea una sola vez
al final (§3.d.1, contrastes c02, c10 y c13 del Manual).

Los casos de céntimo fijan ese único redondeo: `$10,000.13` → 1.500,0195 ÷ 4 = 375,004875 →
$375.00 (redondear antes la deducción total daba 1.500,02 ÷ 4 = 375,005 → $375.01), `$10,000.07` →
1.500,0105 ÷ 4 = 375,002625 → $375.00 y `$10,000.40` → 1.500,06 ÷ 4 = 375,015 → $375.02, que es el
medio céntimo exacto redondeado alejándose de cero (ADR 003 §3). En el extremo pequeño de la tabla,
los dos casos que separan las dos cadenas son `$0.90` (0,135 ÷ 4 = 0,03375 → $0.03 frente a
0,14 ÷ 4 = 0,035 → $0.04) y `$0.10` (0,015 ÷ 4 = 0,00375 → $0.00 frente a 0,02 ÷ 4 = 0,005 →
$0.01).

### El 10 % y los tres años no son magnitudes del módulo

La spec congelada colapsa las letras a) a d) del art. 5.Once.2 en un único `input
requirements_met content boolean`, y los arts. 17 y 20 de la Ley 2/2024 y el «objeto social
exclusivo» del art. 5.Veintiuno en el mismo `input`. Ni el 10 % de participación ni el plazo de tres
años ni el 20 % ni el 15 % son, por tanto, umbrales computables desde un test: se prueban las dos
polaridades del booleano y una por cada letra del art. 5.Once.2 (todos los casos dan $0.00, que es la
«pérdida del beneficio fiscal» del art. 5.Once.3). Los umbrales en sí quedan documentados aquí y su
comprobación pertenece a quien construye el booleano, fuera de este módulo.

El 15 % y el 20 % sí se prueban como coeficiente, porque se verifican en el céntimo por el importe
resultante: un 15 % mal escrito da un valor distinto en todos los casos con base no topada, y un 20 %
aplicado sobre 10.000,00 € da $2,000.00 y no $1,000.00.

### Negativos: la deducción nunca es negativa (ADR 003 §4.1)

Una «cantidad invertida» negativa está fuera de dominio y el texto no manda acotar la deducción donde
no lo dice, pero la regla de deducciones de la Oleada 2 (ADR 003 §4.1, redacción del 2026-12-10) es
explícita: «toda deducción en cuota (estatal o autonómica) es una minoración y su importe nunca es
negativo: si una entrada fuera de dominio […] diera un resultado negativo, la salida se acota en
`$0`». Los casos negativos se esperan, por tanto, en $0.00. Se deja constancia de la lectura
alternativa (conservar el signo, que daría -$37.50 y -$200.00) en el cierre del ticket.

### `zero_divisor`

`zero_divisor_fields` está vacío en este ticket, y con razón: el único divisor del artículo es el 4
del prorrateo, que es literal y nunca vale cero. La evidencia de la clase es la base a `$0.00` con
divisor 4 y con el tope en juego (casos `Base_Cero` de los dos scopes): no hay cociente indefinido ni
`Conflict`, la deducción es $0.00. Un reparto que se implementara como «base entre total» (en lugar
de «total entre 4») dividiría por cero exactamente en ese caso.

## Fronteras

El tope de $4,000.00 del art. 5.Once se aplica a la deducción, así que su frontera se calcula desde
dentro: el importe en que el producto iguala el tope.

| Tope | Base en que el producto iguala el tope | u − 0,01 (producto → total exacto → salida) | u (producto) | u + 0,01 (producto → total exacto) |
| ---: | :--- | :--- | :--- | :--- |
| $4,000.00 (5.Once.1) | 4.000 ÷ 0,15 = 26.666,666… | B = 26.666,60 → 3.999,99 → $1,000.00 por ejercicio (26.666,40 → 3.999,96 → $999.99) | B = 26.666,66 → 3.999,999 → 999,99975 → $1,000.00 | B = 26.666,67 → 4.000,0005 → tope 4.000,00 → $1,000.00 |
| $10,000.00 (5.Veintiuno) | la base es el tope | B = 9.999,99 → 1.999,998 → $2,000.00 | B = 10.000,00 → 2.000,00 → $2,000.00 | B = 10.000,01 → base topada → $2,000.00 |

El tope del art. 5.Once no tiene frontera exacta en céntimos (4.000 ÷ 0,15 no es un número entero de
céntimos) y además el prorrateo la difumina: entre 26.666,60 y 26.666,66 la salida ya es $1,000.00.
Por eso el céntimo que se hace visible se busca por abajo, en 26.666,40, y el tope mordiendo sin
ambigüedad en 40.000,00 y 100.000,00. En 26.666,67 el producto exacto (4.000,0005) ya supera el tope
por su propio importe y no hace falta redondearlo: el redondeo previo del producto lo habría subido a
4.000,01, y el tope legal lo devuelve igualmente a 4.000,00.

## Cálculo a mano: art. 5.Once (`GaliciaExpansionMarketInvestmentDeduction`)

Cadena: `producto = 0,15 × B`, `total = min(producto, 4.000,00)` en `decimal` y
`salida = redondeo(1,00 × total ÷ 4)`, con **un solo redondeo, el último**: la «deducción total» no es
un importe que el texto fije en euros, así que no se redondea antes de dividir (ADR 003 §3.c.2 y
§3.d.1). Con `requirements_met` falso la salida es $0.00 (art. 5.Once.3), y la deducción se acota a
$0.00 si el resultado fuera negativo (ADR 003 §4.1).

| Caso | B | Requisitos | 15 % de B | Tope 4.000 | total | total ÷ 4 | Esperado |
| :--- | ---: | :---: | ---: | ---: | ---: | ---: | ---: |
| Base cero | $0.00 | sí | 0,00 | — | 0,00 | 0,00 | $0.00 |
| Base cero sin requisitos | $0.00 | no | 0,00 | — | — | — | $0.00 |
| Base negativa | -$1,000.00 | sí | -150,00 | no llega | -150,00 | -37,50 → acotado | $0.00 |
| Base negativa sin requisitos | -$2,000.00 | no | -300,00 | — | — | — | $0.00 |
| Sin requisitos (letra a) | $10,000.00 | no | 1.500,00 | no llega | — | — | $0.00 |
| Sin requisitos (letra b) | $10,000.00 | no | 1.500,00 | no llega | — | — | $0.00 |
| Sin requisitos (letra c) | $10,000.00 | no | 1.500,00 | no llega | — | — | $0.00 |
| Sin requisitos (letra d) | $10,000.00 | no | 1.500,00 | no llega | — | — | $0.00 |
| Sin requisitos, tope superado | $100,000.00 | no | 15.000,00 | muerde | — | — | $0.00 |
| Base de diez céntimos | $0.10 | sí | 0,015 | no llega | 0,015 | 0,00375 | $0.00 |
| Base de noventa céntimos | $0.90 | sí | 0,135 | no llega | 0,135 | 0,03375 | $0.03 |
| Base de un euro | $1.00 | sí | 0,15 | no llega | 0,15 | 0,0375 | $0.04 |
| Base intermedia exacta | $3,000.00 | sí | 450,00 | no llega | 450,00 | 112,50 | $112.50 |
| Base de diez mil | $10,000.00 | sí | 1.500,00 | no llega | 1.500,00 | 375,00 | $375.00 |
| Base de veinte mil | $20,000.00 | sí | 3.000,00 | no llega | 3.000,00 | 750,00 | $750.00 |
| Fracción de céntimo | $10,000.13 | sí | 1.500,0195 | no llega | 1.500,0195 | 375,004875 | $375.00 |
| Medio céntimo exacto al alza | $10,000.40 | sí | 1.500,06 | no llega | 1.500,06 | 375,015 → 375,02 | $375.02 |
| Medio céntimo a la baja | $10,000.07 | sí | 1.500,0105 | no llega | 1.500,0105 | 375,002625 | $375.00 |
| u − 0,01 del tope | $26,666.60 | sí | 3.999,99 | no llega | 3.999,99 | 999,9975 → 1.000,00 | $1,000.00 |
| Frontera visible por abajo | $26,666.40 | sí | 3.999,96 | no llega | 3.999,96 | 999,99 | $999.99 |
| u del tope | $26,666.66 | sí | 3.999,999 | no llega | 3.999,999 | 999,99975 → 1.000,00 | $1,000.00 |
| u + 0,01 del tope | $26,666.67 | sí | 4.000,0005 | muerde (0,0005) | 4.000,00 | 1.000,00 | $1,000.00 |
| Tope mordiendo | $40,000.00 | sí | 6.000,00 | muerde | 4.000,00 | 1.000,00 | $1,000.00 |
| Tope muy superado | $100,000.00 | sí | 15.000,00 | muerde | 4.000,00 | 1.000,00 | $1,000.00 |

## Cálculo a mano: art. 5.Veintiuno (`GaliciaSpecialInterestProjectInvestmentDeduction`)

Cadena: `base_acotada = min(B, 10.000,00)`, `salida = redondeo(0,20 × base_acotada)`, un solo
producto y una sola conversión a `money` (`rounding_notes` del ticket). No hay prorrateo: el artículo
no lo prevé.

| Caso | B | Requisitos | base acotada | 20 % de la base acotada | Esperado |
| :--- | ---: | :---: | ---: | ---: | ---: |
| Base cero | $0.00 | sí | 0,00 | 0,00 | $0.00 |
| Base cero sin requisitos | $0.00 | no | — | — | $0.00 |
| Base negativa | -$1,000.00 | sí | — | -200,00 → 0,00 | $0.00 |
| Base negativa sin requisitos | -$2,000.00 | no | — | — | $0.00 |
| Sin requisitos | $50,000.00 | no | — | — | $0.00 |
| Objeto social no exclusivo | $10,000.00 | no | — | — | $0.00 |
| Base de mil | $1,000.00 | sí | 1.000,00 | 200,00 | $200.00 |
| Redondeo a la baja | $1,000.01 | sí | 1.000,01 | 200,002 → 200,00 | $200.00 |
| Redondeo al alza | $1,000.03 | sí | 1.000,03 | 200,006 → 200,01 | $200.01 |
| Mitad del tope | $5,000.00 | sí | 5.000,00 | 1.000,00 | $1,000.00 |
| Sin prorrateo | $8,000.00 | sí | 8.000,00 | 1.600,00 | $1,600.00 |
| u − 0,01 del tope | $9,999.99 | sí | 9.999,99 | 1.999,998 → 2.000,00 | $2,000.00 |
| u del tope | $10,000.00 | sí | 10.000,00 | 2.000,00 | $2,000.00 |
| u + 0,01 del tope | $10,000.01 | sí | 10.000,00 | 2.000,00 | $2,000.00 |
| Tope muy superado | $50,000.00 | sí | 10.000,00 | 2.000,00 | $2,000.00 |

## Casos

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Cero:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Cero:
  # Base a $0,00 con el divisor literal 4 en juego: 0,15 × 0 = 0,00, el tope no muerde y el
  # prorrateo de 0,00 entre cuatro ejercicios es 0,00 sin cociente indefinido (`zero_divisor`).
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Cero_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Cero_Sin_Requisitos:
  # Con la letra a) del art. 5.Once.2 incumplida no hay beneficio fiscal que prorratear («pérdida
  # del beneficio fiscal», art. 5.Once.3): 0,00.
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Negativa:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Negativa:
  # Cantidad invertida negativa, fuera de dominio: 0,15 × (-1.000,00) = -150,00 y su cuarta parte
  # -37,50, pero una deducción en cuota nunca es negativa (ADR 003 §4.1): se acota en 0,00.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Negativa_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Negativa_Sin_Requisitos:
  # Base negativa y requisitos incumplidos: no hay deducción ni por el art. 5.Once.1 ni por el
  # apartado 3; 0,00.
  definition result.investment_deduction_base equals -$2,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Participacion_Diez_Por_Ciento:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Participacion_Diez_Por_Ciento:
  # Art. 5.Once.2.a) incumplida: la participación conseguida supera el 10 % del capital social. El
  # 15 % de 10.000,00 serían 1.500,00 y su cuarta parte 375,00, pero sin la letra a) la deducción
  # se pierde (art. 5.Once.3): 0,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Mantenimiento_Tres_Anios:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Mantenimiento_Tres_Anios:
  # Art. 5.Once.2.b) incumplida: las acciones no se mantienen los tres años mínimos. La pérdida del
  # beneficio deja la deducción en 0,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Domicilio_Galicia:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Domicilio_Galicia:
  # Art. 5.Once.2.c) incumplida: la sociedad no tiene el domicilio social y fiscal en Galicia (o su
  # actividad principal es la gestión de un patrimonio mobiliario o inmobiliario). 0,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Escritura_Publica:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Requisito_Escritura_Publica:
  # Art. 5.Once.2.d) incumplida: la operación no se ha formalizado en escritura pública con la
  # identidad de los inversores y su importe. 0,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Sin_Requisitos_Tope_Superado:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Sin_Requisitos_Tope_Superado:
  # Aunque el tope muerda, sin requisitos no hay deducción: 0,15 × 100.000,00 sería 15.000,00 y el
  # tope 4.000,00, pero la letra a) del art. 5.Once.2 incumplida deja la salida en 0,00.
  definition result.investment_deduction_base equals $100,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Un_Euro:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Un_Euro:
  # Base mínima con céntimos: 0,15 × 1,00 = 0,15, el tope no llega y el prorrateo 0,15 ÷ 4 =
  # 0,0375 se redondea una sola vez al final: 0,04. La deducción total no se redondea antes de
  # dividir (ADR 003 §3.d.1).
  definition result.investment_deduction_base equals $1.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.04
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Diez_Centimos:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Diez_Centimos:
  # Diez céntimos invertidos: 0,15 × 0,10 = 0,015 y 0,015 ÷ 4 = 0,00375, por debajo del medio
  # céntimo, así que la deducción del ejercicio es 0,00. Redondear antes la deducción total daría
  # 0,02 ÷ 4 = 0,005 → 0,01: este caso y el siguiente separan las dos lecturas (ADR 003 §3.d.1).
  definition result.investment_deduction_base equals $0.10
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Noventa_Centimos:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Noventa_Centimos:
  # Noventa céntimos: 0,15 × 0,90 = 0,135 y 0,135 ÷ 4 = 0,03375, que redondea a 0,03. Redondear
  # antes la deducción total (0,135 → 0,14) daría 0,14 ÷ 4 = 0,035 → 0,04. Es el caso que fija el
  # redondeo único del último paso (ADR 003 §3.d.1).
  definition result.investment_deduction_base equals $0.90
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Tres_Mil:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Tres_Mil:
  # Punto intermedio sin tope: 0,15 × 3.000,00 = 450,00 y 450,00 ÷ 4 = 112,50 exacto.
  definition result.investment_deduction_base equals $3,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $112.50
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Diez_Mil:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Diez_Mil:
  # El `output` es la cuarta parte del prorrateo, no la deducción total: 0,15 × 10.000,00 = 1.500,00
  # y 1.500,00 ÷ 4 = 375,00. Una salida de 1.500,00 revelaría que no se ha prorrateado.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Veinte_Mil:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Base_Veinte_Mil:
  # Todavía por debajo de la base en que el tope muerde (26.666,666…): 0,15 × 20.000,00 = 3.000,00 y
  # 3.000,00 ÷ 4 = 750,00. Fija el divisor 4 del texto: con 3 ejercicios daría 1.000,00 y con 5,
  # 600,00.
  definition result.investment_deduction_base equals $20,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Prorrateo_Medio_Centimo_Al_Alza:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Prorrateo_Medio_Centimo_Al_Alza:
  # Medio céntimo exacto sobre la cadena completa: 0,15 × 10.000,40 = 1.500,06 y
  # 1.500,06 ÷ 4 = 375,015, que se redondea alejándose de cero a 375,02 (ADR 003 §3 y §3.d.1).
  # Es el punto exacto del único redondeo, con el producto sin redondear antes de dividir.
  definition result.investment_deduction_base equals $10,000.40
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $375.02
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Prorrateo_Medio_Centimo_A_La_Baja:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Prorrateo_Medio_Centimo_A_La_Baja:
  # 0,15 × 10.000,07 = 1.500,0105 y 1.500,0105 ÷ 4 = 375,002625, por debajo del medio céntimo:
  # 375,00. Con el caso anterior deja clavado que el reparto se compone en `decimal` y se convierte
  # una sola vez.
  definition result.investment_deduction_base equals $10,000.07
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Prorrateo_Redondeo_Unico:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Prorrateo_Redondeo_Unico:
  # Caso que separa las dos cadenas a escala de miles: 0,15 × 10.000,13 = 1.500,0195 y
  # 1.500,0195 ÷ 4 = 375,004875, que redondea a 375,00. Redondear antes la deducción total daría
  # 1.500,02 ÷ 4 = 375,005 → 375,01.
  definition result.investment_deduction_base equals $10,000.13
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Menos_Un_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Menos_Un_Centimo:
  # u − 0,01 del tope de 4.000 euros, calculado desde dentro de la deducción: 0,15 × 26.666,60 =
  # 3.999,99 y el tope no muerde; 3.999,99 ÷ 4 = 999,9975 → 1.000,00.
  definition result.investment_deduction_base equals $26,666.60
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Frontera_Visible_Por_Abajo:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Frontera_Visible_Por_Abajo:
  # El céntimo en que la salida todavía no llega a 1.000,00: 0,15 × 26.666,40 = 3.999,96 y
  # 3.999,96 ÷ 4 = 999,99. Es la frontera observable del tope, porque la del producto (26.666,666…)
  # no cae en un céntimo y el prorrateo la difumina.
  definition result.investment_deduction_base equals $26,666.40
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Exacto:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Exacto:
  # u del tope de 4.000 euros: 0,15 × 26.666,66 = 3.999,999 → 4.000,00, que cabe entero en el
  # «límite de 4.000 euros» (ADR 003 §1.2) y se prorratea en 1.000,00.
  definition result.investment_deduction_base equals $26,666.66
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Mas_Un_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Mas_Un_Centimo:
  # u + 0,01 del tope: 0,15 × 26.666,67 = 4.000,0005 y el límite de 4.000 euros lo deja en
  # 4.000,00, es decir 1.000,00 por ejercicio. La deducción no crece ni un céntimo más.
  definition result.investment_deduction_base equals $26,666.67
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Muerde:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Muerde:
  # Tope mordiendo sin ambigüedad de redondeo y con el orden legal a la vista: 0,15 × 40.000,00 =
  # 6.000,00, el límite lo deja en 4.000,00 y el prorrateo en 1.000,00 por ejercicio. Dar 1.500,00
  # sería prorratear antes de topar; dar 4.000,00, no prorratear.
  definition result.investment_deduction_base equals $40,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Muy_Superado:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Mercado_Tope_Muy_Superado:
  # 0,15 × 100.000,00 = 15.000,00 se queda en el tope de 4.000,00 y el ejercicio deduce 1.000,00.
  # La deducción por ejercicio no depende del tamaño de la inversión a partir de 26.666,666… €.
  definition result.investment_deduction_base equals $100,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Base_Cero:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Base_Cero:
  # Base a $0,00: la base acotada es 0,00 y el 20 % es 0,00. El artículo no tiene divisor, así que
  # tampoco hay `zero_divisor` que blindar aquí.
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Base_Cero_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Base_Cero_Sin_Requisitos:
  # Sin proyecto declarado de especial interés público, social o económico no hay deducción: 0,00.
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals false
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Base_Negativa:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Base_Negativa:
  # Cantidad invertida negativa, fuera de dominio: el 20 % sería -200,00, pero una deducción en
  # cuota nunca es negativa (ADR 003 §4.1) y se acota en 0,00.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Base_Negativa_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Base_Negativa_Sin_Requisitos:
  # Base negativa sin los requisitos del art. 5.Veintiuno: 0,00.
  definition result.investment_deduction_base equals -$2,000.00
  definition result.requirements_met equals false
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Sin_Requisitos:
  # Con la inversión en el tope pero sin proyecto declarado de especial interés: 20 % de 10.000,00
  # serían 2.000,00 y la salida es 0,00.
  definition result.investment_deduction_base equals $50,000.00
  definition result.requirements_met equals false
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Objeto_No_Exclusivo:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Objeto_No_Exclusivo:
  # La entidad no tiene «por objeto social exclusivo» la realización de los proyectos de los arts.
  # 17 y 20 de la Ley 2/2024: falta el requisito aunque la base esté justo en el tope. 0,00.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals false
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Base_Mil:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Base_Mil:
  # Base por debajo del tope: 0,20 × 1.000,00 = 200,00.
  definition result.investment_deduction_base equals $1,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Redondeo_A_La_Baja:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Redondeo_A_La_Baja:
  # Único producto y único redondeo: 0,20 × 1.000,01 = 200,002 → 200,00.
  definition result.investment_deduction_base equals $1,000.01
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Redondeo_Al_Alza:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Redondeo_Al_Alza:
  # 0,20 × 1.000,03 = 200,006 → 200,01: el céntimo que separa este caso del anterior fija que el 20 %
  # es exactamente el del texto y que se redondea, no se trunca.
  definition result.investment_deduction_base equals $1,000.03
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Mitad_Del_Tope:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Mitad_Del_Tope:
  # Punto intermedio: 0,20 × 5.000,00 = 1.000,00, la mitad del máximo legal de 2.000,00.
  definition result.investment_deduction_base equals $5,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Sin_Prorrateo:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Sin_Prorrateo:
  # El art. 5.Veintiuno no prorratea: 0,20 × 8.000,00 = 1.600,00 entero en el ejercicio de la
  # inversión. Un reparto en cuatro ejercicios como el del art. 5.Once daría 400,00.
  definition result.investment_deduction_base equals $8,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Menos_Un_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Menos_Un_Centimo:
  # u − 0,01 de la base máxima de 10.000 euros: 0,20 × 9.999,99 = 1.999,998 → 2.000,00, todavía sin
  # que el tope recorte la base.
  definition result.investment_deduction_base equals $9,999.99
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Exacto:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Exacto:
  # u de la base máxima: 0,20 × 10.000,00 = 2.000,00. El «base máxima de 10.000 euros» incluye el
  # importe exactamente igual al límite (ADR 003 §1.2).
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Mas_Un_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Mas_Un_Centimo:
  # u + 0,01 de la base máxima: 10.000,01 se recorta a 10.000,00 y la deducción sigue en 2.000,00.
  # Aquí el tope acota la base y no la deducción: sin recorte, el 20 % sería 2.000,002 → 2.000,00,
  # de modo que este céntimo prueba el orden del recorte, no un cambio de importe.
  definition result.investment_deduction_base equals $10,000.01
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Muy_Superado:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_Oracle_Galicia_W2GA08_Especial_Tope_Muy_Superado:
  # La base máxima mordiendo sin ambigüedad: 0,20 × 50.000,00 serían 10.000,00 y la deducción se
  # queda en 0,20 × 10.000,00 = 2.000,00, que es el máximo legal por entidad.
  definition result.investment_deduction_base equals $50,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

## Notas de lectura que el cierre del ticket recoge

1. **Art. 5.Once.4 y el párrafo final del art. 5.Veintiuno (incompatibilidades).** La spec congelada
   no las modela —no hay `output` ni `label` de incompatibilidad—, en línea con ADR 004 §2: cada
   scope calcula su deducción y la elección entre incompatibles la hace el contribuyente como dato
   del llamador. Se deja constancia: el origen de la deducción del art. 5.Once
   es incompatible «con las deducciones previstas en los apartados 9 y 10 anteriores» para las mismas
   inversiones, y el del art. 5.Veintiuno «con cualquier otra prevista en este artículo y que resulte
   de aplicación por la misma inversión en capital». No hay caso de test posible sin un scope que
   reciba las dos deducciones.
2. **Consumo plurianual de la base de 10.000 euros.** El art. 5.Veintiuno topa la base «para cada
   entidad, con independencia de que la inversión se realice en uno o en varios periodos
   impositivos». Sin historial en el módulo, el control es del llamador y aquí solo se prueba el
   tope dentro de un ejercicio.
3. **Los requisitos del art. 5.Once.2 se cumplen durante todo el plazo de mantenimiento.** El texto
   añade que las letras a) y c) deben cumplirse «durante todo el plazo de mantenimiento indicado en
   la letra b), contado desde la fecha de adquisición»: el booleano `requirements_met` debe llegar ya
   resuelto con esa dimensión temporal, que el módulo no puede comprobar.
