> Module CastileLaMancha_investment_deductions
> Using Fiscal_types

# W2-CM-12 — Deducciones por inversión en acciones o participaciones y en entidades de la economía social (arts. 12 sexies y 12 septies)

Las dos deducciones de la cuota íntegra autonómica de Castilla-La Mancha que premian la entrada de
capital en sociedades: la del art. 12 sexies por adquirir acciones o participaciones en la
constitución de una sociedad o en una ampliación de capital, y la del art. 12 septies por aportar
capital para ser socio de una entidad de la economía social. Las dos van al 20 por 100 con un tope de
4.000 euros y las dos exigen un conjunto de requisitos que acredita el llamador. El art. 12 septies.4
las declara incompatibles «para las mismas inversiones» y esa elección no se resuelve dentro de los
*scope* (decisión 6).

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`): Ley 8/2013, de 21 de noviembre, de Medidas Tributarias de
Castilla-La Mancha, en la redacción vigente en 2026. Se copian los arts. 12 sexies (líneas 553-580) y
12 septies (líneas 583-608) y se omiten las notas `<small>` de consolidación, que no forman parte del
texto articulado (los dos preceptos se añadieron, con efectos desde el período impositivo iniciado el
1 de enero de 2022, por el art. 12.6 y 12.7 de la Ley 1/2023, de 27 de enero).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-12`, huella
`2772721f01aebfaf1389b3feee67093efc16748859bb1fb2c9a21499d9ab102f`) y se reproducen aquí sin cambios:

```catala-metadata
declaration scope CastileLaManchaCompanySharesInvestmentDeduction:
  # Art. 12 sexies.1: el 20 por 100 de las cantidades invertidas en la adquisición de acciones o
  # participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de
  # ampliación de capital, con un límite de 4.000 euros anuales (Manual de Renta 2025: «El límite
  # de deducción aplicable es de 4.000 euros anuales por contribuyente»).
  input shares_investment_amounts content money
  # Art. 12 sexies.2: requisitos acreditados: menos del 40 por 100 del capital con el cónyuge y
  # los parientes hasta el tercer grado, mantenimiento de tres años sin funciones ejecutivas,
  # domicilio social y fiscal en Castilla-La Mancha, actividad económica, plantilla mínima en la
  # constitución o incremento en la ampliación y formalización en escritura pública.
  input investment_requirements_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output company_shares_investment_deduction content money

declaration scope CastileLaManchaSocialEconomyInvestmentDeduction:
  # Art. 12 septies.1: el 20 por 100 de las aportaciones realizadas con la finalidad de ser socio
  # en entidades de la economía social, con un importe máximo de 4.000 euros.
  input social_economy_investment_amounts content money
  # Art. 12 septies.2.1 a 2.5: requisitos acreditados: participación no superior al 40 por 100 del
  # capital con el cónyuge y parientes hasta el tercer grado, entidad de la economía social de la
  # Ley 5/2011 con domicilio social y fiscal en Castilla-La Mancha, una persona ocupada a jornada
  # completa, escritura pública y mantenimiento de cinco años.
  input investment_requirements_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output social_economy_investment_deduction content money
```

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Un solo redondeo por deducción (ADR 003 §3.d.1).** El 20 por 100 se aplica en `decimal` sobre
   `decimal of` la cantidad entregada y la conversión a `money` ocurre una sola vez, al cerrar el
   producto. No hay ninguna cadena de dos productos o divisiones sobre `money`, que es lo que la
   AEAT redondea una sola vez al final (AGENTS.md §5.4).
2. **El tope de 4.000 euros acota la deducción, no la base.** «El límite de deducción aplicable será
   de 4.000 euros anuales» (art. 12 sexies.1) y «El importe máximo de esta deducción es de 4.000
   euros» (art. 12 septies.1) recaen sobre el resultado de aplicar el 20 por 100: 20.000,00 euros de
   inversión dan exactamente los 4.000,00 euros del tope. `maximum_deduction` guarda ese importe y
   `Money.min` lo hace efectivo después del producto, que es una comparación exacta entre dos
   importes ya expresados en céntimos y no una segunda conversión (ADR 003 §3.b).
