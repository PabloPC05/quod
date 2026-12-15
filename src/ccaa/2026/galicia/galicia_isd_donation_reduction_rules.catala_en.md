> Module Galicia_isd_donation_reduction_rules

# Decreto Legislativo 1/2011 (Galicia) — Artículo 8.Uno y Dos. Reducciones de carácter objetivo: naturaleza propia, incompatibilidades y base sobre la que se aplica el porcentaje

Reglas comunes a las reducciones gallegas de la donación: declara que las reducciones del art. 8
son propias de la Comunidad Autónoma y fija con qué reducciones estatales son incompatibles
(apartado Uno), que no se aplican de oficio (apartado Dos.1) y sobre qué base se aplica su
porcentaje (apartado Dos.2). Las reducciones concretas —primera vivienda, empresa familiar,
agraria y forestal, nueva empresa e incendios— las publican los tickets `W5-ISD-GA-02` a
`W5-ISD-GA-04` en sus propios *scope*: este módulo no aplica ningún porcentaje, solo entrega la
base sobre la que cada uno lo aplica y el hecho de si las reducciones autonómicas están
disponibles para la adquisición.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`),
de `sources/aux/2026/BOE-A-2009-20375.md` (norma `LEY_22_2009_FINANCIACION_CCAA`, commit
`52f471acaaa29b4edb7a2f2d197186acfdeebf6e`) y de
`sources/isd_29_1987/2026/BOE-A-1987-28141.md` (norma `ISD_29_1987`, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`). Se omiten las notas de consolidación `<small>` que
cierran los artículos —historial de sus reformas—, porque no forman parte del texto articulado,
igual que en el resto de la capa autonómica.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La competencia y la naturaleza propia se declaran, no se calculan.** El art. 48.1.a) de la
   Ley 22/2009 obliga a la Comunidad a «especificar si la reducción es propia o consiste en una
   mejora de la del Estado», y el art. 8.Uno lo hace: las reducciones del artículo «son propias de
   la comunidad autónoma». Es un hecho del texto, no una entrada: el módulo no lo pregunta al
   llamador ni lo publica como salida. Lo que sí se modela es la consecuencia del art. 48.1.a),
   párrafo tercero, que el art. 8.Uno recoge: son incompatibles con las reducciones estatales
   establecidas en consideración a la naturaleza del bien.
2. **La incompatibilidad con las reducciones estatales es un hecho del llamador y solo alcanza a
   las que atienden a la naturaleza del bien (ADR 012 §9 y ADR 031 §5.3).** El art. 8.Uno no hace
   incompatibles la reducción gallega y cualquier reducción de la Ley 29/1987, sino las que
   «hubiesen sido establecidas en consideración a la naturaleza del bien objeto de aquellas»: el
   precepto alcanza a «las reducciones reguladas en la Ley 29/1987» y también a «las consideradas
   en leyes especiales en relación con este impuesto», y en los dos casos solo cuando atienden a
   esa naturaleza. El caso del art. 20.6 del ISD, transcrito más abajo, que reduce el 95 por 100
   del valor de adquisición de una empresa
   individual, un negocio profesional o participaciones en entidades. Determinar si la reducción
   estatal concurrente es de esa clase exige leer el precepto estatal y el bien concreto, así que
   entra como booleano (`state_reduction_based_on_asset_nature`) y el módulo no inventa la
   clasificación (ADR 003 §4.2).
3. **La incompatibilidad «entre sí» no la resuelve el módulo.** El art. 8.Uno declara las
   reducciones del artículo incompatibles entre sí «para una misma adquisición», pero el texto no
   fija prelación alguna entre ellas: cada reducción se publica en su propio *scope* con su
   porcentaje y es el contribuyente quien elige la que aplica (ADR 012 §9 y ADR 004 §2). Esa
   elección queda declarada en `incompatibilities` del fragmento del Planner y fuera de este
   módulo, que solo publica la base común y la disponibilidad frente a la reducción estatal.
4. **No se aplican de oficio (apartado Dos.1 y art. 23).** La solicitud del contribuyente «en el
   periodo reglamentario de presentación de la declaración» y el juego del art. 23 con la
   declaración extemporánea, la rectificación posterior y la renuncia son materia del procedimiento
   y de los plazos de presentación: entran como hecho del llamador
   (`reduction_requested_by_taxpayer`) y el módulo no los reconstruye (ADR 003 §4.2). El art. 23
   se transcribe porque es la norma a la que el art. 8.Dos.1 remite.
