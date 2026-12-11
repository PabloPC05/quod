> Using Murcia_business_investment_deductions

# Tests (Oracle) — W2-MU-09 Deducciones por inversión en entidades nuevas, en el segmento de empresas en expansión y en entidades de economía social

Oracle ciego del ticket `W2-MU-09` (arts. 1.Seis, 1.Siete y 1.Veinticuatro del texto refundido de las
disposiciones legales de la Comunidad Autónoma de la Región de Murcia en materia de tributos cedidos).
Los valores esperados de este fichero están deducidos **a mano** del texto legal, con la aritmética
escrita junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto
fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículos 1.Seis (`:295-324`), 1.Siete (`:325-346`) y
1.Veinticuatro (`:651-676`) completos. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/murcia.json`, con huella
`ae39876653476a78c597c22c345956662979a9d9f484ba8abd47501b34f07a3e`.

## 1. El texto que fija las tres deducciones

### 1.1 Artículo 1.Seis (`sources/ccaa/2026/murcia/BOE-A-2011-10542.md:295-324`)

```text
Seis. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con un límite de 4.000 euros, el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en sociedades anónimas, limitadas, anónimas laborales, limitadas laborales o cooperativas, siempre que se cumplan los siguientes requisitos:

a) La participación del contribuyente, computada junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no puede ser superior al 40 % del capital social de la sociedad objeto de la inversión o de sus derechos de voto en ningún momento y durante los tres años siguientes a la constitución o ampliación.

b) La entidad en la que hay que materializar la inversión debe cumplir los siguientes requisitos:

1\. Debe tener el domicilio social y fiscal en la Comunidad Autónoma de la Región de Murcia y mantenerlo durante los tres años siguientes a la constitución o ampliación.

2\. Debe desempeñar una actividad económica durante los tres años siguientes a la constitución o ampliación. A tal efecto, no debe tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto en el artículo 4.Ocho. Dos. a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3\. Debe contar, como mínimo y desde el primer ejercicio fiscal, con una persona contratada con contrato laboral y a jornada completa, dadas de alta en el régimen general de la Seguridad Social, durante los tres años siguientes a la constitución o ampliación.

4\. En caso de que la inversión se realizase mediante una ampliación de capital, la sociedad mercantil debió haber sido constituida en los tres años anteriores a la fecha de esta ampliación, y que además, durante los veinticuatro meses siguientes a la fecha del inicio del período impositivo del Impuesto sobre Sociedades en el que hubiese realizado la ampliación, su plantilla media se hubiese incrementado, al menos en dos personas, con respecto a la plantilla media de los doce meses anteriores, y que dicho incremento se mantenga durante un período adicional de otros veinticuatro meses.

Para el cálculo de la plantilla media total de la empresa y de su incremento se tomarán las personas empleadas, en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en la que materializó la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas ni de dirección durante un plazo de diez años. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión durante ese mismo plazo.

d) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la que se debe especificar la identidad de los inversores y el importe de la inversión respectiva.

e) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de tres años, siguientes a la constitución o ampliación.

f) La aplicación de la deducción requerirá la comunicación previa a la Administración regional en la forma que reglamentariamente se determine.

2\. El incumplimiento de los requisitos anteriores conlleva la pérdida del beneficio fiscal, de conformidad con la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

3\. La deducción contenida en este apartado resultará incompatible, para las mismas inversiones, con la deducción autonómica por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del mercado alternativo bursátil.
```

### 1.2 Artículo 1.Siete (`sources/ccaa/2026/murcia/BOE-A-2011-10542.md:325-346`)

```text
Siete. Deducción por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del mercado alternativo bursátil.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con un límite de 10.000 euros, el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones como consecuencia de acuerdos de ampliación de capital suscritos por medio del segmento de empresas en expansión del mercado alternativo bursátil, aprobado por acuerdo del Consejo de Ministros de 30 de diciembre de 2005.

2\. Para poder aplicar la deducción a la que se refiere el apartado 1 deben cumplirse los siguientes requisitos:

a) La participación conseguida por el contribuyente en la sociedad objeto de la inversión no puede ser superior al 10 % de su capital social.

b) Las acciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período de dos años, como mínimo.

c) La sociedad objeto de la inversión debe tener el domicilio social y fiscal en la Comunidad Autónoma de la Región de Murcia, y no debe tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto por el artículo 4.Ocho. Dos. a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

d) Los requisitos indicados en las letras a) y c) anteriores deberán cumplirse durante todo el plazo de mantenimiento indicado en la letra b), contado desde la fecha de adquisición de la participación.

e) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la que se debe especificar la identidad de los inversores y el importe de la inversión respectiva.

f) La aplicación de la deducción requerirá la comunicación previa a la Administración regional en la forma que reglamentariamente se determine.

3\. El incumplimiento de los requisitos anteriores conlleva la pérdida del beneficio fiscal, de conformidad con la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

