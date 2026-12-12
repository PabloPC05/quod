> Using Galicia_isd_agrarian_and_forest_reductions

# Tests (Oracle) — W5-ISD-GA-03 Reducciones gallegas del 99 % por explotaciones agrarias, fincas forestales en gestión conjunta y fincas rústicas

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado de
la Comunidad Autónoma de Galicia (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests. La spec que se prueba es la `catala-metadata` congelada por el Planner (huella
`d474e020047346e008a940edf8c8648fa0733aec6cac3d8578d55fc42559b7c2`).

## Cuentas de partida

Texto de los artículos (cita literal):

- Art. 8.Cinco: «En los casos de transmisiones de participaciones *inter vivos* de una explotación
  agraria o fincas rústicas ubicadas en Galicia o de derechos de usufructo sobre estas, se aplicará
  una reducción en la base imponible, para determinar la base liquidable, del 99 % del valor de
  adquisición, siempre y cuando concurran las siguientes condiciones: a) Que la persona donante tenga
  65 o más años o esté en situación de incapacidad permanente en grado de absoluta o gran invalidez.
  b) Que a la fecha del devengo la persona donante tenga la condición de agricultora profesional y
  haya perdido tal condición como consecuencia de la donación. c) Que la adquisición corresponda al
  cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad o
  afinidad, hasta el cuarto grado incluido, de la persona donante. d) Que la persona adquirente
  mantenga en su patrimonio la explotación agraria o finca rústica y su condición de agricultora
  profesional durante los cinco años siguientes al devengo del impuesto, salvo que dentro de dicho
  plazo falleciera la persona adquirente o transmitiera la explotación en virtud de pacto sucesorio
  de conformidad con lo previsto en la Ley de derecho civil de Galicia. e) Que la explotación agraria
  hubiera venido realizando, efectivamente, actividades agrarias y la persona agricultora profesional
  haya mantenido tal condición durante un periodo superior a los dos años anteriores al devengo del
  impuesto».
- Art. 8.Siete: «Cuando en la base imponible de una adquisición lucrativa inter vivos estén incluidas
  parcelas forestales que formen parte de la superficie de gestión y comercialización conjunta de
  producciones que realicen agrupaciones de propietarios forestales dotadas de personalidad jurídica,
  se practicará una reducción del 99% del valor de dichas fincas siempre que se mantenga la propiedad
  por el plazo, contenido en los estatutos sociales, que reste para el cumplimiento del compromiso de
  la agrupación de permanencia obligatoria en la gestión conjunta de las parcelas. Para la aplicación
  de esta reducción se deberá acompañar a la declaración del impuesto los justificantes expedidos por
  la consellería competente en materia de medio rural que acrediten la inclusión de dichas fincas en
  la agrupación de propietarios forestales».
- Art. 8.Nueve: «En los casos en que en la base imponible de una adquisición lucrativa inter vivos
  esté incluido el valor de fincas rústicas, se practicará una reducción del 99 % del mencionado
  valor cuando concurran las siguientes circunstancias: a) Que la adquisición corresponda al cónyuge,
  descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad o afinidad,
  hasta el cuarto grado incluido, de la persona donante. b) Que la adquisición se formalice en
  escritura pública. c) Que las fincas rústicas adquiridas no estén en situación de abandono o, si lo
  están, cambie esa situación en el plazo de un año desde la adquisición. d) Que se mantengan las
  fincas adquiridas al margen de una situación de abandono durante, al menos, un plazo de cinco años
  desde su adquisición o desde el momento en que cambió dicha situación de abandono, salvo que el
  adquirente fallezca antes de dicho plazo».
- Art. 8.Nueve, párrafo quinto: «En caso de que sobre el suelo rústico exista una construcción que no
  esté afecta a una explotación agraria en funcionamiento, la reducción no se extenderá a la parte de
  la base liquidable que se corresponda con el valor de dicha construcción y del suelo sobre el que se
  asienta, salvo que en el plazo máximo de un año desde que tuvo lugar la adquisición de las fincas
  rústicas se incorporen a polígonos agroforestales, proyectos de aldeas modelo o agrupaciones de
  gestión conjunta previstos en la Ley 11/2021, de 14 de mayo, de recuperación de la tierra agraria
  de Galicia, o bien dichas fincas ya hayan estado adheridas a alguno de estos instrumentos en el
  momento en que tuvo lugar la adquisición lucrativa inter vivos. En ese caso, la reducción sí
  comprenderá el valor de las construcciones que existan sobre las fincas y del suelo sobre el que se
  asienten».