5. **La base del apartado Dos.2 es una resta de tres importes legales.** «El porcentaje de
   reducción se aplicará sobre el resultado de deducir del valor del bien o derecho el importe de
   las cargas y gravámenes que contempla el artículo 12 [...] así como la parte proporcional del
   importe de las deudas que sean deducibles de acuerdo con el artículo 17». Los tres importes
   entran ya determinados por el llamador: el valor del bien con el art. 9 de la Ley 29/1987 y las
   cargas y deudas con los arts. 12 y 17.
6. **El prorrateo de las deudas no tiene clave en el texto (ADR 012 §9).** El art. 8.Dos.2 habla
   de «la parte proporcional del importe de las deudas» sin decir cuál es la proporción, y añade
   «siempre que estos últimos se hubieran tenido en cuenta en la fijación de la base imponible
   individual del causahabiente»: la comprobación exige comparar con una base ya liquidada, que el
   *scope* no recibe. El importe entra por tanto ya prorrateado y ya comprobado por el llamador,
   sin que el módulo invente una regla de reparto (ADR 003 §4.2).
7. **La base del apartado Dos.2 no se acota en `$0`.** El precepto ordena deducir del valor del
   bien las cargas y la parte proporcional de las deudas y no declara que el resultado no pueda ser
   negativo; la misma resta del art. 9.1.b) de la Ley 29/1987 tampoco lo declara, y allí el
   proyecto ya decidió publicarla con su signo (ADR 012 §5.6, ADR 031 §1 y §5.1). Acotarla en `$0`
   donde la ley no lo manda ocultaría que las cargas y las deudas superan el valor del bien: el
   suelo de ADR 003 §4.1 alcanza a toda deducción en cuota, no a una base de cálculo (ADR 031 §1,
   punto 3). La resta se hace en `money` sobre importes legales y sin ningún producto ni división,
   así que no hay cadena que arrastrar en `decimal` ni redondeo que vigilar (ADR 003 §3.c.2 y §3.d).
8. **Las dos minoraciones de la base conservan su signo.** Las cargas y gravámenes del art. 12 y la
   parte proporcional de las deudas del art. 17 son sumandos de la base: entran con el signo que el
   llamador acredita y el módulo no las acota una a una ni las corrige. Un importe negativo es un
   dato fuera de dominio del llamador que se propaga como tal (ADR 023 §2, ADR 003 §4.4 y ADR 031
   §5.2).
9. **La base se publica con independencia de que las reducciones estén disponibles.** El
   apartado Dos.2 define una magnitud —el valor del bien menos cargas y deudas— y el apartado Uno
   y el Dos.1 dicen cuándo puede aplicarse una reducción sobre ella. Son dos salidas distintas y
   cada una responde de su propio precepto: `reduction_base` no se anula cuando
   `regional_reductions_available` es falso, porque el texto no convierte la base en cero, y el
   llamador decide con el booleano si aplica el porcentaje. Anularla aquí escondería un dato que
   el contribuyente necesita para la autoliquidación. El booleano tampoco depende del signo de
   `reduction_base` —el apartado Dos.2 no acota la resta y una base negativa es un dato fuera de
   dominio del llamador (ADR 003 §4.4)— ni certifica los requisitos de ninguna reducción concreta,
   que publica el `scope` de cada una: es la conjunción de la solicitud del apartado Dos.1 y de la
   incompatibilidad del apartado Uno, y nada más (ADR 042 §4).
10. **Lo que el módulo no modela porque no tiene efecto en un importe.** El apartado Dos.3, que
   prohíbe al causahabiente «actos de disposición u operaciones societarias que [...] puedan dar
   lugar a una aminoración sustancial del valor de adquisición», y el art. 23.Dos, que obliga a
   ingresar la cantidad derivada del beneficio con intereses de demora si se incumplen requisitos
   posteriores al devengo, son obligaciones cuyo incumplimiento se regulariza fuera del cálculo
   (en la reducción ya practicada), no reglas de este *scope*: no se inventa una salida para ellas
   (ADR 003 §4.2).
