> Module Aragon_investment_deductions
> Using Fiscal_types

# W2-AR-07 — Deducciones por inversión en el segmento de empresas en expansión del MAB, en entidades nuevas y en entidades de la economía social (arts. 110-8, 110-9 y 110-19)

Las tres deducciones de la cuota íntegra autonómica aragonesa que premian la entrada de capital en
sociedades: la del art. 110-8 por suscribir acciones en el segmento de empresas en expansión del
Mercado Alternativo Bursátil, la del art. 110-9 por participar en la constitución o ampliación de
capital de entidades nuevas o de reciente creación del art. 68.1 LIRPF y la del art. 110-19 por
aportar capital para ser socio de una entidad de la economía social. Cada `scope` publica el importe
de su deducción; la incompatibilidad entre las tres «para las mismas inversiones» la resuelve el
llamador (decisión 5).

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`):
Decreto Legislativo 1/2005, de 26 de septiembre, del Gobierno de Aragón, por el que se aprueba el
texto refundido de las disposiciones dictadas por la Comunidad Autónoma de Aragón en materia de
tributos cedidos. Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de
consolidación (historial de reformas), que no forman parte del texto articulado. El art. 68.1 de la
Ley 35/2006 se transcribe de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, porque el art. 110-9.2
se remite a su base máxima de deducción.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-07`, huella
`86c19c330377e3845abd9e7e8cba23f528ba8c89d4dae8174c90ba16026a33b5`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AragonMABExpansionInvestmentDeduction:
  # Art. 110-8.1: 20 % de las cantidades invertidas en la suscripción de acciones por ampliación
  # de capital en el segmento de empresas en expansión del Mercado Alternativo Bursátil, con un
  # máximo de 10.000 euros. Los requisitos del apartado 2 los acredita el llamador.
  input investment_in_mab_expansion_segment content money
  internal coefficient content decimal
  internal maximum_deduction content money
  output mab_expansion_investment_deduction content money

declaration scope AragonNewCompanyInvestmentDeduction:
  # Art. 110-9.2: la deducción solo procede sobre la cuantía invertida que supere la base máxima
  # del art. 68.1 LIRPF (100.000 euros anuales), que el llamador entrega ya calculada y, en su
  # caso, depurada por la regla de reinversión del apartado 3. Máximo de 4.000 euros.
  input investment_exceeding_state_maximum_base content money
  internal coefficient content decimal
  internal maximum_deduction content money
  output new_company_investment_deduction content money

declaration scope AragonSocialEconomyInvestmentDeduction:
  # Art. 110-19.1: 20 % de las aportaciones realizadas con la finalidad de ser socio de
  # entidades de la economía social del apartado 2, con un máximo de 4.000 euros.
  input social_economy_contributions content money
  internal coefficient content decimal
  internal maximum_deduction content money
  output social_economy_investment_deduction content money