3. **Suelo `$0` en cada deducción (ADR 003 §4.1).** Una cantidad invertida o aportada negativa está
   fuera de dominio, pero una deducción en cuota es una minoración y su importe nunca es negativo: la
   salida se acota con `Money.max of $0, (…)` antes del tope, de modo que el tope tampoco se «come» un
   importe negativo.
4. **Los requisitos llegan acreditados y no se reconstruyen.** La `catala-metadata` congelada recibe
   un único booleano por deducción y ningún dato de capital, de plantilla, de domicilio ni de plazo:
   el límite de participación del 40 por 100 —del contribuyente y, «computada junto con la que
   posean de la misma entidad su cónyuge o personas unidas […] por razón de parentesco, en línea
   recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido»—, el
   mantenimiento de tres años del art. 12 sexies.2.b) y de cinco del art. 12 septies.2.4, la
   escritura pública y la plantilla mínima son hechos que acredita el llamador (ADR 003 §4.2 y §4.4).
   El *scope* no los recalcula ni los sustituye por una cifra propia.
5. **Los requisitos son la regla general y el supuesto con derecho su excepción, con `label` y
   `exception` encadenadas.** Sin los requisitos del precepto no hay deducción (`$0`) y sobre esa
   regla se declara la excepción del supuesto con derecho, sin ninguna condición negativa artificial
   (`AGENTS.md` §1.2 y ADR 003 §4.3).
6. **La incompatibilidad del art. 12 septies.4 se declara fuera del módulo.** Las dos deducciones son
   incompatibles «para las mismas inversiones» y el backlog registra la elección con
   `chooser: "contribuyente"` en `incompatibilities` (ADR 004 §2): cada *scope* publica su importe y
   el llamador entrega `$0` en la que no aplique. Ningún *scope* recibe un booleano de selección, de
   modo que no puede negar una deducción por un dato que no recibe.
7. **El incumplimiento de los requisitos no se modela aquí.** El art. 12 sexies.3 ordena integrar en
   la cuota íntegra autonómica las cantidades deducidas con intereses de demora en el ejercicio del
   incumplimiento y el art. 12 septies.3 hace lo propio con el beneficio fiscal perdido: ninguno de
   los dos genera importe en el período impositivo en que la deducción se practica.
8. **El tope es «por contribuyente» y no por declaración.** El Manual de Renta 2025 escribe «El
   límite de deducción aplicable es de 4.000 euros anuales por contribuyente», y así lo declara el
   backlog en `global_caps` con `scope: "contribuyente"`: en tributación conjunta cada cónyuge agota
   su propio tope y el reparto es del llamador. El *scope* aplica el máximo a la deducción que se le
   entrega.

## Artículo 12 sexies. Deducción por inversión en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o ampliación de capital en las sociedades mercantiles.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del 20 por ciento de las cantidades invertidas durante el ejercicio por la adquisición de acciones o participaciones sociales, como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Sociedad Anónima Laboral, Sociedad de Responsabilidad Limitada Laboral o Sociedad Cooperativa.

El límite de deducción aplicable será de 4.000 euros anuales.

2\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 por ciento del total del capital social de la entidad o de sus derechos de voto.

b) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de tres años, siguientes a la constitución o ampliación, y este no debe ejercer funciones ejecutivas ni de dirección en la entidad.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Castilla-La Mancha.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4. Ocho Dos. a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3.º Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente al menos con una persona con contrato laboral a jornada completa o con dos personas con contrato laboral a tiempo parcial, siempre que el cómputo total de horas en el supuesto de contrato laboral a tiempo parcial sea igual o superior al establecido para una persona con contrato laboral a jornada completa. En cualquier caso, los trabajadores deberán estar dados de alta en el Régimen correspondiente de la Seguridad Social y las condiciones del contrato deberán mantenerse durante al menos 24 meses.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos del párrafo 3.º anterior, y dicho incremento se mantenga durante al menos otros veinticuatro meses.

Para el cálculo de la plantilla media total de la entidad y de su incremento se computará el número de personas empleadas, en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

d) Las operaciones que generen el derecho a la deducción deberán formalizarse en escritura pública, en la que se deberá especificar la identidad de los inversores y el importe de la inversión respectiva.

3\. El incumplimiento de los requisitos exigidos en el apartado anterior dará lugar a la integración de las cantidades deducidas en la cuota íntegra autonómica del ejercicio en que se produzca el incumplimiento, con los correspondientes intereses de demora.