11. **El límite de 60.000 euros y el plazo de seis meses del apartado Tres no son de este
    ticket.** Son requisitos de la reducción por dinero destinado a la primera vivienda habitual y
    su cómputo se resuelve en `W5-ISD-GA-02` (ADR 012 §9). Este módulo no los recibe ni los
    comprueba.

## Decreto Legislativo 1/2011 (Galicia) — Artículo 8.Uno y Dos

Artículo 8. Reducciones de carácter objetivo.

Uno. Incompatibilidad de reducciones.

Las reducciones contempladas en este artículo son propias de la comunidad autónoma, siendo incompatibles, para una misma adquisición, entre sí y con la aplicación de las reducciones reguladas en la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, o con las consideradas en leyes especiales en relación con este impuesto siempre que hubiesen sido establecidas en consideración a la naturaleza del bien objeto de aquellas.

Dos. Normas comunes.

1\. Las reducciones contempladas en este artículo no se aplicarán de oficio, habiendo de solicitarse por el sujeto pasivo/contribuyente conforme a lo establecido en el artículo 23 de la presente ley.

2\. El porcentaje de reducción se aplicará sobre el resultado de deducir del valor del bien o derecho el importe de las cargas y gravámenes que contempla el artículo 12 de la Ley 29/1987, de 18 de diciembre, así como la parte proporcional del importe de las deudas que sean deducibles de acuerdo con el artículo 17 de la misma ley, siempre que estos últimos se hubieran tenido en cuenta en la fijación de la base imponible individual del causahabiente.

3\. El causahabiente no podrá hacer actos de disposición u operaciones societarias que, directa o indirectamente, puedan dar lugar a una aminoración sustancial del valor de adquisición.

## Artículo 23. Beneficios fiscales no aplicables de oficio

Uno. Los beneficios fiscales que dependan del cumplimiento por el contribuyente de cualquier requisito en un momento posterior al devengo no se aplicarán de oficio, habiendo de solicitarse expresamente por el contribuyente en el periodo reglamentario de presentación de la declaración del impuesto, practicándose dichos beneficios fiscales en la correspondiente autoliquidación.

En el caso de declaración extemporánea sin requerimiento previo, la solicitud deberá realizarse en la presentación de la declaración, practicándose dichos beneficios fiscales en la correspondiente autoliquidación.

En el supuesto de que en la autoliquidación presentada no se hubiesen aplicado los citados beneficios fiscales, no podrá rectificarse con posterioridad en cuanto a la aplicación del beneficio fiscal, salvo que la solicitud de rectificación se hubiese presentado en el periodo reglamentario de declaración.

La ausencia de solicitud del beneficio fiscal dentro del plazo reglamentario de declaración o su no aplicación en la autoliquidación se entenderá como una renuncia a la aplicación del mismo.

Dos. En caso de incumplimiento de los requisitos que hayan de cumplirse con posterioridad al devengo del impuesto, deberá ingresarse la cantidad derivada del beneficio fiscal junto con los intereses de demora. A estos efectos, el sujeto pasivo deberá practicar la correspondiente autoliquidación y presentarla en el plazo señalado en la norma que regula el beneficio fiscal, a computar desde el momento en que se incumplieran los requisitos. Cuando la norma que regula el beneficio fiscal no establezca un plazo, el ingreso y presentación de la autoliquidación se hará dentro del plazo reglamentario de declaración establecido en las normas reguladoras de cada tributo.

## Ley 22/2009, de 18 de diciembre — Artículo 48. Alcance de las competencias normativas en el Impuesto sobre Sucesiones y Donaciones

Texto de la norma que atribuye la competencia y obliga a especificar la naturaleza de la reducción
(apartado 1.a), párrafo tercero) y con la que el art. 8.Uno declara la incompatibilidad.

1\. En el Impuesto sobre Sucesiones y Donaciones, las Comunidades Autónomas podrán asumir competencias normativas sobre:

a) Reducciones de la base imponible: Las Comunidades Autónomas podrán crear, tanto para las transmisiones ``ínter vivos´´, como para las mortis causa, las reducciones que consideren convenientes, siempre que respondan a circunstancias de carácter económico o social propias de la Comunidad Autónoma de que se trate.

Asimismo, las Comunidades Autónomas podrán regular las establecidas por la normativa del Estado, manteniéndolas en condiciones análogas a las establecidas por éste o mejorándolas mediante el aumento del importe o del porcentaje de reducción, la ampliación de las personas que puedan acogerse a la misma o la disminución de los requisitos para poder aplicarla.