4\. La deducción contenida en este apartado resultará incompatible, para las mismas inversiones, con la deducción autonómica por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación.
```

### 1.3 Artículo 1.Veinticuatro (`sources/ccaa/2026/murcia/BOE-A-2011-10542.md:651-676`)

```text
Veinticuatro. Deducción por inversión en entidades de economía social.

1\. Los contribuyentes podrán aplicarse una deducción del 20 por 100 de las cantidades invertidas durante el periodo impositivo en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de la economía social. El importe máximo de esta deducción será de 4.000 euros.

2\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones siguientes:

a) La participación alcanzada por el contribuyente como consecuencia de la aportación realizada, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco hasta el tercer grado incluido, en línea recta o colateral, por consanguinidad o afinidad, no puede ser superior al 40 por 100 del total del capital social de la entidad objeto de la inversión o de sus derechos de voto.

b) La entidad en la que debe materializarse la inversión tendrá que cumplir los siguientes requisitos:

– Formar parte de la economía social, en los términos previstos en la Ley 5/2011, de 29 de marzo, de Economía Social.

– Tener su domicilio social y fiscal en Murcia.

– Contar, como mínimo, con una persona ocupada con contrato laboral y a jornada completa, y dada de alta en el régimen general de la Seguridad Social.

3\. Las operaciones en las que sea de aplicación la deducción deberán formalizarse en escritura pública, en la que se hará constar la identidad de los inversores y el importe de la inversión respectiva.

4\. Las aportaciones habrán de mantenerse en el patrimonio del contribuyente durante un periodo mínimo de cinco años.

5\. Los requisitos que ha de cumplir la entidad en la que se materializó la inversión deberán cumplirse durante un periodo mínimo de cinco años a contar desde la aportación.

El incumplimiento de los requisitos y condiciones expuestos, a excepción del relativo a la formalización de las operaciones en escritura pública, comporta la pérdida del beneficio fiscal y, en tal caso, el contribuyente deberá incluir en la declaración del impuesto correspondiente al ejercicio en que se haya producido el incumplimiento la parte del impuesto que se hubiera dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

