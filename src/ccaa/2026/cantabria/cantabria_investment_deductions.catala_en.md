> Module Cantabria_investment_deductions
> Using Fiscal_types

# W2-CB-12 — Deducción por inversión en acciones y participaciones de nuevas entidades o de reciente
# creación y deducciones por inversiones o donaciones a entidades de la Economía Social (arts. 2.6
# y 2.12)

Las dos vías por las que la cuota íntegra autonómica cántabra premia la entrada de dinero en
entidades con arraigo en la Comunidad: el art. 2.6 deduce el 15 % de lo invertido en la constitución
de una sociedad o en la ampliación de su capital cuando la entidad es una PYME con domicilio social y
fiscal en Cantabria, con un tope de 1.000 euros anuales; el art. 2.12 deduce el 20 % de las
aportaciones realizadas para ser socio de una entidad de la Economía Social y el 50 % y el 25 % de
las donaciones a esas entidades según se destinen a actividades económicas o a actividades de fomento
y difusión, con un tope conjunto de 3.000 euros para las tres modalidades. Cada `scope` publica el
importe de su deducción; la aplicación a la cuota líquida autonómica, el reparto entre declarantes y
la suma con el resto de deducciones de la comunidad son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 176 a 206 para el art. 2.6 y 298 a 336 para el
art. 2.12. Se omiten las notas `<small>` de consolidación (historial de reformas), que no forman
parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los topes acotan la deducción, no la base.** «El límite de deducción aplicable será de 1.000
   euros anuales» (art. 2.6.2) y «El importe máximo de los tres supuestos contemplados de esta
   deducción es de 3.000 euros» (art. 2.12.2) recaen sobre el resultado de aplicar el porcentaje, no
   sobre la cantidad invertida o donada: 6.666,66 euros de inversión dan los 1.000,00 euros del tope
   del art. 2.6.2 y 15.000,00 euros de aportaciones dan los 3.000,00 del art. 2.12.2. El tope entra
   con `Money.min` sobre importes ya expresados en céntimos y no recorta la base que entrega el
   llamador (ADR 003 §3.b).
2. **Redondeo único (ADR 003 §3.c.1 y §3.d.1).** Cada porcentaje se compone en `decimal` sobre
   `decimal of` la cantidad entregada y la conversión a `money` ocurre una sola vez, al cerrar la
   cadena; el tope se aplica después con `Money.min`, que es una comparación exacta y no una segunda
   conversión. No hay ningún producto ni división sobre `money` encadenado con otro.
3. **El tope del art. 2.12.2 es conjunto sobre la suma de las tres modalidades.** El precepto habla
   de «el importe máximo de los tres supuestos contemplados de esta deducción» y el Manual 2025 lo
   confirma («el importe máximo conjunto de los tres supuestos»), así que los tres sumandos se
   acumulan y el límite se aplica una sola vez al total; no hay 3.000 euros por modalidad.
4. **Suelo en `$0` en cada sumando y en el total (ADR 003 §4.1).** Una deducción en cuota es una
   minoración y su importe nunca es negativo. El suelo se pone en cada base antes de aplicar su
   porcentaje, de modo que una base negativa —dato fuera de dominio del llamador (ADR 003 §4.4)— no
   minora la deducción de las otras dos modalidades del art. 2.12 ni deja el importe del art. 2.6 por
   debajo de cero.
5. **Los requisitos subjetivos y de la entidad son precondición del llamador (ADR 003 §4.2 y §4.4).**
   La forma societaria y la condición de PYME del art. 2.6.1, la participación máxima del 40 %, la
   permanencia de tres y de cinco años, el domicilio social y fiscal en Cantabria, la actividad
   económica no patrimonial, la persona contratada, la escritura pública, el medio de pago de las
   donaciones y su certificación (arts. 2.6.3 y 2.12.3 a 2.12.7) son hechos que acredita quien llama:
   el módulo recibe el importe que ya da derecho a la deducción y no reconstruye ninguno de esos
   umbrales, que además no son importes que la spec congelada entregue como entradas.