```

Decisiones de modelado que la letra de los tres artículos no cierra y que se aplican aquí:

1. **Redondeo único (ADR 003 §3.c.1 y §3.d.1).** En los tres `scope` el porcentaje se compone en
   `decimal` sobre `decimal of` la cantidad entregada y la conversión a `money` ocurre una sola vez,
   al cerrar el producto. El tope legal se aplica después con `Money.min`, que es una comparación
   exacta entre dos importes ya expresados en céntimos y no una segunda conversión (ADR 003 §3.b).
   No hay ninguna cadena de dos productos o divisiones sobre `money`.
2. **Los tres máximos acotan la deducción, no la base.** «El importe máximo de esta deducción es de
   10.000 euros» (art. 110-8.1) y «de 4.000 euros» (arts. 110-9.2 y 110-19.1) recaen sobre el
   resultado de aplicar el 20 por 100, no sobre la cantidad invertida: 50.000,00 euros de inversión
   dan exactamente los 10.000,00 euros del tope del art. 110-8.1 y 20.000,00 euros dan los 4.000,00
   de los otros dos. `maximum_deduction` guarda ese importe y `Money.min` lo hace efectivo.
3. **La base máxima estatal y la reinversión del art. 110-9 llegan ya resueltas.** El art. 110-9.2
   limita la deducción aragonesa a «la cuantía invertida que supere la base máxima de la deducción
   prevista en el citado artículo 68.1» (100.000 euros anuales) y el apartado 3 deja fuera de la base
   la parte de la reinversión que no exceda del importe obtenido en la transmisión. El módulo no
   reconstruye ninguna de las dos: recibe `investment_exceeding_state_maximum_base` con el exceso ya
   calculado y depurado, porque el art. 68.1.1.º párrafo tercero LIRPF excluye de la base estatal las
   cantidades sobre las que se practique una deducción autonómica y el reparto entre las dos capas es
   del llamador (ADR 003 §4.2).
4. **Los requisitos son precondición del llamador y no se modelan como condiciones negativas.** La
   participación máxima del 10 por 100 (art. 110-8.2.a) y del 40 por 100 (art. 110-19.2.1), la
   permanencia de dos y cinco años (arts. 110-8.2.b y 110-19.2.4 y 2.5), el domicilio social y fiscal
   en Aragón, la escritura pública y la persona ocupada son hechos que acredita quien llama: la
   `catala-metadata` congelada entrega el importe que ya da derecho a la deducción y no un booleano de
   cumplimiento. Por eso ningún `scope` necesita `label` ni `exception`: no hay supuesto de
   no-derecho que encadenar y no se silencia ningún `Conflict` (AGENTS.md §1.2).
5. **La incompatibilidad entre las tres deducciones se declara fuera del módulo.** Los arts. 110-8.3,
   110-9.6 y 110-19.4 las hacen incompatibles entre sí «para las mismas inversiones» y el backlog
   registra un único grupo de `incompatibilities` con `chooser: "contribuyente"`: cada `scope` publica
   su importe y el llamador entrega `$0` en las que no aplique, igual que en el resto de la Oleada 2
   (ADR 004 §2). El art. 110-19.4 cita los «artículos 110-8 y 110.9», errata del texto consolidado por
   «110-9», que el Manual de Renta lee como la deducción del art. 110-9.
6. **Suelo `$0` en cada deducción (ADR 003 §4.1, regla de las deducciones).** Una cantidad invertida o
   aportada negativa está fuera de dominio, pero una deducción en cuota es una minoración y su importe
   nunca es negativo: la salida se acota con `Money.max of $0, (…)` antes del tope, de modo que el
   tope tampoco se «come» un importe negativo.
7. **El incumplimiento de los requisitos no se modela aquí.** Los arts. 110-8.3 y 110-19.3 obligan a
   devolver la deducción con intereses de demora en el ejercicio del incumplimiento: no generan
   importe en el período impositivo en que se practica la deducción.

## Artículo 110-8. Deducción de la cuota íntegra autonómica del impuesto por inversión en acciones de entidades que cotizan en el segmento de empresas en expansión del Mercado Alternativo Bursátil.

1\. En la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, el contribuyente podrá aplicarse una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio en la suscripción de acciones como consecuencia de acuerdos de ampliación de capital por medio del segmento de empresas en expansión del Mercado Alternativo Bursátil. El importe máximo de esta deducción es de 10.000 euros.

2\. Para poder aplicar la deducción a la que se refiere el apartado 1 deben cumplirse los siguientes requisitos:

a. La participación del contribuyente en la sociedad objeto de la inversión no puede ser superior al 10 por 100 de su capital social.

b. Las acciones suscritas deben mantenerse en el patrimonio del contribuyente durante un período de dos años como mínimo.

c. La sociedad objeto de la inversión debe tener el domicilio social y fiscal en Aragón, y no debe tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto por el artículo 4.8.2.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3\. Esta deducción será incompatible, para las mismas inversiones, con la regulada en el artículo 110-9.

El apartado 1 da el 20 por 100 de lo invertido y su tope de 10.000 euros; los requisitos del
apartado 2 llegan acreditados en la entrada (decisión 4) y la incompatibilidad del apartado 3 se
declara fuera del módulo (decisión 5).

```catala
scope AragonMABExpansionInvestmentDeduction:
  # Contrato de la entrada:
  # -- investment_in_mab_expansion_segment: money. Art. 110-8.1: «las cantidades invertidas
  #    durante el ejercicio en la suscripción de acciones como consecuencia de acuerdos de
  #    ampliación de capital por medio del segmento de empresas en expansión del Mercado
  #    Alternativo Bursátil». El llamador entrega el importe invertido en el ejercicio, con los
  #    requisitos del apartado 2 ya acreditados (participación no superior al 10 por 100,
  #    permanencia de dos años, domicilio social y fiscal en Aragón y actividad no patrimonial).

  # Art. 110-8.1: «una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio».
  # El porcentaje se queda en `decimal` hasta la única conversión a `money` (decisión 1).
  definition coefficient equals 20%

  # Art. 110-8.1: «El importe máximo de esta deducción es de 10.000 euros». El tope recae sobre la
  # deducción y no sobre la cantidad invertida (decisión 2).
  definition maximum_deduction equals $10,000

  label mab_expansion_investment_deduction_rule_art_110_8_1
  # Art. 110-8.1: el 20 por 100 se compone sobre `decimal` y se convierte a `money` una sola vez; el
  # tope se aplica después con `Money.min` —comparación exacta entre importes— y el suelo en `$0`
  # antes del tope, porque una deducción en cuota nunca es negativa (decisiones 1, 2 y 6; ADR 003
  # §3.c.1, §3.d.1 y §4.1).
  definition mab_expansion_investment_deduction equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (decimal of investment_in_mab_expansion_segment * coefficient))),
       maximum_deduction)