6\. La presente deducción resultará incompatible, para las mismas inversiones, con la “Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación” y la “Deducción por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del mercado alternativo bursátil”.
```

## 2. La regla que se deduce de ese texto

Los tres preceptos son el mismo cálculo con un tope propio:

| Precepto | Tipo | Tope | Salida del *scope* |
| :--- | ---: | ---: | :--- |
| 1.Seis.1, «el 20 % de las cantidades invertidas», «con un límite de 4.000 euros» | 20 % | 4.000,00 | `new_entity_investment_deduction` |
| 1.Siete.1, «el 20 % de las cantidades invertidas», «con un límite de 10.000 euros» | 20 % | 10.000,00 | `mab_investment_deduction` |
| 1.Veinticuatro.1, «una deducción del 20 por 100», «El importe máximo de esta deducción será de 4.000 euros» | 20 % | 4.000,00 | `social_economy_investment_deduction` |

La deducción es, en los tres casos, `Money.min of (20 % × investment_amount), tope` y después se acota
en `$0` (ADR 003 §4.1: toda deducción en cuota es una minoración y su importe nunca es negativo), con
la puerta del booleano `requirements_met` delante (ADR 003 §4.2: los requisitos de los arts. 1.Seis.1
a) a f), 1.Siete.2 y 1.Veinticuatro.2 a 5 son hechos acreditados del llamador).

## 3. Convenciones con las que se calculan los esperados

- **El «límite de 4.000 euros» y el «límite de 10.000 euros» son topes de la deducción, no de la
  cantidad invertida.** El art. 1.Veinticuatro.1 lo dice sin ambigüedad —«El importe máximo **de esta
  deducción** será de 4.000 euros»— y el art. 1.Seis.1 y el art. 1.Siete.1 colocan el límite como
  aposición del importe que se deduce («podrán deducir … y con un límite de 4.000 euros, el 20 % de
  las cantidades invertidas»), no como límite de «las cantidades invertidas», que es el complemento
  directo del 20 %. Los casos 6 y 17 de la sección 4, el 4 y el 12 de la sección 5 y el 4 de la
  sección 6 están elegidos para que la lectura contraria —topar la base en 4.000 o en 10.000 y
  aplicar después el
  20 %— dé otro número: con 21.000,00 invertidos la salida correcta es 4.000,00 y la lectura de la
  base topada daría 840,00; con 5.000,00 invertidos en la economía social la salida correcta es
  1.000,00 y la de la base topada, 800,00.
- **Los topes no son tramos ni umbrales de renta**: no hay un importe por encima del cual la
  deducción desaparezca, sino un techo del producto. Por eso cada tope se prueba en `u - 0.01`, `u` y
  `u + 0.01` **traducidos a la base que los produce**: `4.000 ÷ 0,20 = 20.000` y
  `10.000 ÷ 0,20 = 50.000`. Con bases de dos decimales, `u - 0,01` de la deducción es una base de
  `19.999,95` (que da 3.999,990) y de `49.999,95` (9.999,990); `u` es `20.000,00` y `50.000,00`; y
  `u + 0,01` es `20.000,01` y `50.000,01`, donde el producto ya supera el tope en dos milésimas y el
  tope lo absorbe. Como el tope es de la deducción, el literal `$4,000.01` y el `$10,000.01` no
  pueden aparecer nunca como salida: aparecen en los casos 11 de las secciones 4 y 5 como **cantidad
  invertida** de la frontera `u + 0,01`, con el tope inactivo.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4): `money` redondea en cada operación y `$1,234.56 × 20 %` es 246,912 → **246,91**, no 246,92 ni
  246,91 truncado por casualidad. El caso 8 (`1.000,02 × 20 % = 200,004`) y el 9
  (`1.000,03 × 20 % = 200,006`) separan el redondeo del truncamiento en las dos direcciones.
- **Con un tipo del 20 % no hay empates de medio céntimo.** El producto de una base de dos decimales
  por 0,20 tiene tres decimales y el tercero es siempre 0, 2, 4, 6 u 8 (en céntimos, el producto es
  `céntimos ÷ 5`), de modo que nunca cae exactamente en el medio céntimo y la regla «mitad al alza»
  no llega a decidir nada en este módulo. Los casos 8 y 9 recorren las dos direcciones del redondeo.
- **Un solo redondeo.** Cada salida es un producto único (20 % × base) convertido una vez a `money` y
  acotado con `Money.min` en su tope: no hay cadena de la que arrastrar céntimos (ADR 003 §3.c.1 y
  §3.d), y por eso el orden entre redondear y topar no cambia ninguna salida. El caso 16 de la
  sección 4 y el 11 de la sección 5 lo fijan: `20.000,05 × 20 % = 4.000,010` y `50.000,05 × 20 % =
  10.000,010` tienen el céntimo de más solo si se redondea sin topar.
- **El redondeo puede llegar al tope sin superarlo.** El caso 13 de la sección 4 y el 8 de la
  sección 5: `19.999,99 × 20 % = 3.999,998` y `49.999,99 × 20 % = 9.999,998` están por debajo del
  tope y el redondeo los deja en 4.000,00 y 10.000,00. Un truncamiento daría 3.999,99 y 9.999,99, y
  además ningún caso produce 4.000,01 ni 10.000,01 como salida: el tope y el redondeo no se suman.
- **El booleano de requisitos es una puerta, no un sumando.** «siempre que se cumplan los siguientes
  requisitos» (1.Seis.1), «Para poder aplicar la deducción … deben cumplirse los siguientes
  requisitos» (1.Siete.2) y «La aplicación de esta deducción está sujeta al cumplimiento de los
  requisitos y condiciones siguientes» (1.Veinticuatro.2): sin requisitos acreditados no hay
  deducción aunque la inversión sea máxima, y `requirements_met = true` no añade nada si la base es
  cero. Los casos de requisitos sin acreditar —4 y 5 en la sección 4, 3 en la sección 5 y 3 en la
  sección 6— y los de base cero lo fijan por las dos caras.
- **El 40 %, el 10 %, los tres, dos y cinco años y la plantilla mínima no son parámetros del
  *scope*.** El art. 1.Seis.1.a) prohíbe una participación «superior al 40 % … en ningún momento y
  durante los tres años siguientes», el art. 1.Siete.2.a) una «superior al 10 % de su capital
  social», el art. 1.Veinticuatro.2.a) una «superior al 40 por 100 del total del capital social», y
  los tres preceptos exigen escritura pública, comunicación previa y plazos de mantenimiento de tres,
  dos y cinco años. La especificación congelada los resume en `requirements_met` (ADR 003 §4.2), así
  que el Oracle no puede probarlos en el céntimo ni en el día porque no llegan al *scope*: lo que
  prueba es la puerta, y deja constancia de la lectura literal que el llamador debe aplicar. En las
  tres letras el umbral se incumple solo si la participación es **superior** al 40 % o al 10 %:
  poseer exactamente el 40 % o el 10 % no incumple.
- **Las tres deducciones son incompatibles entre sí «para las mismas inversiones»** (art. 1.Seis.3,
  1.Siete.4 y 1.Veinticuatro.6) y la elección es del contribuyente: la incompatibilidad está declarada
  en `incompatibilities` de `docs/wave2_backlog/murcia.json` con `chooser: "contribuyente"`, los tres
  *scopes* calculan y publican su deducción y el llamador entrega `$0` en las que no aplique (ADR 004
  §2). Ningún *scope* puede anular a otro sin una condición negativa, que `AGENTS.md` §1.2 prohíbe.
  La sección 7 fija que los tres se calculan a la vez sobre la misma inversión.
- **No hay escala, ni columna «Cuota íntegra», ni cadena de `label`/`exception` en estos tres
  preceptos.** Las fronteras de la escala autonómica de Murcia son del ticket `murcia_scale` y aquí no
  se tocan; y como ninguno de los tres artículos hace prevalecer un supuesto sobre otro dentro de una
  misma deducción, no hay excepción que encadenar: la única relación entre ellos es la
  incompatibilidad del párrafo anterior, que vive fuera de los *scopes*. Tampoco hay divisores,
  listas ni fechas en las entradas: la única clase de entrada que declara el ticket es
  `negative_money`, y se cubre en la sección 8.

## 4. Art. 1.Seis: entidades nuevas o de reciente creación (tope de 4.000 euros)

| # | Caso | `investment_amount` | `requirements_met` | 20 % × base | Tope | Salida |
| ---: | :--- | ---: | :---: | ---: | ---: | ---: |
| 1 | Base cero | 0,00 | sí | 0,000 | 4.000,00 | 0,00 |
| 2 | Un céntimo de base | 0,01 | sí | 0,002 | 4.000,00 | 0,00 |
| 3 | Tres céntimos de base | 0,03 | sí | 0,006 | 4.000,00 | 0,01 |
| 4 | Requisitos no cumplidos, base en el tope | 20.000,00 | no | 4.000,000 | 4.000,00 | 0,00 |
| 5 | Requisitos no cumplidos, base muy alta | 1.000.000,00 | no | 200.000,000 | 4.000,00 | 0,00 |
| 6 | Caso medio | 5.000,00 | sí | 1.000,000 | 4.000,00 | 1.000,00 |
| 7 | Producto exacto en céntimos | 12.345,00 | sí | 2.469,000 | 4.000,00 | 2.469,00 |
| 8 | Milésimas que bajan | 1.000,02 | sí | 200,004 | 4.000,00 | 200,00 |
| 9 | Milésimas que suben | 1.000,03 | sí | 200,006 | 4.000,00 | 200,01 |
| 10 | Céntimos y milésimas | 1.234,56 | sí | 246,912 | 4.000,00 | 246,91 |
| 11 | Literal `$4,000.01` como base (`u + 0,01` del umbral, tope inactivo) | 4.000,01 | sí | 800,002 | 4.000,00 | 800,00 |
| 12 | Tope 4.000, `u - 0,01` | 19.999,95 | sí | 3.999,990 | 4.000,00 | 3.999,99 |
| 13 | Tope 4.000, el redondeo llega al tope | 19.999,99 | sí | 3.999,998 | 4.000,00 | 4.000,00 |
| 14 | Tope 4.000, `u` | 20.000,00 | sí | 4.000,000 | 4.000,00 | 4.000,00 |
| 15 | Tope 4.000, `u + 0,01` | 20.000,01 | sí | 4.000,002 | 4.000,00 | 4.000,00 |
| 16 | Tope 4.000, el tope decide sobre el redondeo | 20.000,05 | sí | 4.000,010 → 4.000,01 sin tope | 4.000,00 | 4.000,00 |
| 17 | El tope no es un tope de la base | 21.000,00 | sí | 4.200,000 | 4.000,00 | 4.000,00 |
| 18 | Muy por encima | 1.000.000,00 | sí | 200.000,000 | 4.000,00 | 4.000,00 |
| 19 | Importe negativo en la base | −5.000,00 | sí | −1.000,000 | 4.000,00 | 0,00 |
| 20 | Un céntimo negativo | −0,01 | sí | −0,002 | 4.000,00 | 0,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Zero_Base:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Zero_Base:
  # Frontera inferior de la base: 20 % × $0.00 = 0,000 → $0.00. «$0 se prueba en $0 y en $0.01».
  definition result.investment_amount equals $0.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_One_Cent_Base:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_One_Cent_Base:
  # 20 % × $0.01 = 0,002 de euro, que no llega al céntimo → $0.00.
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Three_Cents_Base:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Three_Cents_Base:
  # 20 % × $0.03 = 0,006 → $0.01: es la deducción positiva más pequeña que produce el 20 % con una
  # base de céntimos, y descarta el truncamiento (que daría $0.00).
  definition result.investment_amount equals $0.03
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Requirements_Not_Met_Capped_Base:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Requirements_Not_Met_Capped_Base:
  # «siempre que se cumplan los siguientes requisitos» (1.Seis.1): con la base en el tope y los
  # requisitos sin acreditar, la salida es $0.00 y no $4,000.00.
  definition result.investment_amount equals $20,000.00
  definition result.requirements_met equals false
  assertion result.new_entity_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Requirements_Not_Met_Far_Above:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Requirements_Not_Met_Far_Above:
  # 20 % × $1,000,000.00 = $200,000.00 topado en 4.000,00 sin la puerta; con la puerta, $0.00.
  definition result.investment_amount equals $1,000,000.00
  definition result.requirements_met equals false
  assertion result.new_entity_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Ordinary_Five_Thousand:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Ordinary_Five_Thousand:
  # 1.Seis.1, «el 20 % de las cantidades invertidas»: 5.000,00 × 20 % = 1.000,000 → $1,000.00, muy
  # por debajo del tope. Si el límite de 4.000 euros se leyera como tope de la base, saldrían 800,00.
  definition result.investment_amount equals $5,000.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Ordinary_Exact_Cents:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Ordinary_Exact_Cents:
  # 12.345,00 × 20 % = 2.469,000 → $2,469.00: el producto ya es exacto en céntimos y no se toca.
  definition result.investment_amount equals $12,345.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $2,469.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Rounding_Down_Thousandths:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Rounding_Down_Thousandths:
  # Milésimas que bajan: 1.000,02 × 20 % = 200,004 → $200.00 (y no 200,01).
  definition result.investment_amount equals $1,000.02
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Rounding_Up_Thousandths:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Rounding_Up_Thousandths:
  # Milésimas que suben: 1.000,03 × 20 % = 200,006 → $200.01. Un truncamiento daría 200,00 y este
  # caso lo descarta (ADR 003 §3.d.1 y §3.e.1: se redondea, no se trunca).
  definition result.investment_amount equals $1,000.03
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $200.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Rounding_Mixed_Cents:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Rounding_Mixed_Cents:
  # 1.234,56 × 20 % = 246,912 → $246.91 (la milésima 2 baja).
  definition result.investment_amount equals $1,234.56
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $246.91
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Literal_As_Base:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Literal_As_Base:
  # El literal $4,000.01 del umbral del backlog no puede ser una deducción —el tope la corta en
  # 4.000,00—, así que se prueba como cantidad invertida de la frontera u + 0,01, con el tope
  # inactivo: 4.000,01 × 20 % = 800,002 → $800.00.
  definition result.investment_amount equals $4,000.01
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Below_By_A_Cent:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Below_By_A_Cent:
  # Tope 4.000,00, posición u - 0,01: 4.000 ÷ 0,20 = 20.000 de base, menos 0,05 de base da
  # 19.999,95 × 20 % = 3.999,990 → $3,999.99, el mayor resultado estrictamente inferior al tope.
  definition result.investment_amount equals $19,999.95
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Rounding_Reaches_It:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Rounding_Reaches_It:
  # 19.999,99 × 20 % = 3.999,998: el producto está por debajo del tope y el redondeo lo lleva a
  # $4,000.00. Un truncamiento daría 3.999,99 y este caso lo descarta; además fija que el redondeo y
  # el tope no se suman, porque no hay 4.000,01.
  definition result.investment_amount equals $19,999.99
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_At_Threshold:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_At_Threshold:
  # Tope 4.000,00, posición u: 20.000,00 × 20 % = 4.000,000 exactos → $4,000.00. Es el único punto
  # en que la deducción iguala el tope sin que el tope actúe.
  definition result.investment_amount equals $20,000.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Above_By_A_Cent:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Above_By_A_Cent:
  # Tope 4.000,00, posición u + 0,01: 20.000,01 × 20 % = 4.000,002. El producto supera el tope y la
  # salida es $4,000.00: el límite absorbe las dos milésimas de exceso.
  definition result.investment_amount equals $20,000.01
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Decides_Over_Rounding:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Decides_Over_Rounding:
  # 20.000,05 × 20 % = 4.000,010 exactos, que redondeados serían $4,000.01 y sin el tope la salida
  # sería ese céntimo de más. Con «con un límite de 4.000 euros» la salida es $4,000.00.
  definition result.investment_amount equals $20,000.05
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Is_Not_A_Base_Limit:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Is_Not_A_Base_Limit:
  # 21.000,00 × 20 % = 4.200,00 → tope $4,000.00. Si el límite de 4.000 euros se aplicara a la
  # cantidad invertida antes del producto, saldrían 800,00; y si se aplicara a la base solo cuando
  # supera el tope, el resultado sería el mismo 4.000,00, de modo que este caso y el 6 fijan que el
  # tope actúa sobre la deducción.
  definition result.investment_amount equals $21,000.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Cap_Far_Above:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Cap_Far_Above:
  # 1.000.000,00 × 20 % = 200.000,00, cincuenta veces el máximo → $4,000.00.
  definition result.investment_amount equals $1,000,000.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Negative_Base:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Negative_Base:
  # Importe negativo literal: −5.000,00 × 20 % = −1.000,00. Una deducción en cuota es una minoración
  # y su importe nunca es negativo (ADR 003 §4.1) → $0.00.
  definition result.investment_amount equals -$5,000.00
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_New_Entity_Negative_One_Cent:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_Oracle_Murcia_New_Entity_Negative_One_Cent:
  # −0,01 × 20 % = −0,002, que redondeado es −0,00: el suelo $0 también aquí, y no un céntimo
  # negativo por redondeo.
  definition result.investment_amount equals -$0.01
  definition result.requirements_met equals true
  assertion result.new_entity_investment_deduction = $0.00
```