- Art. 8.Dos.2: «El porcentaje de reducción se aplicará sobre el resultado de deducir del valor del
  bien o derecho el importe de las cargas y gravámenes que contempla el artículo 12 de la Ley 29/1987
  […] así como la parte proporcional del importe de las deudas que sean deducibles […]». El llamador
  entrega el valor ya neto de cargas y deudas, de modo que aquí no hay una segunda resta.

## Cómo se calcula cada importe

### El tipo es un 99 % y hay un solo redondeo

Las tres reducciones son el mismo producto: `0,99 × valor`. La cadena va en `decimal` y se convierte
a `money` una sola vez, en el último paso (ADR 003 §3.d), porque `money` redondea en cada operación y
un producto intermedio sobre `money` redondearía dos veces (`docs/WAVE2C_SAFETY_NET.md`, regla 1). El
redondeo al céntimo es a la mitad más próxima alejándose de cero (ADR 003 §3).

Granularidad del 99 % sobre un valor en céntimos `c`: el producto en céntimos es `0,99 × c`, cuyo
tercer decimal solo puede acabar en 0 o en 5. El empate exacto (0,99 × c con fracción de medio
céntimo) ocurre cuando `99 × c ≡ 50 (mod 100)`, es decir cuando `c` es múltiplo de 50: `$0.50` da
0,495 → `$0.50` y `$1.50` da 1,485 → `$1.49`. En los dos casos el empate se resuelve alejándose de
cero, así que nunca se pierde el medio céntimo; los dos casos están aquí para fijarlo, porque truncar
daría `$0.49` y `$1.48`.

### Suelo en `$0` y valor negativo

El valor de adquisición no puede ser negativo: la ley habla del «valor de adquisición» ya determinado
por el llamador y ADR 003 §4.1 fija el suelo `$0` en toda deducción y en cada sumando por separado.
Una reducción en la base liquidable es una deducción de la base (así la trata el art. 8.Dos.2 al
mandar aplicarla «sobre el resultado de deducir»), de modo que un importe negativo de entrada se acota
en `$0.00` y no genera una reducción negativa que aumentaría la base. Se prueba con `-$0.01` (que es a
la vez el punto `u − 0.01` del umbral `$0`) y con `-$1,000.00`.

### Umbrales en años: los entrega el llamador y su frontera es «superior a» y «hasta»

Los plazos de estos artículos no son campos del scope: la spec congelada los agrupa en booleanos que
el llamador acredita (ADR 003 §4.2). Lo que sí fija este fichero es qué lado de cada frontera
corresponde a cada valor del booleano, con el cómputo de fechas explícito en el comentario del caso:

| Umbral | Texto | Frontera | Lado que cumple | Lado que no cumple |
| :--- | :--- | :--- | :--- | :--- |
| 65 años | art. 8.Cinco.a) «65 o más años» | edad cumplida 65 | 65 y 66 | 64 y 0 |
| 2 años | art. 8.Cinco.e) «periodo superior a los dos años» | 2 años exactos | 2 años y 1 día | 2 años exactos y menos |
| 4 años | art. 8.Cinco.c) y 8.Nueve.a) «hasta el cuarto grado incluido» | cuarto grado | cuarto grado | quinto grado |
| 5 años | art. 8.Cinco.d) y 8.Nueve.d) «cinco años» / «al menos cinco años» | 5 años | hasta el último día del quinto año | menos de 5 años sin fallecimiento |
| 1 año | art. 8.Nueve.c) «cambie esa situación en el plazo de un año» | último día del año | el mismo día del año siguiente | el día siguiente |

Aviso de redacción sobre el umbral «4 años» del backlog: el art. 8 no usa ningún plazo de cuatro años.
El único «cuatro» del artículo es el cuarto grado de parentesco del 8.Cinco.c) y del 8.Nueve.a). Se
cubre como frontera de grado (cuarto incluido, quinto excluido) y no como plazo; el «mantenimiento en
el patrimonio» que el backlog cita junto a él es el plazo de cinco años, que se prueba aparte (duda
abierta en el cierre del ticket).

Cómputo de los plazos de año, con el art. 5.1 del Código Civil
(`sources/aux/2026/BOE-A-1889-4763.md`) en la mano: el plazo de un año señalado desde `|2024-02-29|`
vence el `|2025-02-28|`, porque en el mes de vencimiento no hay día equivalente al 29 y se está al
último día del mes. Ese es exactamente el punto que rompe un cómputo de plazos hecho con aritmética de
días, y por eso el caso del abandono revertido lo usa como frontera: la reversión el `|2025-02-28|`
está dentro del año y la del `|2025-03-01|` está fuera.