```

## Artículo 110-9. Deducción por inversión en la adquisición de acciones o participaciones sociales de nuevas entidades o de reciente creación.

1\. Con efectos desde el 1 de enero de 2014, el contribuyente podrá aplicarse una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles a que se refiere el artículo 68.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas.

2\. La aplicación de esta deducción procederá únicamente sobre la cuantía invertida que supere la base máxima de la deducción prevista en el citado artículo 68.1 de la Ley del Impuesto sobre la Renta de las Personas Físicas. El importe máximo de esta deducción es de 4.000 euros.

3\. Sin perjuicio del cumplimiento de lo dispuesto en el apartado anterior, cuando el contribuyente transmita acciones o participaciones y opte por la aplicación de la exención prevista en el apartado 2 del artículo 38 de la Ley del Impuesto sobre la Renta de las Personas Físicas, únicamente formará parte de la base de la deducción correspondiente a las nuevas acciones o participaciones suscritas la parte de la reinversión que exceda del importe total obtenido en la transmisión de aquellas. En ningún caso se podrá practicar deducción por las nuevas acciones o participaciones mientras las cantidades invertidas no superen la citada cuantía.

4\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones previstos en el mencionado artículo 68.1 de la Ley del Impuesto sobre la Renta de las Personas Físicas.

Además de dichos requisitos y condiciones, deberán cumplirse los siguientes:

a) La entidad en la que debe materializarse la inversión deberá tener su domicilio social y fiscal en Aragón.

b) El contribuyente podrá formar parte del consejo de administración de la sociedad en la cual se ha materializado la inversión, sin que, en ningún caso, puedan llevar a cabo funciones ejecutivas ni de dirección ni mantener una relación laboral con la entidad objeto de la inversión.

5\. El incumplimiento de los requisitos y condiciones establecidos en los apartados anteriores comportará los efectos y consecuencias previstos en el artículo 59 del Reglamento del Impuesto sobre la Renta de las Personas Físicas, aprobado por Real Decreto 439/2007, de 30 de marzo.

6\. Esta deducción será incompatible, para las mismas inversiones, con la regulada en el artículo 110-8.

La base máxima, el acotado de la reinversión y los requisitos del art. 68.1 a los que se remiten los
apartados 2 y 4 llegan ya resueltos en la entrada (decisión 3), y el tope de 4.000 euros del
apartado 2 acota la deducción igual que en el art. 110-8.

### Artículo 68. Deducciones (LIRPF, remitido por el art. 110-9.1 y 110-9.2).

1\. Deducción por inversión en empresas de nueva o reciente creación.

1.º Los contribuyentes podrán deducirse el 50 por ciento de las cantidades satisfechas en el período de que se trate por la suscripción de acciones o participaciones en empresas de nueva o reciente creación, cuando se cumpla lo dispuesto en los números 2.º y 3.º de este apartado, pudiendo, además de la aportación temporal al capital, aportar sus conocimientos empresariales o profesionales adecuados para el desarrollo de la entidad en la que invierten, en los términos que establezca el acuerdo de inversión entre el contribuyente y la entidad.

La base máxima de deducción será de 100.000 euros anuales y estará formada por el valor de adquisición de las acciones o participaciones suscritas.

No formarán parte de la base de deducción las cantidades satisfechas por la suscripción de acciones o participaciones cuando respecto de tales cantidades el contribuyente practique una deducción establecida por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

```catala
scope AragonNewCompanyInvestmentDeduction:
  # Contrato de la entrada:
  # -- investment_exceeding_state_maximum_base: money. Art. 110-9.2: «la cuantía invertida que
  #    supere la base máxima de la deducción prevista en el citado artículo 68.1» —100.000 euros
  #    anuales—, ya depurada por la regla de reinversión del apartado 3. El exceso lo calcula el
  #    llamador, que también acredita los requisitos del art. 68.1 y las letras a) y b) del
  #    apartado 4 (domicilio social y fiscal en Aragón y ausencia de funciones ejecutivas).

  # Art. 110-9.1: «una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio».
  definition coefficient equals 20%

  # Art. 110-9.2: «El importe máximo de esta deducción es de 4.000 euros». Recae sobre la deducción
  # y no sobre el exceso de base (decisión 2).
  definition maximum_deduction equals $4,000

  label new_company_investment_deduction_rule_art_110_9
  # Art. 110-9.1 y 110-9.2: un solo producto en `decimal`, una sola conversión a `money`, el suelo
  # en `$0` y después el tope con `Money.min` (decisiones 1, 2 y 6; ADR 003 §3.c.1, §3.d.1 y §4.1).
  definition new_company_investment_deduction equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (decimal of investment_exceeding_state_maximum_base * coefficient))),
       maximum_deduction)