Cuando las Comunidades Autónomas creen sus propias reducciones, éstas se aplicarán con posterioridad a las establecidas por la normativa del Estado. Si la actividad de la Comunidad Autónoma consistiese en mejorar una reducción estatal, la reducción mejorada sustituirá, en esa Comunidad Autónoma, a la reducción estatal. A estos efectos, las Comunidades Autónomas, al tiempo de regular las reducciones aplicables deberán especificar si la reducción es propia o consiste en una mejora de la del Estado.

b) Tarifa del impuesto.

c) Cuantías y coeficientes del patrimonio preexistente.

d) Deducciones y bonificaciones de la cuota.

Las deducciones y bonificaciones aprobadas por las Comunidades Autónomas resultarán, en todo caso, compatibles con las deducciones y bonificaciones establecidas en la normativa estatal reguladora del impuesto y no podrán suponer una modificación de las mismas. Estas deducciones y bonificaciones autonómicas se aplicarán con posterioridad a las reguladas por la normativa del Estado.

2\. Las Comunidades Autónomas también podrán regular los aspectos de gestión y liquidación. No obstante, el Estado retendrá la competencia para establecer el régimen de autoliquidación del impuesto con carácter obligatorio en las diferentes Comunidades Autónomas, implantando éste conforme cada Administración autonómica vaya estableciendo un servicio de asistencia al contribuyente para cumplimentar la autoliquidación del impuesto.

## Ley 29/1987, de 18 de diciembre — Artículo 20.6

Reducción estatal del 95 por 100 dictada «en consideración a la naturaleza del bien»: es el caso
típico con el que el art. 8.Uno declara la incompatibilidad, y el que el llamador acredita con
`state_reduction_based_on_asset_nature`.

6\. En los casos de transmisión de participaciones "ínter vivos", en favor del cónyuge, descendientes o adoptados, de una empresa individual, un negocio profesional o de participaciones en entidades del donante a los que sea de aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se aplicará una reducción en la base imponible para determinar la liquidable del 95 por 100 del valor de adquisición, siempre que concurran las condiciones siguientes:

a) Que el donante tuviese sesenta y cinco o más años o se encontrase en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante viniere ejerciendo funciones de dirección, dejara de ejercer y de percibir remuneraciones por el ejercicio de dichas funciones desde el momento de la transmisión.

A estos efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al Consejo de Administración de la sociedad.

c) En cuanto al donatario, deberá mantener lo adquirido y tener derecho a la exención en el Impuesto sobre el Patrimonio durante los diez años siguientes a la fecha de la escritura pública de donación, salvo que falleciera dentro de este plazo.

Asimismo, el donatario no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición. Dicha obligación también resultará de aplicación en los casos de adquisiciones "mortis causa" a que se refiere la letra c) del apartado 2 de este artículo.

En el caso de no cumplirse los requisitos a que se refiere el presente apartado, deberá pagarse la parte del impuesto que se hubiere dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

## El `scope` del ticket

```catala-metadata
# Art. 8, apartados Uno y Dos, del Decreto Legislativo 1/2011 (Galicia): naturaleza propia de
# las reducciones de la donación, incompatibilidades y base sobre la que se aplica el porcentaje.
declaration scope GaliciaIsdDonationReductionRules:
  # Art. 8.Uno: «Las reducciones contempladas en este artículo son propias de la comunidad
  # autónoma, siendo incompatibles, para una misma adquisición, entre sí y con la aplicación de
  # las reducciones reguladas en la Ley 29/1987, de 18 de diciembre, del impuesto sobre
  # sucesiones y donaciones, o con las consideradas en leyes especiales en relación con este
  # impuesto siempre que hubiesen sido establecidas en consideración a la naturaleza del bien
  # objeto de aquellas».
  input state_reduction_based_on_asset_nature content boolean
  # Art. 8.Dos.1: «Las reducciones contempladas en este artículo no se aplicarán de oficio,
  # habiendo de solicitarse por el sujeto pasivo/contribuyente conforme a lo establecido en el
  # artículo 23 de la presente ley».
  input reduction_requested_by_taxpayer content boolean
  # Art. 8.Dos.2: «El porcentaje de reducción se aplicará sobre el resultado de deducir del
  # valor del bien o derecho el importe de las cargas y gravámenes que contempla el artículo 12
  # de la Ley 29/1987 [...] así como la parte proporcional del importe de las deudas que sean
  # deducibles de acuerdo con el artículo 17 de la misma ley».
  input asset_or_right_value content money
  input charges_and_encumbrances_amount content money
  input proportional_deductible_debts_amount content money
  output regional_reductions_available content boolean
  # Art. 8.Dos.2: la base es «el resultado de deducir del valor del bien o derecho» las cargas y
  # gravámenes del art. 12 y la parte proporcional de las deudas del art. 17. El precepto no
  # declara que el resultado no pueda ser negativo, así que se publica con su signo, como la
  # misma resta del art. 9.1.b) estatal (ADR 003 §4.1 y §4.4, ADR 012 §5.6 y ADR 031 §1 y §6.1).
  output reduction_base content money
```