### Construcción sobre suelo rústico: el valor elegible del art. 8.Nueve

El párrafo quinto deja fuera de la reducción «el valor de dicha construcción y del suelo sobre el que
se asienta» cuando la construcción no está afecta a una explotación agraria en funcionamiento, salvo
incorporación (o adhesión previa) a los instrumentos de la Ley 11/2021. La spec congelada publica
`construction_on_rural_land_value` como el valor de esa construcción y del suelo sobre el que se
asienta (su nota lo dice literalmente), así que el valor elegible es una resta:

- `valor elegible = rural_plots_value − construction_on_rural_land_value` cuando la construcción no
  está afecta y no está incorporada;
- `valor elegible = rural_plots_value` en cualquier otro caso (afecta a explotación en funcionamiento,
  o incorporada o adherida a los instrumentos de gestión conjunta).

La resta se acota en `$0.00` por abajo (ADR 003 §4.1): si la construcción vale tanto como las fincas
o más, no queda base que reducir. Sobre el valor elegible se aplica el 0,99 con un solo redondeo.

### Tramos de escala y «cuota íntegra»

Este ticket no toca ninguna escala: el art. 8 son reducciones de la base imponible de Galicia y no
declaran tipos por tramos. La comprobación de «el límite pertenece al tramo inferior» (ADR 003 §1.2) y
la coherencia de la columna «cuota íntegra» del cuadro del BOE corresponden al ticket de la escala
(W5-ISD-GA-05) y no se duplican aquí. La regla §1.2 se aplica donde estos artículos sí tienen
frontera: el importe exactamente igual a un umbral pertenece al lado que el texto concede, porque los
cinco dicen «99 %», «o más», «hasta el cuarto grado incluido» o «al menos», nunca «inferior a».

### Cadena de excepciones: no hay `Conflict` que resolver

Las condiciones de los tres apartados son una conjunción de requisitos («siempre y cuando concurran»,
«siempre que», «cuando concurran»), no excepciones que compitan entre sí, y el art. 8 no declara
incompatibilidad entre la reducción del Cinco, la del Siete y la del Nueve. Las dos únicas excepciones
del texto son la del art. 8.Cinco.d) («salvo que dentro de dicho plazo falleciera la persona
adquirente o transmitiera la explotación en virtud de pacto sucesorio») y la del párrafo quinto del
8.Nueve («salvo que […] se incorporen […] o bien dichas fincas ya hayan estado adheridas»), y las dos
entran por un campo booleano del llamador, no por una etiqueta del módulo. Por eso ningún caso de este
fichero espera `Conflict` ni se apoya en `not` para silenciarlo (`AGENTS.md` §1.2).

Queda fuera del scope, y se abre como duda, la autoliquidación complementaria del art. 8.Nueve,
párrafo sexto: cuando pasa el año sin incorporación, el adquirente debe «incorporar a la base
liquidable el 99 % del valor de las construcciones»; la spec congelada no tiene ninguna salida que
represente esa regularización.

## Cálculo a mano: art. 8.Cinco (`GaliciaIsdAgrarianExploitationReduction`)

`0,99 × V` en `decimal`, una sola conversión a `money`. Todas las condiciones del art. 8.Cinco en
`true` salvo donde la fila diga otra cosa; el valor por defecto de la edad del donante es 68 años.

| Caso | Valor V | 0,99 × V | Esperado |
| :--- | ---: | ---: | ---: |
| Valor cero, condiciones cumplidas | $0.00 | 0,00 | $0.00 |
| Un céntimo | $0.01 | 0,0099 → 0,01 | $0.01 |
| Un céntimo negativo | -$0.01 | acotado a 0,00 | $0.00 |
| Valor negativo | -$1,000.00 | acotado a 0,00 | $0.00 |
| Caso corriente | $100,000.00 | 99.000,00 | $99,000.00 |
| Con céntimos | $12,345.67 | 12.222,2133 → 12.222,21 | $12,222.21 |
| Empate exacto al alza | $0.50 | 0,495 → 0,50 | $0.50 |
| Segundo empate exacto | $1.50 | 1,485 → 1,49 | $1.49 |
| El 99 % no es el 100 % | $10,000.00 | 9.900,00 | $9,900.00 |
| Edad 65 exacta (frontera) | $100,000.00 | 99.000,00 | $99,000.00 |
| Edad 66 | $2,000.00 | 1.980,00 | $1,980.00 |
| Edad 64 sin incapacidad | $100,000.00 | sin reducción | $0.00 |
| Edad 0 | $100,000.00 | sin reducción | $0.00 |
| Edad 40 con incapacidad absoluta | $100,000.00 | 99.000,00 | $99,000.00 |
| Donante no pierde la condición | $100,000.00 | sin reducción | $0.00 |
| Parentesco fuera del círculo | $100,000.00 | sin reducción | $0.00 |
| No mantiene cinco años | $100,000.00 | sin reducción | $0.00 |
| Fallecimiento dentro del plazo | $100,000.00 | 99.000,00 | $99,000.00 |
| Actividad de dos años exactos | $100,000.00 | sin reducción | $0.00 |
| Actividad de dos años y un día | $100,000.00 | 99.000,00 | $99,000.00 |
| Las cinco condiciones en falso | $500,000.00 | sin reducción | $0.00 |