6. **La prohibición de doble cómputo y la incompatibilidad las resuelve el contribuyente.** «Sin que
   ninguna cantidad pueda ser objeto de deducción simultáneamente en dos o más de las modalidades»
   (art. 2.12.2) y la incompatibilidad del art. 2.12.9 con el art. 2.4 y con el art. 2.6 «para las
   mismas inversiones» dejan la elección en manos del contribuyente: cada `scope` publica su importe
   y el llamador entrega `$0` en las deducciones que no aplica, de modo que el cierre del art. 77.1.b)
   LIRPF no suma dos incompatibles (ADR 004 §2).
7. **Los cuatro porcentajes son literales `decimal` y no se convierten a `money` por su cuenta.** El
   15 %, el 20 %, el 50 % y el 25 % se escriben con el literal `%` que fija el ADR 003 §3.a y se
   multiplican sobre `decimal of` la base, porque un `money * decimal` intermedio redondearía al
   céntimo antes de sumar los tres sumandos del art. 2.12 y desplazaría el tope conjunto.

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 6.

6\. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 15% de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Sociedad Anónima Laboral o Sociedad de Responsabilidad Limitada Laboral y que tengan la consideración de PYMES de acuerdo con la definición de las mismas dada por la Recomendación de la Comisión Europea de 6 de mayo de 2003.

2\. El límite de deducción aplicable será de 1.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40% del total del capital social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1\. Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Cantabria.

2\. Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.ocho.dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3\. Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente, al menos, con una persona contratada, a jornada completa, dada de alta en la Seguridad Social y residente en la Comunidad Autónoma de Cantabria.

4\. Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y que la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos anteriores, y dicho incremento se mantenga durante al menos otros veinticuatro meses.

Para el cálculo de la plantilla media total de la entidad y de su incremento se tomarán las personas empleadas en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

d) El contribuyente o la contribuyente puede formar parte del consejo de administración de la sociedad en la que ha materializado la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas o de dirección. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión.

e) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la cual debe especificarse la identidad de los inversores y el importe de la respectiva inversión.

f) Los requisitos establecidos por los apartados a y d del artículo 3 así como en los puntos 1, 2 y 3 del apartado c del mismo artículo, deben cumplirse durante un período mínimo de tres años a partir de la fecha de efectividad del acuerdo de ampliación de capital o constitución que origine el derecho a la deducción.

4\. El incumplimiento de los requisitos y las condiciones establecidos comporta la pérdida del beneficio fiscal y el contribuyente o la contribuyente debe incluir en la declaración del impuesto correspondiente al ejercicio en el que se ha producido el incumplimiento la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

### Artículo 2. Apartado 12.

12\. Los contribuyentes podrán aplicar las siguientes deducciones por inversiones o donaciones a entidades de la Economía Social establecidas en Cantabria.

a) El 20 por 100 de las cantidades invertidas durante el ejercicio en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de la Economía Social a que se refiere el apartado siguiente.

b) El 50 % de las cantidades donadas, con carácter irrevocable, a entidades que formen parte de la Economía social para el desarrollo de actividades económicas tanto nuevas como de afianzamiento de las ya realizadas.

c) El 25 % de las cantidades donadas, con carácter irrevocable, a entidades que formen parte de la Economía social para la realización de actividades de fomento y difusión de la Economía social, en los términos previstos en el artículo 8 de la Ley 5/2011, de 29 de marzo, de Economía Social (BOE del 30).

2\. Límite conjunto: El importe máximo de los tres supuestos contemplados de esta deducción es de 3.000 euros, tanto en tributación individual como en tributación conjunta, y sin que ninguna cantidad pueda ser objeto de deducción simultáneamente en dos o más de las modalidades de esta deducción.

Requisitos y otras condiciones para la aplicación de la deducción.

3\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones siguientes.

a) La participación alcanzada por el contribuyente computado junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no podrá ser superior al 40 por 100 del capital de la entidad objeto de la inversión o donación.

b) La entidad en la que debe materializarse la inversión o donación tendrá que cumplir los siguientes requisitos:

1.º Formar parte de la economía social, en los términos previstos en la Ley 5/2011, de 29 de marzo, de Economía Social y estar inscrita en los registros o catálogos establecidos que reconozcan la condición de entidad de economía social.

2.º Tener su domicilio social y fiscal en Cantabria.

3.º Contar, en promedio anual, con una persona ocupada con contrato laboral y a jornada completa, y dada de alta en el régimen general de la Seguridad Social.

