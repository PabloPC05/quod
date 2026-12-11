> Module Catalonia_angel_investor_deduction
> Using Fiscal_types

# W2-CT-10 — Deducción en concepto de inversión por un ángel inversor por la adquisición de acciones o participaciones sociales de entidades nuevas o de creación reciente (art. 612-9)

Deducción de la cuota íntegra autonómica catalana por las cantidades que el contribuyente invierte en
el ejercicio al adquirir acciones o participaciones sociales como consecuencia de acuerdos de
constitución de sociedades o de ampliación de capital. El artículo tiene cuatro apartados: el primero
fija el 40 por ciento con un importe máximo de 12.000 euros que se aplica a cada persona contribuyente
también en declaración conjunta; el segundo, los requisitos y condiciones de las letras a) a f) —la
participación no superior al 35 por ciento del capital o de los derechos de voto, los seis requisitos de
la entidad de la letra b), la ausencia de funciones ejecutivas y de relación laboral, la escritura
pública y el mantenimiento de las participaciones y de los requisitos durante tres años—; el tercero,
la pérdida del beneficio fiscal con regularización e intereses de demora; y el cuarto, un 50 por ciento
con un límite de 12.000 euros para las sociedades creadas o participadas por universidades o centros de
investigación.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`,
SHA-256 `36bd036158265b7f61a0adf8e0d4ba1dcd1003ce7545444aa80173974f2493f5`, líneas 346 a 378). El
artículo no lleva nota de consolidación con efectos 1 de enero de 2027: el texto fijado es la redacción
vigente en el ejercicio 2026 (AGENTS.md §5.10).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Un solo tope de 12.000 euros, no dos.** El apartado 1 fija «El importe máximo de esta deducción es
   de 12.000 euros» y el apartado 4 describe la misma deducción «del 50 %, con un límite de 12.000
   euros»: el importe máximo no cambia, lo que cambia es el porcentaje. Por eso el apartado 4 se modela
   como `exception` sobre `applicable_percentage` —y no como un segundo sumando con su propio tope—, de
   modo que `maximum_amount` es una sola magnitud legal y se aplica una sola vez. Caso de control: con
   30.000,00 euros invertidos en una sociedad participada por una universidad la deducción es el 50 por
   ciento de 30.000,00 = 15.000,00 acotado en 12.000,00, y no la suma de un 40 por ciento acotado y un
   50 por ciento acotado que daría 20.000,00 (que es la lectura de dos topes independientes que el ADR
   005 §1 hace para el art. 20 de la Ley 5/2021 de Andalucía, donde el texto sí da dos límites
   distintos).
2. **Redondeo único (ADR 003 §3.c.1 y §3.d.1).** El porcentaje se compone sobre las cantidades
   invertidas en `decimal` —`deduction_before_cap`— y la conversión a `money` ocurre una sola vez, en
   la salida, con `$1.00 * (…)`. El tope se aplica después, con `Money.min` sobre `money` (ADR 003
   §3.b): 12.000 euros no tienen fracción de céntimo, así que acotar no introduce ningún redondeo
   adicional. Caso de control del redondeo único: 1.000,03 euros al 40 por ciento son 400,012, que es
   400,01 y no el 400,00 de redondear antes de aplicar el porcentaje.
3. **El tope es por persona contribuyente, también en declaración conjunta (art. 612-9.1, última
   frase).** «En caso de declaración conjunta estos límites se aplican a cada una de las personas
   contribuyentes»: el precepto no prorratea el límite entre declarantes, lo repite para cada uno, así
   que el `scope` se invoca una vez por persona con las cantidades invertidas por esa persona y no hay
   divisor ni reparto en `decimal` (ADR 003 §3.e.2 no llega a aplicarse: no hay fracción que acotar).
   La suma de las deducciones de la unidad familiar y su aplicación a la cuota líquida autonómica son
   del ticket de cierre de la comunidad y no de este módulo.
4. **Los requisitos del apartado 2 son hechos acreditados del llamador (ADR 003 §4.2 y §4.4).** El
   contrato congelado no recibe el porcentaje de participación, ni la forma social y el domicilio de la
   entidad, ni la actividad, ni la plantilla, ni las fechas de constitución y mantenimiento, ni el
   volumen de facturación, ni la escritura pública: el llamador entrega en `investment_amount`
   únicamente cantidades que ya cumplen el supuesto. Por eso los umbrales del texto que no son importes
   —el 35 por ciento de participación de la letra a), el «millón de euros» de facturación de la letra
   b) sexto y los «tres años» de las letras b) quinto, e) y f)— no se comparan en este módulo: el
   Backlog los declara para que el Test & Oracle los cubra como precondiciones documentadas, y aquí se
   declaran del mismo modo en la prosa de los tests.
5. **El origen universitario de la sociedad es un hecho acreditado del llamador.** «Sociedades creadas
   o participadas por universidades o centros de investigación» no es un dato que `sources/` contenga
   para una sociedad concreta: llega como el booleano
   `university_or_research_created_or_participated_company`, que solo elige el porcentaje.
6. **La deducción nunca es negativa (ADR 003 §4.1).** Una cantidad invertida negativa es un dato fuera
   de dominio del llamador y no puede producir una deducción negativa que sume a la cuota: la salida se
   acota con `Money.max of $0, (…)`, que es la regla de las deducciones en cuota de la Oleada 2 y la
   clase de entrada `negative_money` de este ticket.
7. **La pérdida del beneficio del apartado 3 no se modela.** El incumplimiento de los apartados 2.a),
   e) y f) obliga a incluir en la declaración del ejercicio en que se produce «la parte del impuesto
   que se ha dejado de pagar [...] junto con los intereses de demora devengados»: es una regularización
   de un ejercicio posterior, no una magnitud del cálculo de este ejercicio, y el llamador la aporta
   como hecho (ADR 003 §4.4).

## El `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, huella
`19379d1ca351ff9199544c03ea0e4dc6e742d8cf7925137ae727b8051a94c5d9`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration scope CataloniaAngelInvestorDeduction:
  # Art. 612-9.1 del Decreto Legislativo 1/2024: 40 % de las cantidades invertidas en la
  # adquisición de acciones o participaciones sociales como consecuencia de acuerdos de
  # constitución o de ampliación de capital, con un importe máximo de 12.000 euros que se
  # aplica a cada persona contribuyente también en declaración conjunta. Art. 612-9.4: 50 %
  # con un límite de 12.000 euros si la sociedad está creada o participada por universidades
  # o centros de investigación.
  input investment_amount content money
  input university_or_research_created_or_participated_company content boolean
  internal applicable_percentage content decimal
  internal deduction_before_cap content decimal
  internal maximum_amount content money
  output angel_investor_deduction content money