## 5. Art. 1.Siete: segmento de empresas en expansión del MAB (tope de 10.000 euros)

| # | Caso | `investment_amount` | `requirements_met` | 20 % × base | Tope | Salida |
| ---: | :--- | ---: | :---: | ---: | ---: | ---: |
| 1 | Base cero | 0,00 | sí | 0,000 | 10.000,00 | 0,00 |
| 2 | Un céntimo de base | 0,01 | sí | 0,002 | 10.000,00 | 0,00 |
| 3 | Requisitos no cumplidos, base en el tope | 50.000,00 | no | 10.000,000 | 10.000,00 | 0,00 |
| 4 | Caso medio | 25.000,00 | sí | 5.000,000 | 10.000,00 | 5.000,00 |
| 5 | Milésimas que suben | 1.000,03 | sí | 200,006 | 10.000,00 | 200,01 |
| 6 | Literal `$10,000.01` como base (`u + 0,01` del umbral, tope inactivo) | 10.000,01 | sí | 2.000,002 | 10.000,00 | 2.000,00 |
| 7 | Tope 10.000, `u - 0,01` | 49.999,95 | sí | 9.999,990 | 10.000,00 | 9.999,99 |
| 8 | Tope 10.000, el redondeo llega al tope | 49.999,99 | sí | 9.999,998 | 10.000,00 | 10.000,00 |
| 9 | Tope 10.000, `u` | 50.000,00 | sí | 10.000,000 | 10.000,00 | 10.000,00 |
| 10 | Tope 10.000, `u + 0,01` | 50.000,01 | sí | 10.000,002 | 10.000,00 | 10.000,00 |
| 11 | Tope 10.000, el tope decide sobre el redondeo | 50.000,05 | sí | 10.000,010 → 10.000,01 sin tope | 10.000,00 | 10.000,00 |
| 12 | El tope no es un tope de la base | 51.000,00 | sí | 10.200,000 | 10.000,00 | 10.000,00 |
| 13 | Muy por encima | 1.000.000,00 | sí | 200.000,000 | 10.000,00 | 10.000,00 |
| 14 | Importe negativo en la base | −50.000,00 | sí | −10.000,000 | 10.000,00 | 0,00 |
| 15 | Un céntimo negativo | −0,01 | sí | −0,002 | 10.000,00 | 0,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Zero_Base:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Zero_Base:
  # Frontera inferior: 20 % × $0.00 = 0,000 → $0.00.
  definition result.investment_amount equals $0.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_One_Cent_Base:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_One_Cent_Base:
  # 20 % × $0.01 = 0,002 → $0.00.
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Requirements_Not_Met_Capped_Base:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Requirements_Not_Met_Capped_Base:
  # «Para poder aplicar la deducción … deben cumplirse los siguientes requisitos» (1.Siete.2): con la
  # base en el tope y los requisitos sin acreditar, la salida es $0.00 y no $10,000.00.
  definition result.investment_amount equals $50,000.00
  definition result.requirements_met equals false
  assertion result.mab_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Ordinary_Twenty_Five_Thousand:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Ordinary_Twenty_Five_Thousand:
  # 1.Siete.1: «el 20 % de las cantidades invertidas». 25.000,00 × 20 % = 5.000,000 → $5,000.00,
  # exactamente la mitad del tope de 10.000,00.
  definition result.investment_amount equals $25,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Rounding_Up_Thousandths:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Rounding_Up_Thousandths:
  # 1.000,03 × 20 % = 200,006 → $200.01, no 200,00.
  definition result.investment_amount equals $1,000.03
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $200.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Literal_As_Base:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Literal_As_Base:
  # El literal $10,000.01 del umbral del backlog no puede ser una deducción —el tope la corta en
  # 10.000,00—, así que se prueba como cantidad invertida de la frontera u + 0,01, con el tope
  # inactivo: 10.000,01 × 20 % = 2.000,002 → $2,000.00.
  definition result.investment_amount equals $10,000.01
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Below_By_A_Cent:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Below_By_A_Cent:
  # Tope 10.000,00, posición u - 0,01: 10.000 ÷ 0,20 = 50.000 de base, menos 0,05 de base da
  # 49.999,95 × 20 % = 9.999,990 → $9,999.99.
  definition result.investment_amount equals $49,999.95
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $9,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Rounding_Reaches_It:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Rounding_Reaches_It:
  # 49.999,99 × 20 % = 9.999,998: por debajo del tope y el redondeo lo lleva a $10,000.00. Un
  # truncamiento daría 9.999,99.
  definition result.investment_amount equals $49,999.99
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_At_Threshold:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_At_Threshold:
  # Tope 10.000,00, posición u: 50.000,00 × 20 % = 10.000,000 exactos → $10,000.00.
  definition result.investment_amount equals $50,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Above_By_A_Cent:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Above_By_A_Cent:
  # Tope 10.000,00, posición u + 0,01: 50.000,01 × 20 % = 10.000,002 → el límite absorbe el exceso
  # y la salida es $10,000.00.
  definition result.investment_amount equals $50,000.01
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Decides_Over_Rounding:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Decides_Over_Rounding:
  # 50.000,05 × 20 % = 10.000,010 exactos → $10,000.01 redondeado y $10,000.00 con el tope. Con
  # «con un límite de 10.000 euros» la salida es $10,000.00.
  definition result.investment_amount equals $50,000.05
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Is_Not_A_Base_Limit:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Is_Not_A_Base_Limit:
  # 51.000,00 × 20 % = 10.200,00 → tope $10,000.00. Si el límite de 10.000 euros fuese un tope de la
  # base, saldrían 2.000,00; y la base de este caso solo es distinguible de la del caso 4 por el
  # tope, así que los dos fijan que el tope actúa sobre la deducción.
  definition result.investment_amount equals $51,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Cap_Far_Above:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Cap_Far_Above:
  # 1.000.000,00 × 20 % = 200.000,00 → tope $10,000.00.
  definition result.investment_amount equals $1,000,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Negative_Base:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Negative_Base:
  # Importe negativo literal: −50.000,00 × 20 % = −10.000,00 → suelo $0.00 (ADR 003 §4.1).
  definition result.investment_amount equals -$50,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Mab_Negative_One_Cent:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_Oracle_Murcia_Mab_Negative_One_Cent:
  # −0,01 × 20 % = −0,002 → $0.00: el suelo se aplica también cuando el redondeo deja −0,00.
  definition result.investment_amount equals -$0.01
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0.00
```

## 6. Art. 1.Veinticuatro: entidades de economía social (tope de 4.000 euros)

| # | Caso | `investment_amount` | `requirements_met` | 20 % × base | Tope | Salida |
| ---: | :--- | ---: | :---: | ---: | ---: | ---: |
| 1 | Base cero | 0,00 | sí | 0,000 | 4.000,00 | 0,00 |
| 2 | Un céntimo de base | 0,01 | sí | 0,002 | 4.000,00 | 0,00 |
| 3 | Requisitos no cumplidos, base en el tope | 20.000,00 | no | 4.000,000 | 4.000,00 | 0,00 |
| 4 | El tope no es un tope de la base | 5.000,00 | sí | 1.000,000 | 4.000,00 | 1.000,00 |
| 5 | Tope 4.000, `u - 0,01` | 19.999,95 | sí | 3.999,990 | 4.000,00 | 3.999,99 |
| 6 | Tope 4.000, el redondeo llega al tope | 19.999,99 | sí | 3.999,998 | 4.000,00 | 4.000,00 |
| 7 | Tope 4.000, `u` | 20.000,00 | sí | 4.000,000 | 4.000,00 | 4.000,00 |
| 8 | Tope 4.000, `u + 0,01` | 20.000,01 | sí | 4.000,002 | 4.000,00 | 4.000,00 |
| 9 | Tope 4.000, el tope decide sobre el redondeo | 20.000,05 | sí | 4.000,010 → 4.000,01 sin tope | 4.000,00 | 4.000,00 |
| 10 | Muy por encima | 250.000,00 | sí | 50.000,000 | 4.000,00 | 4.000,00 |
| 11 | Importe negativo en la base | −1.000,00 | sí | −200,000 | 4.000,00 | 0,00 |
| 12 | Un céntimo negativo | −0,01 | sí | −0,002 | 4.000,00 | 0,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Zero_Base:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Zero_Base:
  # Frontera inferior: 20 % × $0.00 = 0,000 → $0.00.
  definition result.investment_amount equals $0.00
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_One_Cent_Base:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_One_Cent_Base:
  # 20 % × $0.01 = 0,002 → $0.00.
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Requirements_Not_Met_Capped_Base:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Requirements_Not_Met_Capped_Base:
  # «La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones
  # siguientes» (1.Veinticuatro.2): con la base en el tope y los requisitos sin acreditar, $0.00.
  definition result.investment_amount equals $20,000.00
  definition result.requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_Is_Not_A_Base_Limit:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_Is_Not_A_Base_Limit:
  # 1.Veinticuatro.1: «una deducción del 20 por 100 de las cantidades invertidas». 5.000,00 × 20 % =
  # 1.000,000 → $1,000.00. Si «El importe máximo de esta deducción será de 4.000 euros» se leyera
  # como máximo de las aportaciones, saldrían 800,00.
  definition result.investment_amount equals $5,000.00
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_Below_By_A_Cent:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_Below_By_A_Cent:
  # Tope 4.000,00, posición u - 0,01: 19.999,95 × 20 % = 3.999,990 → $3,999.99.
  definition result.investment_amount equals $19,999.95
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_Rounding_Reaches_It:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_Rounding_Reaches_It:
  # 19.999,99 × 20 % = 3.999,998 → el redondeo lo lleva a $4,000.00 (un truncamiento daría 3.999,99).
  definition result.investment_amount equals $19,999.99
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_At_Threshold:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_At_Threshold:
  # Tope 4.000,00, posición u: 20.000,00 × 20 % = 4.000,000 exactos → $4,000.00.
  definition result.investment_amount equals $20,000.00
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_Above_By_A_Cent:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_Above_By_A_Cent:
  # Tope 4.000,00, posición u + 0,01: 20.000,01 × 20 % = 4.000,002 → $4,000.00.
  definition result.investment_amount equals $20,000.01
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_Decides_Over_Rounding:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_Decides_Over_Rounding:
  # 20.000,05 × 20 % = 4.000,010 exactos → $4,000.01 sin tope y $4,000.00 con «El importe máximo de
  # esta deducción será de 4.000 euros».
  definition result.investment_amount equals $20,000.05
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Cap_Far_Above:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Cap_Far_Above:
  # 250.000,00 × 20 % = 50.000,00, doce veces y media el máximo → $4,000.00.
  definition result.investment_amount equals $250,000.00
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Negative_Base:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Negative_Base:
  # Importe negativo literal: −1.000,00 × 20 % = −200,00 → suelo $0.00 (ADR 003 §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_Social_Economy_Negative_One_Cent:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Social_Economy_Negative_One_Cent:
  # −0,01 × 20 % = −0,002 → $0.00.
  definition result.investment_amount equals -$0.01
  definition result.requirements_met equals true
  assertion result.social_economy_investment_deduction = $0.00
```

