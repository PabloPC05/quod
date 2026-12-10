> Module Galicia_new_company_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Nueve y 5.Diez. Deducciones por inversión en entidades nuevas o de reciente creación y por su financiación

Las dos deducciones de la cuota íntegra autonómica gallega que premian la entrada de capital en
sociedades nuevas o de reciente creación: la del art. 5.Nueve, por la adquisición de acciones o
participaciones con un 30 % y un incremento adicional del 15 %, y la del art. 5.Diez, por la misma
inversión y por las cantidades prestadas o garantizadas a esas entidades con un límite conjunto.
Cada `scope` calcula y publica su propio importe; la aplicación a la cuota líquida autonómica, las
incompatibilidades del art. 5 y la suma de todas las deducciones del artículo son del ticket de
cierre `W2-GA-15` (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del cálculo.** Las letras a) a d) del
   art. 5.Nueve.1 y las letras a) a e) del art. 5.Diez.1 condicionan la deducción entera, no un
   tramo de su importe: se modelan con una regla general de importe `$0` y una `exception` con el
   hecho acreditado, sin condiciones negativas en la regla general (AGENTS.md §1.2 y ADR 003 §4.3).
   Una sola excepción por `scope` basta porque el texto no establece prelación entre las letras: se
   exigen todas a la vez. Los dos artículos comparten el hecho `participation_and_entity_
   requirements_met`: la banda de participación del 1 % al 40 %, el domicilio social y fiscal en
   Galicia, la actividad económica, la persona ocupada a jornada completa, los tres años de
   mantenimiento y la escritura pública los certifica el llamador, porque el contrato congelado los
   agrupa en una sola condición para no convertir el módulo en un comprobador de la sociedad.
2. **El 15 % del art. 5.Nueve.2 es una deducción adicional con su propio tope.** «Podrá
   incrementarse en un 15 % adicional, con límite de 9.000 euros» no eleva el límite de 6.000 euros
   del número 1: es un segundo porcentaje sobre la misma base con un tope propio, y por eso se
   calcula como importe independiente y se suma al primero. Concurre por una cualquiera de las
   circunstancias de las letras a), b) y c) del número 2 —pequeña y mediana empresa innovadora,
   iniciativa de empleo de base tecnológica o participación de universidades u organismos de
   investigación—, que el contrato agrupa en la entrada `innovative_technology_or_university_entity`.
3. **Redondeo único (ADR 003 §3.d.1).** Cada porcentaje es un producto único sobre la base y su
   tope se aplica con `Money.min` sobre `money`, de modo que la conversión a céntimos ocurre una
   sola vez por importe legal (ADR 003 §3.b). Los dos importes del art. 5.Nueve son dos importes
   legales distintos —cada uno con su límite— y la suma no encadena ninguna operación, que es el
   supuesto que el ADR 003 §3.c.2 admite como `money` intermedio. En el art. 5.Diez las dos bases
   se suman en `money` antes del único producto, porque la suma es exacta y la ley describe una
   sola base con límite conjunto.
4. **El incremento del 15 % es opcional y su ausencia no es un `not`.** `additional_coefficient`
   vale `0 %` cuando no concurre ninguna de las circunstancias del número 2, de modo que el importe
   adicional es `$0` sin negar ninguna condición de la otra rama.
5. **La incompatibilidad del art. 5.Diez no se silencia.** «La deducción contenida en este número
   resultará incompatible, para las mismas inversiones, con las deducciones previstas en los
   números 9 y 11 de este artículo»: los `scope` calculan su importe y el llamador aplica uno solo
   (art. 77.1.b) LIRPF, ADR 004 §2). El módulo no puede comprobar la incompatibilidad porque el
   hecho de haber aplicado otra deducción no forma parte del contrato congelado, y no se añade
   ninguna condición negativa que la fuerce.
6. **Bases positivas por precondición del llamador.** «Cantidades invertidas» y «cantidades
   prestadas o garantizadas» son importes positivos por naturaleza: el módulo no recorta negativos
   porque la ley no lo manda (ADR 003 §4.1) y un importe negativo es un dato fuera de dominio de
   quien llama (ADR 003 §4.4).