El apartado 1 da el 20 por 100 de lo invertido con un límite de 4.000 euros anuales; los requisitos
del apartado 2 —participación no superior al 40 por 100 con el cónyuge y los parientes hasta el tercer
grado, mantenimiento de tres años sin funciones ejecutivas ni de dirección, domicilio social y fiscal
en Castilla-La Mancha, actividad económica, plantilla mínima en la constitución o incremento en la
ampliación y escritura pública— llegan acreditados en `investment_requirements_met` (decisión 4), y el
apartado 3 no genera importe en el ejercicio de la deducción (decisión 7).

```catala
scope CastileLaManchaCompanySharesInvestmentDeduction:
  # Contrato de las entradas:
  # -- shares_investment_amounts: money. Art. 12 sexies.1: «las cantidades invertidas durante el
  #    ejercicio por la adquisición de acciones o participaciones sociales, como consecuencia de
  #    acuerdos de constitución de sociedades o de ampliación de capital en las sociedades
  #    mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada,
  #    Sociedad Anónima Laboral, Sociedad de Responsabilidad Limitada Laboral o Sociedad
  #    Cooperativa». El llamador entrega el importe invertido en el ejercicio, con los requisitos
  #    del apartado 2 ya acreditados.
  # -- investment_requirements_met: boolean. Art. 12 sexies.2: a) que la participación adquirida,
  #    «computada junto con la que posean de la misma entidad su cónyuge o personas unidas al
  #    contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o
  #    afinidad hasta el tercer grado incluido», no llegue a superar el 40 por 100 del capital
  #    social ni de los derechos de voto durante ningún día del año natural; b) que las
  #    participaciones se mantengan tres años y el contribuyente no ejerza funciones ejecutivas ni
  #    de dirección; c) que la entidad tenga su domicilio social y fiscal en Castilla-La Mancha,
  #    desarrolle una actividad económica y cumpla la plantilla mínima del párrafo 3.º o el
  #    incremento del párrafo 4.º; y d) que la operación se formalice en escritura pública. El
  #    booleano los resume todos (decisión 4).

  # Art. 12 sexies.1: «una deducción en la cuota íntegra autonómica del 20 por ciento de las
  # cantidades invertidas durante el ejercicio». El porcentaje se queda en `decimal` hasta la única
  # conversión a `money` (decisión 1).
  definition deduction_coefficient equals 20%

  # Art. 12 sexies.1: «El límite de deducción aplicable será de 4.000 euros anuales». El tope recae
  # sobre la deducción y no sobre la cantidad invertida (decisión 2), y el Manual de Renta 2025 lo
  # lee «por contribuyente» (decisión 8).
  definition maximum_deduction equals $4,000

  # Art. 12 sexies.2: sin los requisitos del apartado no hay deducción (decisión 5).
  label no_right_to_company_shares_investment_deduction_art_12_sexies_2
  definition company_shares_investment_deduction equals $0

  # Art. 12 sexies.1: el 20 por 100 se compone sobre `decimal` y se convierte a `money` una sola vez;
  # el suelo en `$0` va antes del tope con `Money.min`, que es una comparación exacta entre importes
  # (decisiones 1, 2 y 3; ADR 003 §3.b, §3.d.1 y §4.1).
  label company_shares_investment_deduction_rule_art_12_sexies_1
  exception no_right_to_company_shares_investment_deduction_art_12_sexies_2
  definition company_shares_investment_deduction
  under condition investment_requirements_met
  consequence equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (decimal of shares_investment_amounts * deduction_coefficient))),
       maximum_deduction)
```

## Artículo 12 septies. Deducción por inversión en entidades de la economía social.

1\. Los contribuyentes podrán aplicar una deducción de la cuota íntegra autonómica del 20 por ciento de las cantidades invertidas durante el periodo impositivo en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de la economía social a que se refiere el apartado siguiente. El importe máximo de esta deducción es de 4.000 euros.

2\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones siguientes:

2.1 La participación alcanzada por el contribuyente, computada junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no podrá ser superior al 40 por ciento del capital de la entidad objeto de la inversión o de sus derechos de voto.

2.2 La entidad en la que debe materializarse la inversión tendrá que cumplir los siguientes requisitos:

a) Formar parte de la economía social, en los términos previstos en la Ley 5/2011, de 29 de marzo, de Economía Social.