## GaliciaIsdAgrarianExploitationReduction — art. 8.Cinco

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Valor_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Valor_Cero:
  # Umbral `$0` en su punto exacto: 0,99 × 0,00 = 0,00. Las cinco condiciones del art. 8.Cinco
  # concurren, así que la reducción se aplica y su importe es cero. $0.00.
  definition result.donated_agrarian_exploitation_value equals $0.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Un_Centimo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Un_Centimo:
  # Umbral `$0` en `u + 0,01`: 0,99 × 0,01 = 0,0099, que al céntimo sube a 0,01 porque el tercer
  # decimal es 9. El primer céntimo de valor ya genera un céntimo de reducción. $0.01.
  definition result.donated_agrarian_exploitation_value equals $0.01
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Un_Centimo_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Un_Centimo_Negativo:
  # Umbral `$0` en `u − 0,01`, que solo se alcanza con un valor negativo: -0,01 no es un «valor de
  # adquisición» y ADR 003 §4.1 lo acota en $0.00 antes del producto, de modo que 0,99 × 0,00 = 0,00
  # y no -0,01. $0.00.
  definition result.donated_agrarian_exploitation_value equals -$0.01
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Valor_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Valor_Negativo:
  # Importe negativo literal fuera de contrato: el suelo `$0` de ADR 003 §4.1 impide que la
  # reducción aumente la base liquidable. 0,99 × (-1.000,00) = -990,00 se acota en $0.00.
  definition result.donated_agrarian_exploitation_value equals -$1,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Reduccion_Corriente:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Reduccion_Corriente:
  # Caso corriente de una explotación agraria: 0,99 × 100.000,00 = 99.000,00. La reducción deja
  # 1.000,00 en la base liquidable, que es exactamente el 1 % que el 99 % no alcanza. $99,000.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Tipo_No_Es_El_Cien:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Tipo_No_Es_El_Cien:
  # El tipo es el 99 % y no el 100 %: 0,99 × 10.000,00 = 9.900,00, que deja 100,00 sin reducir. Si
  # se aplicara el 100 % saldrían 10.000,00. $9,900.00.
  definition result.donated_agrarian_exploitation_value equals $10,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Valor_Con_Centimos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Valor_Con_Centimos:
  # Un solo redondeo sobre el producto: 0,99 × 12.345,67 = 12.222,2133 → 12.222,21. Un producto
  # intermedio sobre `money` desviaría el céntimo. $12,222.21.
  definition result.donated_agrarian_exploitation_value equals $12,345.67
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $12,222.21
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Empate_Al_Alza:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Empate_Al_Alza:
  # Empate exacto del 99 %: 0,99 × 0,50 = 0,495 y la mitad se aleja de cero → 0,50. Truncar daría
  # 0,49. $0.50.
  definition result.donated_agrarian_exploitation_value equals $0.50
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $0.50
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Segundo_Empate:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Segundo_Empate:
  # Segundo empate exacto: 0,99 × 1,50 = 1,485 → 1,49 (la mitad del céntimo se aleja de cero).
  # Truncar daría 1,48. $1.49.
  definition result.donated_agrarian_exploitation_value equals $1.50
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $1.49
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_65_Exacta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_65_Exacta:
  # Frontera del art. 8.Cinco.a) en su punto exacto: «65 o más años» incluye los 65 cumplidos
  # (ADR 002: `completed_age >= 65`, con el Manual de la AEAT). 0,99 × 100.000,00 = 99.000,00.
  # $99,000.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_66:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_66:
  # Un año por encima de la frontera: sigue cumpliendo la letra a). 0,99 × 2.000,00 = 1.980,00.
  # $1,980.00.
  definition result.donated_agrarian_exploitation_value equals $2,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $1,980.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_64:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_64:
  # Un año por debajo de la frontera y sin incapacidad: la letra a) no se cumple y no hay
  # reducción, aunque las demás condiciones estén en `true`. $0.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Edad_Cero:
  # Edad 0 como extremo inferior del campo: la letra a) exige 65 o más, así que un donante de 0
  # años no cumple y no hay reducción de 99.000,00. $0.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 0
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Incapacidad_Sin_Edad:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Incapacidad_Sin_Edad:
  # Segunda rama de la letra a), que es una disyunción: «65 o más años o esté en situación de
  # incapacidad permanente en grado de absoluta o gran invalidez». Con 40 años y la incapacidad
  # acreditada la reducción se aplica: 0,99 × 100.000,00 = 99.000,00. $99,000.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 40
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Sin_Perdida_De_Condicion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Sin_Perdida_De_Condicion:
  # Art. 8.Cinco.b): el donante no pierde la condición de agricultor profesional con la donación,
  # así que falta una condición y no hay reducción. $0.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals false
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Colateral_Quinto_Grado:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Colateral_Quinto_Grado:
  # Frontera del umbral de grado del art. 8.Cinco.c): «hasta el cuarto grado incluido» deja fuera al
  # colateral de quinto grado, que es el caso que aquí se declara. $0.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_No_Mantiene_Cinco_Anios:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_No_Mantiene_Cinco_Anios:
  # Art. 8.Cinco.d): devengo el |2026-12-31| y la explotación se transmite el |2030-06-30| sin pacto
  # sucesorio, es decir antes de que venza el plazo el |2031-12-31|. No se mantiene «durante los
  # cinco años siguientes al devengo» y no hay reducción. $0.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals false
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Fallecimiento_En_El_Plazo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Fallecimiento_En_El_Plazo:
  # Excepción del art. 8.Cinco.d): «salvo que dentro de dicho plazo falleciera la persona
  # adquirente». Devengo |2026-12-31|, fallecimiento el |2029-06-30| (dentro de los cinco años): el
  # requisito se tiene por cumplido y la reducción se aplica, 0,99 × 100.000,00 = 99.000,00.
  # $99,000.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Actividad_Dos_Anios_Exactos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Actividad_Dos_Anios_Exactos:
  # Frontera del art. 8.Cinco.e) por su lado estricto: la actividad agraria efectiva debe venir de
  # «un periodo superior a los dos años anteriores al devengo». Del |2024-01-01| al devengo del
  # |2026-01-01| hay exactamente dos años, que no son «superiores a dos», luego no cumple. $0.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals false
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Actividad_Mas_Dos_Anios:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Actividad_Mas_Dos_Anios:
  # Un día más que la frontera: actividad desde el |2023-12-31| hasta el devengo del |2026-01-01|,
  # o sea dos años y un día, que sí es «superior a los dos años». 0,99 × 100.000,00 = 99.000,00.
  # $99,000.00.
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 68
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Todas_Las_Condiciones_En_Falso:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_Oracle_Galicia_W5ISDGA03_Agraria_Todas_Las_Condiciones_En_Falso:
  # Ninguna de las condiciones del art. 8.Cinco concurre sobre un valor alto: 0,99 × 500.000,00
  # serían 495.000,00, pero sin condiciones la reducción no se aplica. $0.00.
  definition result.donated_agrarian_exploitation_value equals $500,000.00
  definition result.donor_completed_age equals 30
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals false
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals false
  definition result.exploitation_activity_over_two_years equals false
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```

## Cálculo a mano: art. 8.Siete (`GaliciaIsdForestLandReduction`)

| Caso | Valor V | 0,99 × V | Esperado |
| :--- | ---: | ---: | ---: |
| Valor cero, requisitos cumplidos | $0.00 | 0,00 | $0.00 |
| Un céntimo | $0.01 | 0,0099 → 0,01 | $0.01 |
| Un céntimo negativo | -$0.01 | acotado a 0,00 | $0.00 |
| Valor negativo | -$1,000.00 | acotado a 0,00 | $0.00 |
| Caso corriente | $100,000.00 | 99.000,00 | $99,000.00 |
| Con céntimos | $12,345.67 | 12.222,2133 → 12.222,21 | $12,222.21 |
| Parcelas corrientes | $50,000.00 | 49.500,00 | $49,500.00 |
| Sin agrupación de propietarios | $50,000.00 | sin reducción | $0.00 |
| Sin certificado de la consellería | $50,000.00 | sin reducción | $0.00 |
| No mantiene el plazo de los estatutos | $50,000.00 | sin reducción | $0.00 |

## GaliciaIsdForestLandReduction — art. 8.Siete

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Valor_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Valor_Cero:
  # Umbral `$0` en su punto exacto: 0,99 × 0,00 = 0,00 con las parcelas incluidas en la agrupación,
  # el certificado de la consellería aportado y el plazo de los estatutos cumplido. $0.00.
  definition result.forest_plots_value equals $0.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Un_Centimo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Un_Centimo:
  # Umbral `$0` en `u + 0,01`: 0,99 × 0,01 = 0,0099 → 0,01. $0.01.
  definition result.forest_plots_value equals $0.01
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Un_Centimo_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Un_Centimo_Negativo:
  # Umbral `$0` en `u − 0,01`, con importe negativo literal: el suelo `$0` de ADR 003 §4.1 lo acota
  # antes del producto, de modo que no sale una reducción de -0,01. $0.00.
  definition result.forest_plots_value equals -$0.01
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Valor_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Valor_Negativo:
  # Importe negativo grande: 0,99 × (-1.000,00) = -990,00 se acota en $0.00; la reducción no puede
  # aumentar la base liquidable. $0.00.
  definition result.forest_plots_value equals -$1,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Reduccion_Corriente:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Reduccion_Corriente:
  # Art. 8.Siete: «una reducción del 99% del valor de dichas fincas». 0,99 × 100.000,00 = 99.000,00
  # y quedan 1.000,00 en la base liquidable. $99,000.00.
  definition result.forest_plots_value equals $100,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction_applies = true
  assertion result.forest_land_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Valor_Con_Centimos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Valor_Con_Centimos:
  # Un solo redondeo: 0,99 × 12.345,67 = 12.222,2133 → 12.222,21. $12,222.21.
  definition result.forest_plots_value equals $12,345.67
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction = $12,222.21
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Parcelas_Corrientes:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Parcelas_Corrientes:
  # Caso corriente con valor redondo: 0,99 × 50.000,00 = 49.500,00. El 1 % que queda en la base son
  # 500,00. $49,500.00.
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction = $49,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Sin_Agrupacion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Sin_Agrupacion:
  # Las parcelas no forman parte de la superficie de gestión y comercialización conjunta de una
  # agrupación de propietarios forestales con personalidad jurídica: falta el presupuesto de la
  # reducción y no hay los 49.500,00 que saldrían con ella. $0.00.
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals false
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction_applies = false
  assertion result.forest_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Sin_Certificado:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_Sin_Certificado:
  # Art. 8.Siete, párrafo segundo: «se deberá acompañar a la declaración del impuesto los
  # justificantes expedidos por la consellería competente en materia de medio rural». Sin ellos no
  # se aplica la reducción. $0.00.
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals false
  definition result.ownership_kept_for_remaining_commitment_term equals true
  assertion result.forest_land_reduction_applies = false
  assertion result.forest_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Forestal_No_Mantiene_El_Plazo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Forestal_No_Mantiene_El_Plazo:
  # El compromiso de permanencia de los estatutos vencía el |2031-12-31| y la propiedad se transmite
  # antes: no se mantiene «la propiedad por el plazo […] que reste para el cumplimiento del
  # compromiso». $0.00.
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals false
  assertion result.forest_land_reduction_applies = false
  assertion result.forest_land_reduction = $0.00
```