7. **El número 2 del art. 5.Diez queda fuera del contrato congelado.** El texto transcrito lo
   incluye porque es parte del artículo, pero la `catala-metadata` del Planner no declara ni la
   circunstancia que lo activa ni su coeficiente del 15 % con límite de 35.000 euros: el `scope`
   implementa el número 1 y la omisión se registra como duda abierta del ticket. Tampoco puede
   modelarse con la entrada del art. 5.Nueve.2, que tiene otro límite.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, huella
`c92f9527c6a1c7878a7f70aa9f6a6d98cc64759dcba7b526650b8b0f365c056c`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope GaliciaNewCompanyInvestmentDeduction:
  # Art. 5.Nueve.1: «con límite de 6.000 euros, el 30 % de las cantidades invertidas
  # durante el ejercicio en la adquisición de acciones o participaciones sociales».
  input investment_deduction_base content money
  # Art. 5.Nueve.1.a) a d): participación entre el 1 % y el 40 %, domicilio y actividad en
  # Galicia, una persona ocupada, tres años de mantenimiento y escritura pública.
  input participation_and_entity_requirements_met content boolean
  # Art. 5.Nueve.2: «podrá incrementarse en un 15 % adicional, con límite de 9.000 euros»
  # cuando concurra alguna de las circunstancias de sus letras a), b) y c).
  input innovative_technology_or_university_entity content boolean
  internal coefficient content decimal
  # El incremento del 15 % es una deducción adicional con su propio tope de 9.000 euros.
  internal additional_coefficient content decimal
  # Los números 9, 10 y 11 son incompatibles entre sí y el 15 con los tres: se calculan
  # todos y el llamador aplica uno (art. 77.1.b) sin silenciar el conflicto.
  output new_company_investment_deduction content money

declaration scope GaliciaNewCompanyFinancingDeduction:
  # Art. 5.Diez.1.a) y b): el 30 % de las cantidades invertidas y el 30 % de las
  # cantidades prestadas o garantizadas, «con límite conjunto de 20.000 euros».
  input investment_deduction_base content money
  input loaned_or_guaranteed_deduction_base content money
  # Art. 5.Diez, requisitos de las letras a) a e) del número 1.
  input participation_and_entity_requirements_met content boolean
  # Art. 5.Diez.2 (añadido por el Integrador, auditoría tanda 2): circunstancias del
  # 15 % adicional (pyme innovadora, IEBT o participada por universidades).
  input innovative_technology_or_university_entity content boolean
  internal coefficient content decimal
  output new_company_financing_deduction content money