## 7. Las tres deducciones sobre la misma inversión

El art. 1.Seis.3, el art. 1.Siete.4 y el art. 1.Veinticuatro.6 las declaran incompatibles «para las
mismas inversiones», pero la elección es del contribuyente y vive fuera de los *scopes*
(`incompatibilities` de `docs/wave2_backlog/murcia.json`, `chooser: "contribuyente"`, ADR 004 §2). El
caso siguiente fija que las tres calculan a la vez y que ninguna anula a las otras: con 20.000,00
invertidos y los requisitos acreditados, el art. 1.Seis da 4.000,00 (tope), el art. 1.Siete da
4.000,00 (20 % sin llegar a su tope de 10.000,00) y el art. 1.Veinticuatro da 4.000,00 (tope).

```catala
#[test]
declaration scope Test_Oracle_Murcia_Three_Incompatible_Deductions_Computed_Together:
  output new_entity scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
  output mab scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
  output social_economy scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_Oracle_Murcia_Three_Incompatible_Deductions_Computed_Together:
  # La misma inversión de 20.000,00 con los requisitos de los tres artículos acreditados. El scope no
  # elige: publica las tres y el llamador entrega $0 en las que no aplique (ADR 004 §2).
  # 1.Seis: 20.000,00 × 20 % = 4.000,000, en el tope → 4.000,00.
  # 1.Siete: 20.000,00 × 20 % = 4.000,000, por debajo de su tope de 10.000,00 → 4.000,00.
  # 1.Veinticuatro: 20.000,00 × 20 % = 4.000,000, en el tope → 4.000,00.
  definition new_entity.investment_amount equals $20,000.00
  definition new_entity.requirements_met equals true
  definition mab.investment_amount equals $20,000.00
  definition mab.requirements_met equals true
  definition social_economy.investment_amount equals $20,000.00
  definition social_economy.requirements_met equals true
  assertion new_entity.new_entity_investment_deduction = $4,000.00
  assertion mab.mab_investment_deduction = $4,000.00
  assertion social_economy.social_economy_investment_deduction = $4,000.00
```