```

## Artículo 110-19. Deducción por inversión en entidades de la economía social.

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

El apartado 1 da el 20 por 100 de las aportaciones con un tope de 4.000 euros; los requisitos del
apartado 2 llegan acreditados en la entrada (decisión 4), el régimen de devolución del apartado 3 no
genera importe en el ejercicio (decisión 7) y la incompatibilidad del apartado 4 se declara fuera del
módulo (decisión 5).

```catala
scope AragonSocialEconomyInvestmentDeduction:
  # Contrato de la entrada:
  # -- social_economy_contributions: money. Art. 110-19.1: «las cantidades invertidas durante el
  #    ejercicio en las aportaciones realizadas con la finalidad de ser socio en entidades que
  #    formen parte de la economía social a que se refiere el apartado siguiente». El llamador
  #    acredita los requisitos del apartado 2: participación no superior al 40 por 100, entidad de
  #    la economía social con domicilio social y fiscal en Aragón, plantilla mínima, escritura
  #    pública y permanencia de cinco años.

  # Art. 110-19.1: «una deducción del 20 por 100 de las cantidades invertidas durante el ejercicio».
  definition coefficient equals 20%

  # Art. 110-19.1: «El importe máximo de esta deducción es de 4.000 euros», sobre la deducción
  # (decisión 2).
  definition maximum_deduction equals $4,000

  label social_economy_investment_deduction_rule_art_110_19_1
  # Art. 110-19.1: un solo producto en `decimal`, una sola conversión a `money`, suelo en `$0` y
  # tope con `Money.min` (decisiones 1, 2 y 6; ADR 003 §3.c.1, §3.d.1 y §4.1).
  definition social_economy_investment_deduction equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (decimal of social_economy_contributions * coefficient))),
       maximum_deduction)
```