## Cálculo a mano: art. 8.Nueve (`GaliciaIsdRuralLandReduction`)

Valor elegible = `R` (fincas rústicas) − `C` (construcción y suelo, cuando queda fuera de la
reducción); después `0,99 × elegible`. Casos con las cuatro circunstancias de las letras a) a d) en
`true` salvo donde la fila diga otra cosa.

| Caso | R | C | Afecta | Incorporada | Elegible | 0,99 × elegible | Esperado |
| :--- | ---: | ---: | :--- | :--- | ---: | ---: | ---: |
| Valor cero | $0.00 | $0.00 | no | no | 0,00 | 0,00 | $0.00 |
| Un céntimo | $0.01 | $0.00 | no | no | 0,01 | 0,0099 → 0,01 | $0.01 |
| Un céntimo negativo | -$0.01 | $0.00 | no | no | acotado a 0,00 | 0,00 | $0.00 |
| Valor negativo | -$1,000.00 | $0.00 | no | no | acotado a 0,00 | 0,00 | $0.00 |
| Caso corriente, sin construcción | $100,000.00 | $0.00 | no | no | 100.000,00 | 99.000,00 | $99,000.00 |
| Con céntimos | $12,345.67 | $0.00 | no | no | 12.345,67 | 12.222,2133 | $12,222.21 |
| Construcción fuera de la reducción | $100,000.00 | $20,000.00 | no | no | 80.000,00 | 79.200,00 | $79,200.00 |
| Construcción no afecta con céntimos | $100,000.00 | $20,000.01 | no | no | 79.999,99 | 79.199,9901 | $79,199.99 |
| Construcción afecta a explotación | $100,000.00 | $20,000.00 | sí | no | 100.000,00 | 99.000,00 | $99,000.00 |
| Construcción incorporada a la Ley 11/2021 | $100,000.00 | $20,000.00 | no | sí | 100.000,00 | 99.000,00 | $99,000.00 |
| Construcción igual al valor de las fincas | $100,000.00 | $100,000.00 | no | no | 0,00 | 0,00 | $0.00 |
| Construcción un céntimo por debajo | $100,000.00 | $99,999.99 | no | no | 0,01 | 0,0099 → 0,01 | $0.01 |
| Construcción un céntimo por encima | $100,000.00 | $100,000.01 | no | no | -0,01 acotado | 0,00 | $0.00 |
| Parentesco fuera del círculo | $100,000.00 | $0.00 | no | no | sin reducción | — | $0.00 |
| Sin escritura pública | $100,000.00 | $0.00 | no | no | sin reducción | — | $0.00 |
| Abandono no revertido en el año | $100,000.00 | $0.00 | no | no | sin reducción | — | $0.00 |
| Abandono revertido el último día del año | $100,000.00 | $0.00 | no | no | 100.000,00 | 99.000,00 | $99,000.00 |
| Abandono revertido el día siguiente | $100,000.00 | $0.00 | no | no | sin reducción | — | $0.00 |
| No mantiene los cinco años | $100,000.00 | $0.00 | no | no | sin reducción | — | $0.00 |
| Mantiene los cinco años | $50,000.00 | $0.00 | no | no | 50.000,00 | 49.500,00 | $49,500.00 |