```

###### Artículo 612-9. Deducción en concepto de inversión por un ángel inversor por la adquisición de acciones o participaciones sociales de entidades nuevas o de creación reciente.

1\. Los contribuyentes se pueden aplicar una deducción del 40 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles a que se refiere el apartado 2. El importe máximo de esta deducción es de 12.000 euros. En caso de declaración conjunta estos límites se aplican a cada una de las personas contribuyentes.

2\. Para poder aplicar la deducción establecida por el apartado 1 deben cumplirse los siguientes requisitos y condiciones:

a) La participación conseguida por el contribuyente, computada junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no puede ser superior al 35 % del capital social de la sociedad objeto de la inversión o de sus derechos de voto.

b) La entidad en la que debe materializarse la inversión debe cumplir los siguientes requisitos:

Primero. Debe tener naturaleza de sociedad anónima, sociedad limitada, sociedad anónima laboral o sociedad limitada laboral.

Segundo. Debe tener el domicilio social y fiscal en Cataluña.

Tercero. Debe desempeñar una actividad económica. A tal efecto, no debe tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto por el artículo 4.8.dos.a) de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

Cuarto. Debe contar, como mínimo, con una persona ocupada con contrato laboral, a jornada completa y dada de alta en el régimen general de la Seguridad Social.

Quinto. Si la inversión se ha hecho mediante una ampliación de capital, la sociedad mercantil se debe haber constituido en los tres años anteriores a la fecha de esta ampliación, y no puede cotizar en el mercado nacional de valores ni en el mercado alternativo bursátil.

Sexto. El volumen de facturación anual no debe superar un millón de euros.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en la que ha materializado la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas o de dirección. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión.

d) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la que debe especificarse la identidad de los inversores y el importe de la respectiva inversión.

e) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de tres años.

f) Los requisitos establecidos por los apartados segundo, tercero y cuarto del apartado 2.b) y el límite máximo de participación regulado por el apartado 2.a deben cumplirse durante un período mínimo de tres años, a partir de la fecha de efectividad del acuerdo de ampliación de capital o constitución que origine el derecho a la deducción.

3\. El incumplimiento de los requisitos y las condiciones establecidos por los apartados 2.a), e) y f) comporta la pérdida del beneficio fiscal y el contribuyente debe incluir en la declaración del impuesto correspondiente al ejercicio en el que se ha producido el incumplimiento la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

4\. La deducción referida en los apartados anteriores es del 50 %, con un límite de 12.000 euros, en el caso de sociedades creadas o participadas por universidades o centros de investigación.

## El cálculo

El derecho a la deducción y su importe son una sola cadena: el porcentaje de los apartados 1 y 4 elige
entre el 40 y el 50 por ciento, el producto se arrastra en `decimal`, el tope de 12.000 euros entra con
`Money.min` y el suelo en `$0` con `Money.max` (notas 1, 2 y 6).

```catala
scope CataloniaAngelInvestorDeduction:
  # Art. 612-9.1: «una deducción del 40 % de las cantidades invertidas durante el ejercicio en la
  # adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución
  # de sociedades o de ampliación de capital».
  label applicable_percentage_art_612_9_1
  definition applicable_percentage equals 40%

  # Art. 612-9.4: «La deducción referida en los apartados anteriores es del 50 %, con un límite de
  # 12.000 euros, en el caso de sociedades creadas o participadas por universidades o centros de
  # investigación». Es la misma deducción con otro porcentaje —el límite no cambia—, así que se
  # encadena como única `exception` del porcentaje general y el tope queda único (nota 1 y
  # AGENTS.md §1.2: el supuesto del apartado 4 se declara con su condición positiva, sin negar la
  # regla del apartado 1).
  label applicable_percentage_art_612_9_4
  exception applicable_percentage_art_612_9_1
  definition applicable_percentage
  under condition university_or_research_created_or_participated_company
  consequence equals 50%

  # Art. 612-9.1: «El importe máximo de esta deducción es de 12.000 euros»; el apartado 4 repite el
  # mismo límite de 12.000 euros para el supuesto universitario, así que es una sola magnitud legal
  # (nota 1). El importe se aplica a cada persona contribuyente, también en declaración conjunta
  # (nota 3).
  definition maximum_amount equals $12,000.00

  # Arts. 612-9.1 y 612-9.4: el porcentaje aplicado a las cantidades invertidas, compuesto en
  # `decimal` y sin redondear, porque la conversión a `money` es única en la salida (nota 2 y
  # ADR 003 §3.c.1 y §3.d.1).
  definition deduction_before_cap equals
    (decimal of investment_amount) * applicable_percentage

  # Arts. 612-9.1 y 612-9.4: el importe máximo del apartado 1 —el mismo del apartado 4— se aplica
  # sobre la cadena exacta con `Money.min` (ADR 003 §3.b) y el resultado se acota en `$0`: una
  # deducción en cuota es una minoración y su importe nunca es negativo (nota 6 y ADR 003 §4.1).
  definition angel_investor_deduction equals
    Money.max of ($0, Money.min of (maximum_amount, ($1.00 * deduction_before_cap)))
```