Los requisitos establecidos en los puntos 1.º, 2.º y 3.º anteriores deberán cumplirse durante un periodo mínimo de tres años a contar desde la aportación o donación.

4\. Las operaciones en las que sea de aplicación la deducción deberán formalizarse en escritura pública, en la que se hará constar la identidad de los inversores y el importe de la inversión respectiva.

5\. Para tener derecho a esta deducción se debe acreditar la efectividad de la donación y el valor de la misma mediante certificación emitida por la entidad donataria.

6\. Las entregas o donaciones que forman la base de esta deducción deberán realizarse mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las entidades que reciban la donación.

En ningún caso, darán derecho a practicar esta deducción las aportaciones o donaciones satisfechas mediante entregas de dinero en efectivo.

7\. En el caso de la modalidad 12.a, la participación en el capital adquirido como consecuencia de la inversión realizada, habrá de mantenerse en el régimen de patrimonio del contribuyente durante un período mínimo de cinco años.

8\. El incumplimiento de los requisitos y condiciones establecidos en los apartados anteriores comportará la pérdida del beneficio fiscal y, en tal caso, el contribuyente deberá incluir en la declaración del impuesto correspondiente al ejercicio en que se haya producido el incumplimiento la parte del impuesto que se hubiera dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

9\. Esta deducción será incompatible, para las mismas inversiones, con las deducciones “Por donativos a fundaciones o al Fondo Cantabria Coopera.” y “Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación”.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-12`, huella `043606a609196c10d3905c4742ff51d1298ab33f94117bdf1361a0361f571c17`), sin
sub-scopes y sin cambios:

```catala-metadata
declaration scope CantabriaNewCompanyInvestmentDeduction:
  # Art. 2.6.1: «Los contribuyentes podrán aplicar una deducción del 15% de las cantidades
  # invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como
  # consecuencia de acuerdos de constitución de sociedades o de ampliación de capital».
  input company_share_investment_amount content money
  # Art. 2.6.2: «El límite de deducción aplicable será de 1.000 euros anuales». El Manual 2025
  # precisa que el límite es «tanto en tributación individual como en conjunta».
  internal deduction_before_cap content decimal
  output new_company_investment_deduction content money

declaration scope CantabriaSocialEconomyDeduction:
  # Art. 2.12, letras a), b) y c): «El 20 por 100 de las cantidades invertidas durante el ejercicio
  # en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de
  # la Economía Social», «El 50 % de las cantidades donadas, con carácter irrevocable, a entidades
  # que formen parte de la Economía social para el desarrollo de actividades económicas» y «El 25 %
  # de las cantidades donadas [...] para la realización de actividades de fomento y difusión de la
  # Economía social».
  input partnership_contributions content money
  input donations_for_economic_activity content money
  input donations_for_promotion_and_dissemination content money
  # Art. 2.12.2: «El importe máximo de los tres supuestos contemplados de esta deducción es de
  # 3.000 euros, tanto en tributación individual como en tributación conjunta, y sin que ninguna
  # cantidad pueda ser objeto de deducción simultáneamente en dos o más de las modalidades».
  internal deduction_before_cap content decimal
  output social_economy_deduction content money
