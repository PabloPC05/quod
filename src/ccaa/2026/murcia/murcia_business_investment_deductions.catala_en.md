> Module Murcia_business_investment_deductions
> Using Fiscal_types

# W2-MU-09 — Deducciones por inversión en entidades nuevas, en el segmento de empresas en expansión y en entidades de economía social

Tres deducciones de la cuota íntegra autonómica murciana con la misma forma: un porcentaje del 20
por 100 sobre las cantidades invertidas en el ejercicio y un tope propio en euros (4.000, 10.000 y
4.000), condicionadas a unos requisitos que la ley describe con hechos ajenos al cálculo —el
porcentaje de participación, el domicilio social y fiscal en la Región de Murcia, la plantilla, la
escritura pública, los años de mantenimiento y la comunicación previa a la Administración regional—.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`): art. 1.Seis en las líneas 295 a 324, art. 1.Siete en
las 325 a 346 y art. 1.Veinticuatro en las 651 a 676. Ninguno de los tres preceptos lleva nota de
consolidación ni redacción con efectos 1 de enero de 2027 (AGENTS.md §5.10).

Decisiones de modelado que la letra de los tres preceptos no cierra y que se aplican aquí:

1. **Un solo producto por `scope`, con su tope sobre la misma cadena (ADR 003 §3.b y §3.d.1).** Cada
   deducción es `20 % × cantidad invertida`, acotado en su límite legal. El porcentaje se arrastra
   en `decimal` (`coefficient`) y la conversión a importe es única, de modo que no hay dos
   redondeos encadenados; los topes —4.000 y 10.000 euros— no tienen fracción de céntimo, así que
   compararlos con el producto ya redondeado no desplaza ningún umbral. Caso de control: 20.000,00
   euros invertidos son exactamente los 4.000,00 del art. 1.Seis.1, y 20.000,05 dan 4.000,01 sin
   tope y 4.000,00 con él.
2. **Suelo en `$0` (ADR 003 §4.1).** Una cantidad invertida negativa es un dato fuera de dominio del
   llamador y no puede producir una deducción negativa: una deducción en cuota es una minoración.
3. **`requirements_met` son los hechos acreditados del llamador (ADR 003 §4.2 y §4.4).** Las letras
   del art. 1.Seis.1, del art. 1.Siete.2 y del art. 1.Veinticuatro.2 a 5 —participación máxima del 40,
   del 10 y del 40 por 100 computada con el cónyuge o los parientes hasta el tercer grado, domicilio
   social y fiscal en Murcia, actividad económica que no sea la mera gestión de un patrimonio
   mobiliario o inmobiliario, plantilla mínima, escritura pública, permanencia de tres, dos y cinco
   años y comunicación previa— no se reconstruyen en el módulo: el contrato congelado no recibe el
   porcentaje poseído, ni las fechas de adquisición, ni la composición de la plantilla. Llegan como
   un único booleano por `scope`.
4. **El derecho es la única `exception`, con condición positiva (AGENTS.md §1.2 y ADR 003 §4.3).** La
   regla general de cada `scope` vale `$0` y el importe entra con `under condition requirements_met`:
   ninguno de los tres preceptos ordena sus requisitos, de modo que se exigen todos a la vez y
   ninguna condición negativa silencia un `Conflict`.
5. **La pérdida del beneficio fiscal no se modela (art. 1.Seis.2, art. 1.Siete.3 y
   art. 1.Veinticuatro.5).** El incumplimiento posterior de los requisitos obliga a devolver la parte
   dejada de pagar con intereses de demora en el ejercicio en que ocurre; no es una magnitud del
   ejercicio de la inversión y ningún dato del contrato congelado la permite calcular.
6. **La incompatibilidad entre las tres deducciones la resuelve el contribuyente (ADR 004 §2).** El
   art. 1.Seis.3, el art. 1.Siete.4 y el art. 1.Veinticuatro.6 las declaran incompatibles «para las
   mismas inversiones» sin dar prelación: cada `scope` calcula la suya y el llamador aporta `$0` en
   la que no aplique. El reparto de la cuota líquida autonómica y el orden de las deducciones son del
   ticket de cierre `Murcia_tax_liability`, no de este módulo.

## Los `scopes` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/murcia.json`, huella
`ae39876653476a78c597c22c345956662979a9d9f484ba8abd47501b34f07a3e`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration scope MurciaNewEntityInvestmentDeduction:
  # Art. 1.Seis.1: «podrán deducir en la cuota íntegra autonómica, y con un límite de 4.000
  # euros, el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones sociales» de entidades nuevas o de reciente creación.
  input investment_amount content money
  # Art. 1.Seis.1.a) a f): participación no superior al 40 por 100, domicilio y actividad en
  # la Región de Murcia, plantilla mínima, escritura pública, mantenimiento de tres años y
  # comunicación previa (hechos acreditados del llamador, ADR 003 §4.2).
  input requirements_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output new_entity_investment_deduction content money

declaration scope MurciaMabInvestmentDeduction:
  # Art. 1.Siete.1: «podrán deducir en la cuota íntegra autonómica, y con un límite de
  # 10.000 euros, el 20 % de las cantidades invertidas durante el ejercicio en la
  # adquisición de acciones» del segmento de empresas en expansión del mercado alternativo
  # bursátil.
  input investment_amount content money
  # Art. 1.Siete.2: participación no superior al 10 por 100, mantenimiento de dos años,
  # domicilio en la Región de Murcia, escritura pública y comunicación previa (hechos
  # acreditados del llamador).
  input requirements_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output mab_investment_deduction content money