```

## Artículo 5.Nueve. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación

Nueve. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con límite de 6.000 euros, el 30 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en sociedades anónimas, limitadas, sociedades laborales y cooperativas, siempre que se cumplan los siguientes requisitos:

a) La participación del contribuyente, computada junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no puede ser superior al 40 % ni inferior al 1 % del capital social de la sociedad objeto de la inversión o de sus derechos de voto en ningún momento y durante los tres años siguientes a la constitución o ampliación. El límite máximo de participación en el capital social no se aplicará en el caso de sociedades laborales o cooperativas compuestas únicamente por dos personas socias, mientras se mantenga esta circunstancia.

b) La entidad en la que hay que materializar la inversión ha de cumplir los siguientes requisitos:

1\. Debe tener el domicilio social y fiscal en Galicia y mantenerlo durante los tres años siguientes a la constitución o ampliación.

2\. Debe desempeñar una actividad económica durante los tres años siguientes a la constitución o ampliación. A tal efecto, no ha de tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto en el artículo 4.8.º Dos.a) de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

3\. Debe contar, como mínimo, con una persona ocupada con contrato laboral y a jornada completa, dada de alta en el régimen general de la Seguridad Social y con residencia habitual en Galicia, durante los tres años siguientes a la constitución o ampliación.

4\. En caso de que la inversión se hubiera realizado mediante una ampliación de capital, la sociedad mercantil debió de haber sido constituida en los tres años anteriores a la fecha de esta ampliación, siempre que, además, durante los veinticuatro meses siguientes a la fecha del inicio del periodo impositivo del impuesto sobre sociedades en que se hubiera realizado la ampliación su plantilla media con residencia habitual en Galicia se hubiera incrementado, al menos, en una persona con respecto a la plantilla media con residencia habitual en Galicia en los doce meses anteriores y que dicho incremento se mantuviera durante un periodo adicional de otros veinticuatro meses.

Para el cálculo de la plantilla media total de la empresa y de su incremento, se tomarán las personas empleadas, en los términos en que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

c) Las operaciones en que sea de aplicación la deducción deben formalizarse en escritura pública, en la cual ha de especificarse la identidad de los inversores y el importe de la inversión respectiva.

d) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un periodo mínimo de tres años, siguientes a la constitución o ampliación.

2\. La deducción regulada en el número 1 podrá incrementarse en un 15 % adicional, con límite de 9.000 euros, cuando, además de cumplir los requisitos de dicho número, se diese una de las siguientes circunstancias:

a) La adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, cuando se trate de sociedades anónimas, limitadas, sociedades laborales y cooperativas que acrediten ser pequeñas y medianas empresas innovadoras, de acuerdo con lo dispuesto en la Orden ECC/1087/2015, de 5 de junio, por la que se regula la obtención del sello de pequeña y mediana empresa innovadora y se crea y regula el funcionamiento del Registro de la Pequeña y Mediana Empresa Innovadora.

b) La adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, cuando se realice en sociedades anónimas, limitadas, sociedades laborales y cooperativas que acrediten ser sociedades promotoras de un proyecto empresarial que haya accedido a la obtención de calificación como iniciativa de empleo de base tecnológica, de conformidad con lo dispuesto en el Decreto 56/2007, de 15 de marzo, por el que se establece un programa de apoyo a las iniciativas de empleo de base tecnológica (IEBT), mediante la inscripción de la iniciativa en el Registro administrativo de Iniciativas Empresariales de Base Tecnológica.

c) La adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, cuando se realice en sociedades anónimas, limitadas, sociedades laborales y cooperativas participadas por universidades u organismos de investigación.

El 30 % de las cantidades invertidas en el ejercicio, con el tope de 6.000 euros, si se cumplen los
requisitos de las letras a) a d) del número 1, más el 15 % adicional de la misma base, con el tope
de 9.000 euros, cuando concurre alguna de las circunstancias de las letras a), b) y c) del número 2
(notas 1 a 4). El tope se lee en `money` y cada porcentaje tiene un solo redondeo.

```catala
scope GaliciaNewCompanyInvestmentDeduction:
  # Art. 5.Nueve.1: «el 30 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones sociales».
  definition coefficient equals 30%

  # Art. 5.Nueve.2: «podrá incrementarse en un 15 % adicional» cuando concurra una de las
  # circunstancias de sus letras a), b) y c); sin ninguna de ellas el incremento es `$0` y la
  # condición no se niega en ninguna otra rama (nota 4).
  definition additional_coefficient equals
    if innovative_technology_or_university_entity then 15% else 0%

  # Regla general del art. 5.Nueve: sin los requisitos de las letras a) a d) del número 1 no hay
  # deducción (nota 1).
  label no_right_to_new_company_investment_deduction_art_5_nueve
  definition new_company_investment_deduction equals $0

  # Art. 5.Nueve.1 y 2. El número 1 es «el 30 % de las cantidades invertidas [...] con límite de
  # 6.000 euros» y el número 2 un «15 % adicional, con límite de 9.000 euros» sobre la misma base:
  # dos importes legales con un tope cada uno, cada uno con su único redondeo y sumados sin
  # encadenar productos (nota 2 y nota 3).
  label new_company_investment_deduction_art_5_nueve
  exception no_right_to_new_company_investment_deduction_art_5_nueve
  definition new_company_investment_deduction
  under condition participation_and_entity_requirements_met
  # Art. 5.Nueve.2: con las circunstancias, la deducción «podrá incrementarse en un 15 %
  # adicional» y el límite máximo de la deducción pasa a 9.000 euros para el total
  # (Manual de ayuda de Renta 2025 de la AEAT, Galicia 10.11.9: «El límite máximo de la
  # deducción en este caso es de 9.000 euros»). Corregido en la auditoría de la tanda 2:
  # el Coder y el Oracle sumaban 6.000 + 9.000. Cada rama se acota además por abajo con
  # `Money.max of $0`: el importe de una deducción en cuota nunca es negativo (ADR 003
  # §4.1) y una base negativa del llamador no puede vencer al tope positivo del precepto.
  consequence equals
    if innovative_technology_or_university_entity
    then Money.max of ($0,
                       Money.min of ($9,000,
                                     (investment_deduction_base
                                      * (coefficient + additional_coefficient))))
    else Money.max of ($0, Money.min of ($6,000, (investment_deduction_base * coefficient)))