## GaliciaIsdRuralLandReduction — art. 8.Nueve

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Valor_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Valor_Cero:
  # Umbral `$0` en su punto exacto con las cuatro circunstancias del art. 8.Nueve en `true`: el
  # valor elegible es 0,00 y 0,99 × 0,00 = 0,00. $0.00.
  definition result.rural_plots_value equals $0.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Un_Centimo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Un_Centimo:
  # Umbral `$0` en `u + 0,01`: valor elegible 0,01 y 0,99 × 0,01 = 0,0099 → 0,01. $0.01.
  definition result.rural_plots_value equals $0.01
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Un_Centimo_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Un_Centimo_Negativo:
  # Umbral `$0` en `u − 0,01` con importe negativo literal: el suelo `$0` de ADR 003 §4.1 acota el
  # valor elegible antes del producto y la reducción no sale negativa. $0.00.
  definition result.rural_plots_value equals -$0.01
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Valor_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Valor_Negativo:
  # Importe negativo literal grande: 0,99 × (-1.000,00) = -990,00, acotado en $0.00. $0.00.
  definition result.rural_plots_value equals -$1,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Reduccion_Corriente:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Reduccion_Corriente:
  # Art. 8.Nueve: «una reducción del 99 % del mencionado valor», sin construcción sobre el suelo
  # rústico. 0,99 × 100.000,00 = 99.000,00. $99,000.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Valor_Con_Centimos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Valor_Con_Centimos:
  # Un solo redondeo: 0,99 × 12.345,67 = 12.222,2133 → 12.222,21. $12,222.21.
  definition result.rural_plots_value equals $12,345.67
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $12,222.21
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_No_Afecta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_No_Afecta:
  # Art. 8.Nueve, párrafo quinto: la construcción no afecta a una explotación agraria en
  # funcionamiento y tampoco se incorpora a los instrumentos de la Ley 11/2021, así que ella y el
  # suelo sobre el que se asienta quedan fuera: elegible 100.000,00 - 20.000,00 = 80.000,00 y
  # 0,99 × 80.000,00 = 79.200,00. $79,200.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $20,000.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $79,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_No_Afecta_Con_Centimos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_No_Afecta_Con_Centimos:
  # La resta de la construcción se hace antes del producto y el redondeo es único sobre el valor
  # elegible: 100.000,00 - 20.000,01 = 79.999,99 y 0,99 × 79.999,99 = 79.199,9901 → 79.199,99.
  # $79,199.99.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $20,000.01
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $79,199.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Afecta_Explotacion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Afecta_Explotacion:
  # El párrafo quinto solo excluye la construcción «que no esté afecta a una explotación agraria en
  # funcionamiento». Estando afecta, no se resta nada: elegible 100.000,00 y 0,99 × 100.000,00 =
  # 99.000,00, en lugar de los 79.200,00 del caso anterior. $99,000.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $20,000.00
  definition result.construction_affect_to_operating_exploitation equals true
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Incorporada:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Incorporada:
  # La excepción del párrafo quinto cuando las fincas «se incorporen a polígonos agroforestales,
  # proyectos de aldeas modelo o agrupaciones de gestión conjunta» de la Ley 11/2021 dentro del año
  # desde la adquisición, o ya estuvieran adheridas: «la reducción sí comprenderá el valor de las
  # construcciones». 0,99 × 100.000,00 = 99.000,00. $99,000.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $20,000.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals true
  assertion result.rural_land_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Igual_Al_Valor:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Igual_Al_Valor:
  # La construcción excluida vale exactamente lo mismo que las fincas: el valor elegible es 0,00 y
  # la reducción se queda en 0,00, no en los 99.000,00 del valor total. $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $100,000.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Un_Centimo_Menos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Un_Centimo_Menos:
  # Un céntimo de valor elegible: 100.000,00 - 99.999,99 = 0,01 y 0,99 × 0,01 = 0,0099 → 0,01.
  # $0.01.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $99,999.99
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Por_Encima:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Construccion_Por_Encima:
  # La construcción excluida supera en un céntimo el valor de las fincas: el valor elegible sería
  # -0,01 y el suelo `$0` de ADR 003 §4.1 lo lleva a 0,00, así que la reducción no es negativa.
  # $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $100,000.01
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Colateral_Quinto_Grado:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Colateral_Quinto_Grado:
  # Frontera del umbral de grado del art. 8.Nueve.a): «hasta el cuarto grado incluido» deja fuera al
  # colateral de quinto grado y no hay reducción. $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Sin_Escritura_Publica:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Sin_Escritura_Publica:
  # Art. 8.Nueve.b): «Que la adquisición se formalice en escritura pública». Una adquisición en
  # documento privado, con todo lo demás cumplido, no da la reducción. $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals false
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Abandono_No_Revertido:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Abandono_No_Revertido:
  # Art. 8.Nueve.c): las fincas están abandonadas al adquirirse el |2024-02-29| y el abandono no
  # cesa. La letra c) exige que no lo estén o que «cambie esa situación en el plazo de un año»; no
  # habiendo cambio, no hay reducción. $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals false
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Abandono_Revertido_Ultimo_Dia:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Abandono_Revertido_Ultimo_Dia:
  # Frontera del umbral de un año del art. 8.Nueve.c) por su lado que cumple: adquisición el
  # |2024-02-29|, año bisiesto, y la situación de abandono cambia el |2025-02-28|, que es el último
  # día del plazo de un año contado con el art. 5.1 del Código Civil (en el mes de vencimiento no
  # hay día equivalente al 29 y se está al último día del mes). Cambiar el último día sigue siendo
  # «en el plazo de un año»: 0,99 × 100.000,00 = 99.000,00. $99,000.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Abandono_Revertido_Dia_Siguiente:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Abandono_Revertido_Dia_Siguiente:
  # Un día por fuera del plazo: mismo caso que el anterior pero el abandono cesa el |2025-03-01|, ya
  # fuera del año que se cerró el |2025-02-28|. La letra c) no se cumple. $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals false
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_No_Mantiene_Cinco_Anios:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_No_Mantiene_Cinco_Anios:
  # Art. 8.Nueve.d): adquiridas el |2024-02-29| y vueltas a una situación de abandono en |2027-06-30|,
  # antes de los cinco años que se cumplían el |2029-02-28|, y sin fallecimiento del adquirente.
  # No hay reducción. $0.00.
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals false
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Mantiene_Cinco_Anios:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Mantiene_Cinco_Anios:
  # Las fincas se mantienen al margen del abandono hasta el |2029-02-28| y después se transmiten; la
  # letra d) se cumple y 0,99 × 50.000,00 = 49.500,00. $49,500.00.
  definition result.rural_plots_value equals $50,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction = $49,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Todas_Las_Circunstancias_En_Falso:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_Oracle_Galicia_W5ISDGA03_Rustica_Todas_Las_Circunstancias_En_Falso:
  # Ninguna de las cuatro circunstancias del art. 8.Nueve concurre sobre un valor alto: 0,99 ×
  # 200.000,00 serían 198.000,00, pero sin circunstancias la reducción no se practica. $0.00.
  definition result.rural_plots_value equals $200,000.00
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.acquisition_formalized_in_public_deed equals false
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals false
  definition result.plots_kept_out_of_abandonment_five_years equals false
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```