```

## Implementación

```catala
scope CantabriaNewCompanyInvestmentDeduction:
  # Contrato de la entrada:
  # -- company_share_investment_amount: money. Art. 2.6.1: «las cantidades invertidas durante el
  #    ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de
  #    acuerdos de constitución de sociedades o de ampliación de capital en las sociedades
  #    mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada,
  #    Sociedad Anónima Laboral o Sociedad de Responsabilidad Limitada Laboral y que tengan la
  #    consideración de PYMES», con
  #    los requisitos del art. 2.6.3 ya acreditados (participación no superior al 40 % computada
  #    con el cónyuge o los parientes hasta el tercer grado, permanencia de tres años, domicilio
  #    social y fiscal en Cantabria, actividad económica no patrimonial, persona contratada en la
  #    constitución o ampliación dentro de los tres años anteriores con el incremento de plantilla
  #    y su mantenimiento, ausencia de funciones ejecutivas y escritura pública). Una cantidad
  #    negativa es un dato fuera de dominio del llamador (ADR 003 §4.4) y se acota en `$0`.

  # Art. 2.6.1: «una deducción del 15% de las cantidades invertidas durante el ejercicio». El
  # porcentaje se compone en `decimal` sobre `decimal of` la cantidad entregada —nunca con un
  # `money * decimal` intermedio, que redondearía al céntimo antes de tiempo (ADR 003 §3.a)— y el
  # suelo en `0.0` cubre una base negativa fuera de dominio (ADR 003 §4.1).
  definition deduction_before_cap equals
    Decimal.max of 0.0, (decimal of company_share_investment_amount * 15%)

  # Art. 2.6.2: «El límite de deducción aplicable será de 1.000 euros anuales», que el Manual 2025
  # precisa «tanto en tributación individual como en conjunta». La conversión a `money` de la cadena
  # es única y el tope se aplica después con `Money.min`, comparación exacta entre dos importes en
  # céntimos (ADR 003 §3.b, §3.c.1 y §3.d.1).
  definition new_company_investment_deduction equals
    Money.min of ($1.00 * deduction_before_cap), $1,000.00
```

```catala
scope CantabriaSocialEconomyDeduction:
  # Contrato de las entradas:
  # -- partnership_contributions: money. Art. 2.12.a): «las cantidades invertidas durante el
  #    ejercicio en las aportaciones realizadas con la finalidad de ser socio en entidades que
  #    formen parte de la Economía Social», con los requisitos del art. 2.12.3 ya acreditados
  #    (participación no superior al 40 % computada con el cónyuge o los parientes hasta el tercer
  #    grado, entidad inscrita en los registros de economía social, domicilio social y fiscal en
  #    Cantabria, persona ocupada a jornada completa durante tres años, escritura pública) y la
  #    permanencia de cinco años del art. 2.12.7.
  # -- donations_for_economic_activity: money. Art. 2.12.b): «las cantidades donadas, con carácter
  #    irrevocable, a entidades que formen parte de la Economía social para el desarrollo de
  #    actividades económicas tanto nuevas como de afianzamiento de las ya realizadas», con la
  #    certificación del art. 2.12.5 y el medio de pago del art. 2.12.6 acreditados.
  # -- donations_for_promotion_and_dissemination: money. Art. 2.12.c): «las cantidades donadas, con
  #    carácter irrevocable, a entidades que formen parte de la Economía social para la realización
  #    de actividades de fomento y difusión de la Economía social, en los términos previstos en el
  #    artículo 8 de la Ley 5/2011», con los mismos requisitos.
  # Cada modalidad recibe su base propia ya depurada: el art. 2.12.2 prohíbe que una misma cantidad
  # compute en dos modalidades y el art. 2.12.9 deja la incompatibilidad con los arts. 2.4 y 2.6 en
  # manos del contribuyente (ADR 004 §2). Una base negativa es un dato fuera de dominio del llamador
  # (ADR 003 §4.4) y se acota en `$0`.

  # Art. 2.12, letras a), b) y c): «El 20 por 100 de las cantidades invertidas», «El 50 % de las
  # cantidades donadas» y «El 25 % de las cantidades donadas». Los tres porcentajes se componen en
  # `decimal` sobre `decimal of` su base y los tres sumandos se acumulan en la misma cadena, con el
  # suelo en `0.0` en cada uno por separado para que una base fuera de dominio no minore la deducción
  # de las otras dos modalidades (ADR 003 §4.1).
  definition deduction_before_cap equals
    (Decimal.max of 0.0, (decimal of partnership_contributions * 20%))
    + (Decimal.max of 0.0, (decimal of donations_for_economic_activity * 50%))
    + (Decimal.max of 0.0, (decimal of donations_for_promotion_and_dissemination * 25%))

  # Art. 2.12.2: «El importe máximo de los tres supuestos contemplados de esta deducción es de 3.000
  # euros, tanto en tributación individual como en tributación conjunta». El tope es conjunto sobre
  # la suma de las tres modalidades y se aplica con `Money.min` sobre el importe ya convertido, de
  # modo que la cadena tiene un único redondeo (ADR 003 §3.b, §3.c.1 y §3.d.1).
  definition social_economy_deduction equals
    Money.min of ($1.00 * deduction_before_cap), $3,000.00
```