```

## Artículo 5.Diez. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación y su financiación

Diez. Deducción por inversión en la adquisición de acciones o participaciones sociales en entidades nuevas o de reciente creación y su financiación.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con límite conjunto de 20.000 euros, las siguientes cantidades:

a) El 30 % de las cantidades invertidas durante el ejercicio en la adquisición de capital social como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en sociedades anónimas, limitadas, sociedades laborales y cooperativas.

b) Con respecto a las mismas entidades, podrá deducirse el 30 % de las cantidades prestadas durante el ejercicio, así como de las cantidades garantizadas personalmente por el contribuyente, siempre que el préstamo se otorgase o la garantía se constituyese en el ejercicio en el que se proceda a la constitución de la sociedad o a la ampliación de capital de la misma.

Para tener derecho a estas deducciones habrán de cumplirse los siguientes requisitos:

a) La participación del contribuyente, computada junto con las del cónyuge o de las personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no puede ser superior al 40 % ni inferior al 1 % del capital social de la sociedad objeto de la inversión, o de sus derechos de voto, en ningún momento y durante los tres años siguientes a la constitución o ampliación. En caso de préstamo o garantía, no será necesaria una participación del contribuyente en el capital, pero, si esta existe, no puede ser superior al 40 %, con los mismos límites temporales anteriores. El importe prestado o garantizado por el contribuyente tiene que ser superior al 1 % del patrimonio neto de la sociedad. El límite máximo de participación en el capital social no se aplicará en el caso de sociedades laborales o cooperativas compuestas únicamente por dos personas socias, mientras se mantenga esta circunstancia.

b) La entidad en la que hay que materializar la inversión, préstamo o garantía ha de cumplir los siguientes requisitos:

1.º Debe tener el domicilio social y fiscal en Galicia y mantenerlo durante los tres años siguientes a la constitución o ampliación.

2.º Debe desempeñar una actividad económica durante los tres años siguientes a la constitución o ampliación. A ese efecto, no ha de tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto en el artículo 4.8.ºDos.a) de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

3.º Debe contar, como mínimo, con una persona ocupada con contrato laboral y a jornada completa, dada de alta en el régimen general de la Seguridad Social y con residencia habitual en Galicia. El contrato tendrá una duración mínima de un año, debiendo formalizarse dentro de los dos años siguientes a la constitución o ampliación, salvo en el caso de sociedades laborales o sociedades cooperativas.

4.º En caso de que la inversión hubiera sido realizada mediante una ampliación de capital o el préstamo o garantía se hubiera realizado en el ejercicio de una ampliación, la sociedad mercantil debió de haber sido constituida en los tres años anteriores a la fecha de esta ampliación, y además, durante los veinticuatro meses siguientes a la fecha del inicio del periodo impositivo del impuesto sobre sociedades en que se hubiera realizado la ampliación, su plantilla media con residencia habitual en Galicia debió de haberse incrementado, al menos, en una persona respecto a la plantilla media con residencia habitual en Galicia en los doce meses anteriores, manteniéndose dicho incremento durante un periodo adicional de otros doce meses, salvo en el caso de sociedades laborales o sociedades cooperativas.

Para el cálculo de la plantilla media total de la empresa y de su incremento se tomarán las personas empleadas, en los términos en que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en que materializó la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas ni de dirección durante un plazo de diez años, ni puede mantener una relación laboral con la entidad objeto de la inversión durante ese mismo plazo, salvo en el caso de sociedades laborales o sociedades cooperativas.

d) Las operaciones en que sea de aplicación la deducción deben formalizarse en escritura pública, en la cual ha de especificarse la identidad de los contribuyentes que pretendan aplicar esta deducción y el importe de la operación respectiva.

e) Las participaciones adquiridas han de mantenerse en el patrimonio del contribuyente durante un periodo mínimo de tres años, siguientes a la constitución o ampliación. En caso de préstamos, estos deben referirse a las operaciones de financiación con plazo superior a cinco años, no pudiendo amortizar una cantidad superior al 20 % anual del importe del principal prestado. En caso de garantías, estas se extenderán a todo el tiempo de vigencia de la operación garantizada, no pudiendo ser inferior a cinco años.

La deducción contenida en este número resultará incompatible, para las mismas inversiones, con las deducciones previstas en los números 9 y 11 de este artículo.

2\. Las deducciones reguladas en el número anterior podrán incrementarse en un 15 % adicional, con límite de 35.000 euros, cuando, además de cumplirse los requisitos de dicho número, se diese una de las siguientes circunstancias:

a) La adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución o de ampliación de capital, cuando se trate de sociedades anónimas, limitadas, sociedades laborales y cooperativas que acrediten ser pequeñas y medianas empresas innovadoras, de acuerdo con lo dispuesto en la Orden ECC/1087/2015, de 5 de junio, por la que se regula la obtención del sello de pequeña y mediana empresa innovadora y se crea y regula el funcionamiento del Registro de la Pequeña y Mediana Empresa Innovadora.

b) La adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, cuando se realice en sociedades anónimas, limitadas, sociedades laborales y cooperativas que acrediten ser sociedades promotoras de un proyecto empresarial que haya accedido a la obtención de calificación como iniciativa de empleo de base tecnológica, de conformidad con lo dispuesto en el Decreto 56/2007, de 15 de marzo, por el que se establece un programa de apoyo a las iniciativas de empleo de base tecnológica (IEBT), mediante la inscripción de la iniciativa en el Registro administrativo de Iniciativas Empresariales de Base Tecnológica.

c) La adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, cuando se realice en sociedades anónimas, limitadas, sociedades laborales y cooperativas participadas por universidades u organismos de investigación.

El 30 % de las cantidades invertidas y el 30 % de las cantidades prestadas o garantizadas, sumadas
en una sola base y con el límite conjunto de 20.000 euros, si se cumplen los requisitos de las
letras a) a e) del número 1 (notas 1, 3 y 5). La incompatibilidad del último párrafo la aplica el
llamador con los números 9 y 11.

```catala
scope GaliciaNewCompanyFinancingDeduction:
  # Art. 5.Diez.1.a) y b): «el 30 % de las cantidades invertidas» y «el 30 % de las cantidades
  # prestadas [o] garantizadas».
  definition coefficient equals 30%

  # Regla general del art. 5.Diez: sin los requisitos de las letras a) a e) del número 1 no hay
  # deducción (nota 1).
  label no_right_to_new_company_financing_deduction_art_5_diez
  definition new_company_financing_deduction equals $0

  # Art. 5.Diez.1: las dos cantidades «con límite conjunto de 20.000 euros». La ley describe una
  # sola base con un solo tope, así que las dos cantidades se suman en `money` —la suma es exacta—
  # y sobre la suma hay un único producto con un único redondeo (nota 3).
  label new_company_financing_deduction_art_5_diez
  exception no_right_to_new_company_financing_deduction_art_5_diez
  definition new_company_financing_deduction
  under condition participation_and_entity_requirements_met
  # Art. 5.Diez.2 y Manual práctico de Renta 2025 de la AEAT (Galicia, «Por inversión en la
  # adquisición de acciones o participaciones sociales en entidades nuevas o de reciente
  # creación y su financiación»): con las circunstancias, «el porcentaje de deducción
  # aplicable para las inversiones [...] será del 45 por 100 (30 por 100 + 15 por 100) y el
  # límite de 35.000 euros [...] es independiente del límite general de 20.000 euros». Las
  # circunstancias solo alcanzan a la adquisición de acciones o participaciones; el préstamo
  # o la garantía siguen al 30 % con el límite general. Cada sumando se acota por abajo con
  # `Money.max of $0` antes de sumarse: el importe de una deducción en cuota nunca es
  # negativo (ADR 003 §4.1) y una base prestada negativa fuera de dominio no puede restar de
  # la inversión en acciones en ninguna de las dos ramas.
  consequence equals
    if innovative_technology_or_university_entity
    then
      (Money.max of ($0,
                     Money.min of ($35,000,
                                   (investment_deduction_base * (coefficient + 15%)))))
      + (Money.max of ($0,
                       Money.min of ($20,000,
                                     (loaned_or_guaranteed_deduction_base * coefficient))))
    else
      Money.max of ($0,
                    Money.min of ($20,000,
                                  ((Money.max of ($0, investment_deduction_base)
                                    + Money.max of ($0, loaned_or_guaranteed_deduction_base))
                                   * coefficient)))
```