declaration scope MurciaSocialEconomyInvestmentDeduction:
  # Art. 1.Veinticuatro.1: «una deducción del 20 por 100 de las cantidades invertidas
  # durante el periodo impositivo en las aportaciones realizadas con la finalidad de ser
  # socio en entidades que formen parte de la economía social. El importe máximo de esta
  # deducción será de 4.000 euros».
  input investment_amount content money
  # Art. 1.Veinticuatro.2 a 5: participación no superior al 40 por 100, entidad de la
  # economía social con domicilio en Murcia, plantilla mínima, escritura pública y
  # mantenimiento de cinco años (hechos acreditados del llamador).
  input requirements_met content boolean
  internal maximum_deduction content money
  internal coefficient content decimal
  output social_economy_investment_deduction content money
```

## Artículo 1.Seis. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación.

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

## Artículo 1.Siete. Deducción por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del mercado alternativo bursátil.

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

## Artículo 1.Veinticuatro. Deducción por inversión en entidades de economía social.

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

## El cálculo

Los tres `scopes` son la misma cadena: el 20 por 100 en `decimal`, el tope legal en `money` y una
única conversión a importe al final, con el derecho dependiendo del hecho acreditado del llamador
(notas 1, 3 y 4). La salida nunca es negativa (nota 2).

```catala
scope MurciaNewEntityInvestmentDeduction:
  # Art. 1.Seis.1: «el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones sociales». El porcentaje se arrastra en `decimal` (ADR 003 §3.a).
  definition coefficient equals 20%

  # Art. 1.Seis.1: «con un límite de 4.000 euros». El tope es un importe legal de euros enteros, sin
  # fracción de céntimo, y acota la deducción y no la base (nota 1 y ADR 003 §3.b).
  definition maximum_deduction equals $4,000.00

  # Art. 1.Seis.1: «siempre que se cumplan los siguientes requisitos». Sin el hecho acreditado de las
  # letras a) a f) no hay deducción, y esa es la regla general del `scope` (notas 3 y 4).
  label requirements_of_article_1_seis_not_met
  definition new_entity_investment_deduction equals $0

  # Art. 1.Seis.1: el 20 % de la cantidad invertida, con el tope del mismo apartado. El producto se
  # hace en `decimal` y la conversión a `money` es única, `$1.00 * (…)` (nota 1 y ADR 003 §3.d.1); el
  # importe se acota en `$0` porque una deducción en cuota nunca es negativa (nota 2 y ADR 003 §4.1).
  label new_entity_investment_deduction_rule_art_1_seis
  exception requirements_of_article_1_seis_not_met
  definition new_entity_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0,
      (Money.min of ($1.00 * ((decimal of investment_amount) * coefficient)), maximum_deduction)

scope MurciaMabInvestmentDeduction:
  # Art. 1.Siete.1: «el 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones» del segmento de empresas en expansión del mercado alternativo bursátil.
  definition coefficient equals 20%

  # Art. 1.Siete.1: «con un límite de 10.000 euros», y el tope es de la deducción y no de la base
  # (nota 1).
  definition maximum_deduction equals $10,000.00

  # Art. 1.Siete.2: «deben cumplirse los siguientes requisitos». El hecho acreditado cubre además el
  # mantenimiento de dos años y la incompatibilidad del apartado 4, que el llamador resuelve con `$0`
  # en cada deducción que no aplique (notas 3, 4 y 6).
  label requirements_of_article_1_siete_not_met
  definition mab_investment_deduction equals $0

  # Art. 1.Siete.1: el 20 % de la cantidad invertida con el tope de 10.000 euros, con la misma cadena
  # que el art. 1.Seis (nota 1 y ADR 003 §3.d.1) y el suelo en `$0` (ADR 003 §4.1).
  label mab_investment_deduction_rule_art_1_siete
  exception requirements_of_article_1_siete_not_met
  definition mab_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0,
      (Money.min of ($1.00 * ((decimal of investment_amount) * coefficient)), maximum_deduction)

scope MurciaSocialEconomyInvestmentDeduction:
  # Art. 1.Veinticuatro.1: «una deducción del 20 por 100 de las cantidades invertidas durante el
  # periodo impositivo en las aportaciones realizadas con la finalidad de ser socio en entidades que
  # formen parte de la economía social».
  definition coefficient equals 20%

  # Art. 1.Veinticuatro.1: «El importe máximo de esta deducción será de 4.000 euros».
  definition maximum_deduction equals $4,000.00

  # Art. 1.Veinticuatro.2 a 5: el hecho acreditado reúne la participación máxima del 40 por 100, la
  # condición de entidad de la economía social con domicilio en Murcia, la plantilla mínima, la
  # escritura pública y el mantenimiento de cinco años de las aportaciones y de los requisitos de la
  # entidad (notas 3 y 4).
  label requirements_of_article_1_veinticuatro_not_met
  definition social_economy_investment_deduction equals $0

  # Art. 1.Veinticuatro.1: el 20 por 100 de la aportación con el tope de 4.000 euros, con la misma
  # cadena que los otros dos `scopes` (nota 1 y ADR 003 §3.d.1) y el suelo en `$0` (ADR 003 §4.1).
  label social_economy_investment_deduction_rule_art_1_veinticuatro
  exception requirements_of_article_1_veinticuatro_not_met
  definition social_economy_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0,
      (Money.min of ($1.00 * ((decimal of investment_amount) * coefficient)), maximum_deduction)
```