## Artículo 8.Dos.2. Base sobre la que se aplica el porcentaje

El apartado Dos.2 fija una sola magnitud: el valor del bien o derecho menos las cargas y
gravámenes del art. 12 de la Ley 29/1987 y la parte proporcional de las deudas deducibles del
art. 17. La resta se hace en `money` sobre importes legales ya determinados y sin producto ni
división, de modo que no hay cadena que arrastrar en `decimal` (ADR 003 §3.c.2).

El precepto no declara que el resultado no pueda ser negativo, y el art. 9.1.b) de la Ley 29/1987,
que ordena la misma resta, tampoco lo declara: por eso la base se publica con su signo (ADR 012
§5.6 y ADR 031 §1). Acotarla en `$0` donde la ley no lo manda ocultaría que las cargas y las deudas
superan el valor del bien; el suelo de ADR 003 §4.1 alcanza a las deducciones en cuota, no a una
base de cálculo (ADR 031 §1, punto 3). Las dos minoraciones tampoco se acotan una a una: son
sumandos de la base y conservan el signo que el llamador acredita (ADR 023 §2 y ADR 031 §5.2).

```catala
scope GaliciaIsdDonationReductionRules:
  # Art. 8.Dos.2: «el resultado de deducir del valor del bien o derecho el importe de las cargas
  # y gravámenes que contempla el artículo 12 [...] así como la parte proporcional del importe de
  # las deudas que sean deducibles de acuerdo con el artículo 17». Los tres importes llegan
  # determinados por el llamador (notas 5 y 6): la resta no reclasifica nada.
  definition reduction_base equals
    asset_or_right_value
    - charges_and_encumbrances_amount
    - proportional_deductible_debts_amount
```

## Artículos 8.Uno y 8.Dos.1. Disponibilidad de las reducciones autonómicas

Las dos reglas comunes del artículo deciden si el contribuyente puede aplicar alguna de las
reducciones gallegas de la donación a esta adquisición, y son acumulativas: la reducción tiene que
haberla solicitado el sujeto pasivo (apartado Dos.1, con remisión al art. 23) y no puede concurrir
una reducción estatal establecida en consideración a la naturaleza del bien (apartado Uno). Cuando
cualquiera de las dos falta, la reducción autonómica no está disponible.

La incompatibilidad «entre sí» que el apartado Uno declara entre las reducciones del artículo no
entra en esta salida: el texto no fija prelación y la elección es del contribuyente (nota 3).

```catala
scope GaliciaIsdDonationReductionRules:
  # Art. 8.Dos.1: «Las reducciones contempladas en este artículo no se aplicarán de oficio,
  # habiendo de solicitarse por el sujeto pasivo/contribuyente conforme a lo establecido en el
  # artículo 23». La solicitud es un hecho del llamador; el plazo reglamentario y la renuncia del
  # art. 23 son procedimentales (nota 4).
  # Art. 8.Uno: las reducciones son incompatibles «con la aplicación de las reducciones reguladas
  # en la Ley 29/1987 [...] siempre que hubiesen sido establecidas en consideración a la
  # naturaleza del bien objeto de aquellas». Solo alcanza a las estatales de esa clase, y por eso
  # el hecho llega como booleano (nota 2, ADR 012 §9).
  definition regional_reductions_available equals
    reduction_requested_by_taxpayer
    and not (state_reduction_based_on_asset_nature)
```