## 8. La clase de entrada `negative_money`

El ticket declara una sola clase de entrada, `negative_money` (`docs/wave2_backlog/murcia.json`), y no
declara `zero_divisor` porque no hay base, divisor, denominador, meses, días, período, miembros ni
cotitulares que blindar: los tres *scopes* reciben un importe y un booleano y no dividen por nada. Los
importes negativos literales están en los casos 19 y 20 de la sección 4 (`-$5,000.00` y `-$0.01`), en
los casos 14 y 15 de la sección 5 (`-$50,000.00` y `-$0.01`) y en los casos 11 y 12 de la sección 6
(`-$1,000.00` y `-$0.01`). Todos esperan `$0.00`: el suelo de ADR 003 §4.1 actúa sobre la deducción ya
calculada y topada, y el tope nunca puede hacer que un importe negativo produzca una deducción
positiva.

## 9. Lo que estos tres artículos no tienen

- **No hay escala autonómica.** Los arts. 1.Seis, 1.Siete y 1.Veinticuatro son tres productos con
  tope, sin tabla de tramos ni columna «Cuota íntegra» que cerrar; las fronteras de la escala de
  Murcia se prueban en `src/ccaa/tests/test_murcia_scale_oracle.catala_en.md` (ticket `murcia_scale`).
- **No hay cadena de excepciones.** Ninguno de los tres preceptos hace prevalecer un supuesto sobre
  otro dentro de la misma deducción, así que no hay `label`/`exception` que encadenar: la única
  relación entre las tres deducciones es la incompatibilidad del apartado 3 de cada uno, que el
  llamador resuelve (sección 7).
- **No hay listas ni fechas en las entradas.** Los tres *scopes* reciben un `money` y un `boolean`, de
  modo que las clases `empty_and_singleton_list` y `boundary_dates` no aplican ni podrían cubrirse con
  una entrada real.