b) Tener su domicilio social y fiscal en Castilla-La Mancha.

c) Contar, como mínimo, con una persona ocupada con contrato laboral y a jornada completa, y dada de alta en el régimen general de la Seguridad Social.

2.3 Las operaciones en las que sea de aplicación la deducción deberán formalizarse en escritura pública, en la que se hará constar la identidad de los inversores y el importe de la inversión respectiva.

2.4 Las aportaciones habrán de mantenerse en el patrimonio del contribuyente durante un periodo mínimo de cinco años.

2.5 Los requisitos establecidos en el apartado 2.2 deberán cumplirse durante un periodo mínimo de cinco años a contar desde la aportación.

3\. El incumplimiento de los requisitos y condiciones establecidos en el apartado anterior, a excepción del punto 2.3, comportará la pérdida del beneficio fiscal y, en tal caso, el contribuyente deberá incluir en la declaración del impuesto correspondiente al ejercicio en que se haya producido el incumplimiento la parte del impuesto que se hubiera dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

4\. Esta deducción será incompatible, para las mismas inversiones, con la regulada en el artículo 12 sexies.


El apartado 1 da el 20 por 100 de las aportaciones con un importe máximo de 4.000 euros; los
requisitos del apartado 2 —participación no superior al 40 por 100 con el cónyuge y los parientes
hasta el tercer grado, entidad de la economía social de la Ley 5/2011 con domicilio social y fiscal en
Castilla-La Mancha y una persona ocupada a jornada completa, escritura pública, mantenimiento de cinco
años de las aportaciones y de los requisitos de la entidad— llegan acreditados en
`investment_requirements_met` (decisión 4). El apartado 3 no genera importe en el ejercicio de la
deducción (decisión 7) y la incompatibilidad del apartado 4 se declara fuera del módulo (decisión 6).

```catala
scope CastileLaManchaSocialEconomyInvestmentDeduction:
  # Contrato de las entradas:
  # -- social_economy_investment_amounts: money. Art. 12 septies.1: «las cantidades invertidas
  #    durante el periodo impositivo en las aportaciones realizadas con la finalidad de ser socio en
  #    entidades que formen parte de la economía social a que se refiere el apartado siguiente». El
  #    llamador entrega el importe aportado en el ejercicio, con los requisitos del apartado 2 ya
  #    acreditados.
  # -- investment_requirements_met: boolean. Art. 12 septies.2.1 a 2.5: participación no superior al
  #    40 por 100 del capital o de los derechos de voto con el cónyuge y los parientes hasta el
  #    tercer grado; entidad de la economía social de la Ley 5/2011 con domicilio social y fiscal en
  #    Castilla-La Mancha y una persona ocupada con contrato laboral a jornada completa dada de alta
  #    en el régimen general de la Seguridad Social; escritura pública; mantenimiento de las
  #    aportaciones cinco años; y cumplimiento de los requisitos de la entidad durante cinco años
  #    desde la aportación. El booleano los resume todos (decisión 4).

  # Art. 12 septies.1: «una deducción de la cuota íntegra autonómica del 20 por ciento de las
  # cantidades invertidas durante el periodo impositivo». En `decimal` hasta la única conversión a
  # `money` (decisión 1).
  definition deduction_coefficient equals 20%

  # Art. 12 septies.1: «El importe máximo de esta deducción es de 4.000 euros», sobre la deducción
  # (decisión 2).
  definition maximum_deduction equals $4,000

  # Art. 12 septies.2: sin los requisitos y condiciones del apartado no hay deducción (decisión 5).
  label no_right_to_social_economy_investment_deduction_art_12_septies_2
  definition social_economy_investment_deduction equals $0

  # Art. 12 septies.1: un solo producto en `decimal`, una sola conversión a `money`, suelo en `$0` y
  # después el tope con `Money.min` (decisiones 1, 2 y 3; ADR 003 §3.b, §3.d.1 y §4.1).
  label social_economy_investment_deduction_rule_art_12_septies_1
  exception no_right_to_social_economy_investment_deduction_art_12_septies_2
  definition social_economy_investment_deduction
  under condition investment_requirements_met
  consequence equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (decimal of social_economy_investment_amounts * deduction_coefficient))),
       maximum_deduction)
```
