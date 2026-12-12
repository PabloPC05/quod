> Module Galicia_isd_agrarian_and_forest_reductions

# W5-ISD-GA-03 — Reducciones gallegas del 99 % por explotaciones agrarias, fincas forestales en gestión conjunta y fincas rústicas

Reducciones propias de la Comunidad Autónoma de Galicia en la base imponible del Impuesto sobre
Sucesiones y Donaciones, para determinar la base liquidable, del 99 % del valor de adquisición de
explotaciones agrarias y fincas rústicas (art. 8.Cinco), de parcelas forestales integradas en la
superficie de gestión y comercialización conjunta de una agrupación de propietarios forestales con
personalidad jurídica (art. 8.Siete) y de fincas rústicas (art. 8.Nueve).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`),
apartados Dos, Cinco, Siete y Nueve del artículo 8 del Decreto Legislativo 1/2011, de 28 de julio,
por el que se aprueba el texto refundido de las disposiciones legales de la Comunidad Autónoma de
Galicia en materia de tributos cedidos por el Estado.

La `catala-metadata` congelada por el Planner (`docs/wave5_backlog/isd_donaciones.json`, ticket
`W5-ISD-GA-03`, huella `d474e020047346e008a940edf8c8648fa0733aec6cac3d8578d55fc42559b7c2`) se
pega completa y sin cambios: no lleva sub-scopes y sus tres `scope` son los que este módulo
implementa.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Un solo redondeo por reducción.** Cada apartado fija «una reducción [...] del 99 %» sobre el
   valor de los bienes: es una sola operación sobre un importe legal, de modo que el producto se
   hace sobre `money` y el céntimo se redondea una única vez (ADR 003 §3.c.2 y §3.d.1). No hay
   ninguna cadena de dos productos o divisiones sobre `money`, y el 99 % es exacto, así que el tipo
   no se redondea antes de aplicarlo (ADR 003 §3.e.2). En el art. 8.Nueve la base de la reducción
   sí es una resta de dos importes legales —el valor de las fincas menos el de la construcción
   excluida—, que en `money` es exacta, y el producto único se hace sobre ese resultado
   (`rounding_notes` del ticket).
2. **El valor llega neto de cargas y deudas (art. 8.Dos.2).** «El porcentaje de reducción se
   aplicará sobre el resultado de deducir del valor del bien o derecho el importe de las cargas y
   gravámenes [...] así como la parte proporcional del importe de las deudas que sean deducibles»:
   esa minoración pertenece a la base imponible individual del causahabiente y la aporta el
   llamador ya resuelta (ADR 003 §4.2). El módulo no la reconstruye.
3. **La solicitud de la reducción no se modela (art. 8.Dos.1).** «Las reducciones contempladas en
   este artículo no se aplicarán de oficio, habiendo de solicitarse por el sujeto
   pasivo/contribuyente»: el `scope` resuelve el supuesto de hecho y el requisito procedimental es
   del llamador.
4. **Suelo en `$0`.** Una reducción de la base es una minoración: un valor de adquisición negativo
   está fuera de dominio y no puede devolver una reducción negativa que aumentaría la base (ADR 003
   §4.1). Las tres salidas se acotan con `Money.max of ($0, (...))`, y la base de la reducción del
   art. 8.Nueve se acota además en su propio cálculo, sumando por separado.
5. **Los plazos y la edad son hechos del llamador.** «65 o más años» del art. 8.Cinco.a) es
   `completed_age >= 65` sobre la edad cumplida (ADR 002 y ADR 003 §1.3). Los «cinco años
   siguientes al devengo» del art. 8.Cinco.d) y del art. 8.Nueve.d), el «periodo superior a los dos
   años anteriores» del art. 8.Cinco.e), el «plazo de un año» del art. 8.Nueve.c) y el «plazo,
   contenido en los estatutos sociales, que reste para el cumplimiento del compromiso» del
   art. 8.Siete no se computan aquí: el módulo recibe el hecho ya depurado (ADR 003 §4.2), igual
   que el cumplimiento del art. 8.Dos.3 —«el causahabiente no podrá hacer actos de disposición u
   operaciones societarias»—. Por eso este módulo no tiene ninguna entrada de tipo `date`.
6. **Art. 8.Nueve, párrafo quinto: la construcción queda fuera de la reducción.** «la reducción no
   se extenderá a la parte de la base liquidable que se corresponda con el valor de dicha
   construcción y del suelo sobre el que se asienta», salvo que la construcción sea «afecta a una
   explotación agraria en funcionamiento» o se incorpore a los instrumentos de gestión conjunta de
   la Ley 11/2021. `reduction_eligible_value` resta ese valor de la base de la reducción —de modo
   que esa parte permanece en la base liquidable, como ordena el texto— y se acota en `$0`: una
   construcción que valga más que las fincas deja la base de la reducción en cero, no en negativo.
7. **La autoliquidación complementaria no se modela.** El párrafo sexto del art. 8.Nueve —si el
   plazo de un año se agota sin la incorporación, el adquirente presenta autoliquidación
   complementaria «incorporando a la base liquidable el 99 % del valor de las construcciones y del
   suelo sobre el que se asientan»— es una obligación posterior al devengo que el módulo no
   liquida: el llamador la presenta.
8. **Las tres reducciones son incompatibles entre sí (art. 8.Uno).** El apartado Uno no forma parte
   del texto fijado de este ticket; cada `scope` resuelve su propio supuesto de hecho y la elección
   entre las reducciones propias de la Comunidad y las de la Ley 29/1987 es del llamador, que no
   suma unas y otras.

## Artículo 8.Dos. Normas comunes.

Dos. Normas comunes.

1\. Las reducciones contempladas en este artículo no se aplicarán de oficio, habiendo de solicitarse por el sujeto pasivo/contribuyente conforme a lo establecido en el artículo 23 de la presente ley.

2\. El porcentaje de reducción se aplicará sobre el resultado de deducir del valor del bien o derecho el importe de las cargas y gravámenes que contempla el artículo 12 de la Ley 29/1987, de 18 de diciembre, así como la parte proporcional del importe de las deudas que sean deducibles de acuerdo con el artículo 17 de la misma ley, siempre que estos últimos se hubieran tenido en cuenta en la fijación de la base imponible individual del causahabiente.

3\. El causahabiente no podrá hacer actos de disposición u operaciones societarias que, directa o indirectamente, puedan dar lugar a una aminoración sustancial del valor de adquisición.

## Artículo 8.Cinco. Reducción por la adquisición de explotaciones agrarias y fincas rústicas.

Cinco. Reducción por la adquisición de explotaciones agrarias y fincas rústicas.

En los casos de transmisiones de participaciones *inter vivos* de una explotación agraria o fincas rústicas ubicadas en Galicia o de derechos de usufructo sobre estas, se aplicará una reducción en la base imponible, para determinar la base liquidable, del 99 % del valor de adquisición, siempre y cuando concurran las siguientes condiciones:

a) Que la persona donante tenga 65 o más años o esté en situación de incapacidad permanente en grado de absoluta o gran invalidez.

b) Que a la fecha del devengo la persona donante tenga la condición de agricultora profesional y haya perdido tal condición como consecuencia de la donación.

c) Que la adquisición corresponda al cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad o afinidad, hasta el cuarto grado incluido, de la persona donante.

d) Que la persona adquirente mantenga en su patrimonio la explotación agraria o finca rústica y su condición de agricultora profesional durante los cinco años siguientes al devengo del impuesto, salvo que dentro de dicho plazo falleciera la persona adquirente o transmitiera la explotación en virtud de pacto sucesorio de conformidad con lo previsto en la Ley de derecho civil de Galicia.

e) Que la explotación agraria hubiera venido realizando, efectivamente, actividades agrarias y la persona agricultora profesional haya mantenido tal condición durante un periodo superior a los dos años anteriores al devengo del impuesto.

## Artículo 8.Siete. Reducción por la adquisición de fincas forestales integradas en una agrupación de propietarios forestales.

Siete. Reducción por la adquisición de fincas forestales que formen parte de la superficie de gestión y comercialización conjunta de producciones que realicen agrupaciones de propietarios forestales dotadas de personalidad jurídica.

Cuando en la base imponible de una adquisición lucrativa inter vivos estén incluidas parcelas forestales que formen parte de la superficie de gestión y comercialización conjunta de producciones que realicen agrupaciones de propietarios forestales dotadas de personalidad jurídica, se practicará una reducción del 99% del valor de dichas fincas siempre que se mantenga la propiedad por el plazo, contenido en los estatutos sociales, que reste para el cumplimiento del compromiso de la agrupación de permanencia obligatoria en la gestión conjunta de las parcelas.

Para la aplicación de esta reducción se deberá acompañar a la declaración del impuesto los justificantes expedidos por la consellería competente en materia de medio rural que acrediten la inclusión de dichas fincas en la agrupación de propietarios forestales.

## Artículo 8.Nueve. Reducción por adquisición de fincas rústicas.

Nueve. Reducción por adquisición de fincas rústicas.

En los casos en que en la base imponible de una adquisición lucrativa inter vivos esté incluido el valor de fincas rústicas, se practicará una reducción del 99 % del mencionado valor cuando concurran las siguientes circunstancias:

a) Que la adquisición corresponda al cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad o afinidad, hasta el cuarto grado incluido, de la persona donante.

b) Que la adquisición se formalice en escritura pública.

c) Que las fincas rústicas adquiridas no estén en situación de abandono o, si lo están, cambie esa situación en el plazo de un año desde la adquisición.

d) Que se mantengan las fincas adquiridas al margen de una situación de abandono durante, al menos, un plazo de cinco años desde su adquisición o desde el momento en que cambió dicha situación de abandono, salvo que el adquirente fallezca antes de dicho plazo.

A los efectos de esta reducción se entenderá por fincas rústicas las que se correspondan con el suelo rústico definido como tal en el artículo 31 de la Ley 2/2016, de 10 de febrero, del suelo de Galicia.

En caso de que sobre el suelo rústico exista una construcción que no esté afecta a una explotación agraria en funcionamiento, la reducción no se extenderá a la parte de la base liquidable que se corresponda con el valor de dicha construcción y del suelo sobre el que se asienta, salvo que en el plazo máximo de un año desde que tuvo lugar la adquisición de las fincas rústicas se incorporen a polígonos agroforestales, proyectos de aldeas modelo o agrupaciones de gestión conjunta previstos en la Ley 11/2021, de 14 de mayo, de recuperación de la tierra agraria de Galicia, o bien dichas fincas ya hayan estado adheridas a alguno de estos instrumentos en el momento en que tuvo lugar la adquisición lucrativa inter vivos. En ese caso, la reducción sí comprenderá el valor de las construcciones que existan sobre las fincas y del suelo sobre el que se asienten.

Una vez finalizado el plazo de un año sin que haya tenido lugar la incorporación a que se refiere el párrafo anterior, en el plazo de un mes el adquirente deberá presentar una autoliquidación complementaria, incorporando a la base liquidable el 99 % del valor de las construcciones y del suelo sobre el que se asientan e ingresando la cuantía que resulte de ella y los correspondientes intereses de demora.

Asimismo, a los efectos de calificar la situación de abandono de una finca rústica se atenderá a la definición de «tierra agroforestal en situación de abandono» prevista en el artículo 4 de la Ley 11/2021, de 14 de mayo, de recuperación de la tierra agraria de Galicia.

## El `scope` del ticket

```catala-metadata
# Art. 8, apartados Cinco, Siete y Nueve, del Decreto Legislativo 1/2011 (Galicia): las tres
# reducciones del 99 % sobre bienes inmuebles rústicos o forestales donados.
declaration scope GaliciaIsdAgrarianExploitationReduction:
  # Art. 8.Cinco: «se aplicará una reducción en la base imponible, para determinar la base
  # liquidable, del 99 % del valor de adquisición».
  input donated_agrarian_exploitation_value content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  # Art. 8.Cinco.b): el donante tiene la condición de agricultor profesional y la pierde como
  # consecuencia de la donación.
  input donor_was_professional_farmer_and_lost_condition content boolean
  # Art. 8.Cinco.c): parentesco admitido (cónyuge, descendientes o adoptados, ascendientes o
  # adoptantes y colaterales hasta el cuarto grado).
  input donee_relationship_within_allowed_degrees content boolean
  # Art. 8.Cinco.d): mantener la explotación y la condición de agricultor profesional cinco
  # años.
  input donee_keeps_exploitation_and_farmer_condition_five_years content boolean
  # Art. 8.Cinco.e): actividad agraria efectiva durante un período superior a los dos años
  # anteriores a la explotación.
  input exploitation_activity_over_two_years content boolean
  output agrarian_exploitation_reduction_applies content boolean
  output agrarian_exploitation_reduction content money

declaration scope GaliciaIsdForestLandReduction:
  # Art. 8.Siete: «se practicará una reducción del 99% del valor de dichas fincas siempre que se
  # mantenga la propiedad por el plazo, contenido en los estatutos sociales, que reste para el
  # cumplimiento del compromiso de la agrupación de permanencia obligatoria en la gestión
  # conjunta de las parcelas».
  input forest_plots_value content money
  input plots_in_forest_owners_joint_management_association content boolean
  # Art. 8.Siete, párrafo segundo: justificantes de la consellería competente en materia de
  # medio rural.
  input association_certificate_provided content boolean
  input ownership_kept_for_remaining_commitment_term content boolean
  output forest_land_reduction_applies content boolean
  output forest_land_reduction content money

declaration scope GaliciaIsdRuralLandReduction:
  # Art. 8.Nueve: «se practicará una reducción del 99 % del mencionado valor cuando concurran
  # las siguientes circunstancias».
  input rural_plots_value content money
  input donee_relationship_within_allowed_degrees content boolean
  input acquisition_formalized_in_public_deed content boolean
  input plots_not_abandoned_or_abandonment_reverted_within_one_year content boolean
  input plots_kept_out_of_abandonment_five_years content boolean
  # Art. 8.Nueve, párrafo quinto: la reducción no alcanza a la construcción no afecta a una
  # explotación agraria en funcionamiento ni al suelo sobre el que se asienta, salvo que se
  # incorporen a los instrumentos de gestión conjunta de la Ley 11/2021.
  input construction_on_rural_land_value content money
  input construction_affect_to_operating_exploitation content boolean
  input construction_incorporated_to_land_management_instruments content boolean
  internal reduction_eligible_value content money
  output rural_land_reduction_applies content boolean
  output rural_land_reduction content money
```

## Artículo 8.Cinco. Explotaciones agrarias y fincas rústicas

Las cinco condiciones del apartado —letras a) a e)— son conjuntas: la reducción se aplica solo si
concurren todas, y la letra a) admite dos vías alternativas, la edad y la incapacidad permanente
absoluta o gran invalidez. El supuesto de hecho entra en un booleano de salida
(`agrarian_exploitation_reduction_applies`) que gobierna el importe; sin él, la reducción queda en
`$0` con su `label` y su `exception` encadenada, sin condiciones negativas que silencien el
conflicto (AGENTS.md §1.2 y ADR 003 §4.3).

```catala
scope GaliciaIsdAgrarianExploitationReduction:
  # Art. 8.Cinco.a) a e): «siempre y cuando concurran las siguientes condiciones». La letra a) es
  # disyuntiva —«tenga 65 o más años o esté en situación de incapacidad permanente en grado de
  # absoluta o gran invalidez»— y las letras b) a e) son hechos del llamador, ya depurados
  # (ADR 003 §4.2: los plazos de las letras d) y e) y el parentesco de la letra c) no se
  # reconstruyen en el módulo).
  definition agrarian_exploitation_reduction_applies equals
    (donor_completed_age >= 65 or donor_permanent_absolute_or_greater_disability)
    and donor_was_professional_farmer_and_lost_condition
    and donee_relationship_within_allowed_degrees
    and donee_keeps_exploitation_and_farmer_condition_five_years
    and exploitation_activity_over_two_years

  # Art. 8.Cinco: si falta cualquiera de las condiciones del apartado no hay derecho a la
  # reducción. Es la regla de cierre de la cadena, con su `label`, y la del apartado entra como su
  # `exception`; no se silencia el concurso con una condición negativa en la regla general
  # (AGENTS.md §1.2 y ADR 003 §4.3).
  label no_right_to_agrarian_exploitation_reduction_art_8_cinco
  definition agrarian_exploitation_reduction equals $0

  # Art. 8.Cinco: «una reducción en la base imponible, para determinar la base liquidable, del
  # 99 % del valor de adquisición». Un único producto sobre el importe legal, que redondea el
  # céntimo una sola vez (ADR 003 §3.c.2 y §3.d.1), y con el suelo en `$0` porque una reducción es
  # una minoración y un valor negativo está fuera de dominio (ADR 003 §4.1).
  label agrarian_exploitation_reduction_art_8_cinco
  exception no_right_to_agrarian_exploitation_reduction_art_8_cinco
  definition agrarian_exploitation_reduction
  under condition agrarian_exploitation_reduction_applies
  consequence equals
    Money.max of ($0, (donated_agrarian_exploitation_value * 99%))
```

## Artículo 8.Siete. Fincas forestales en gestión y comercialización conjunta

Las tres condiciones son hechos del llamador: la pertenencia de las parcelas a la agrupación, el
justificante de la consellería competente en materia de medio rural y el mantenimiento de la
propiedad durante el plazo estatutario que reste del compromiso de permanencia. El artículo no fija
un plazo propio —se remite a los estatutos sociales—, de modo que tampoco aquí se computan fechas.

```catala
scope GaliciaIsdForestLandReduction:
  # Art. 8.Siete y art. 8.Siete, párrafo segundo: parcelas en la superficie de gestión y
  # comercialización conjunta de una agrupación dotada de personalidad jurídica, justificantes
  # «expedidos por la consellería competente en materia de medio rural» y mantenimiento de la
  # propiedad «por el plazo, contenido en los estatutos sociales, que reste para el cumplimiento
  # del compromiso». El plazo estatutario llega como hecho (ADR 003 §4.2).
  definition forest_land_reduction_applies equals
    plots_in_forest_owners_joint_management_association
    and association_certificate_provided
    and ownership_kept_for_remaining_commitment_term

  # Art. 8.Siete: sin los requisitos del apartado no hay reducción. Es la regla de cierre de la
  # cadena, con su `label`, y la del apartado entra como su `exception` (AGENTS.md §1.2 y ADR 003
  # §4.3).
  label no_right_to_forest_land_reduction_art_8_siete
  definition forest_land_reduction equals $0

  # Art. 8.Siete: «una reducción del 99% del valor de dichas fincas». Un único producto sobre el
  # importe legal, con un solo redondeo al céntimo (ADR 003 §3.c.2 y §3.d.1) y con el suelo en `$0`
  # para un valor negativo fuera de dominio (ADR 003 §4.1).
  label forest_land_reduction_art_8_siete
  exception no_right_to_forest_land_reduction_art_8_siete
  definition forest_land_reduction
  under condition forest_land_reduction_applies
  consequence equals
    Money.max of ($0, (forest_plots_value * 99%))
```

## Artículo 8.Nueve. Fincas rústicas

El apartado tiene dos capas. La primera son las cuatro circunstancias de las letras a) a d), que
entran en un booleano de salida. La segunda es el párrafo quinto: la reducción «no se extenderá» al
valor de la construcción no afecta a una explotación agraria en funcionamiento ni al suelo sobre el
que se asienta, salvo que se incorpore a los instrumentos de gestión conjunta de la Ley 11/2021;
la base de la reducción es, por tanto, el valor de las fincas menos esa parte, y esa parte se queda
en la base liquidable como el texto ordena.

```catala
scope GaliciaIsdRuralLandReduction:
  # Art. 8.Nueve.a) a d): «cuando concurran las siguientes circunstancias». El parentesco, la
  # escritura pública, el plazo de un año para revertir el abandono y el de cinco años de
  # mantenimiento llegan como hechos del llamador (ADR 003 §4.2): el módulo no computa fechas.
  definition rural_land_reduction_applies equals
    donee_relationship_within_allowed_degrees
    and acquisition_formalized_in_public_deed
    and plots_not_abandoned_or_abandonment_reverted_within_one_year
    and plots_kept_out_of_abandonment_five_years

  # Art. 8.Nueve, párrafo quinto: «la reducción no se extenderá a la parte de la base liquidable que
  # se corresponda con el valor de dicha construcción y del suelo sobre el que se asienta», salvo
  # que la construcción esté «afecta a una explotación agraria en funcionamiento» o se incorpore a
  # los instrumentos de gestión conjunta de la Ley 11/2021, en cuyo caso «la reducción sí comprenderá
  # el valor de las construcciones [...] y del suelo sobre el que se asienten». La base es una resta
  # de dos importes legales en `money`, exacta (ADR 003 §3.b), y se acota en `$0` por separado: una
  # construcción que valga más que las fincas no puede dejar una base de reducción negativa.
  definition reduction_eligible_value equals
    let excluded_value equals
      if construction_affect_to_operating_exploitation
         or construction_incorporated_to_land_management_instruments
      then $0
      else construction_on_rural_land_value in
    Money.max of ($0, (rural_plots_value - excluded_value))

  # Art. 8.Nueve: sin las circunstancias de las letras a) a d) no hay reducción. Es la regla de
  # cierre de la cadena, con su `label`, y la del apartado entra como su `exception` (AGENTS.md
  # §1.2 y ADR 003 §4.3).
  label no_right_to_rural_land_reduction_art_8_nueve
  definition rural_land_reduction equals $0

  # Art. 8.Nueve: «una reducción del 99 % del mencionado valor», sobre la base que deja el párrafo
  # quinto. Un único producto, que redondea el céntimo una sola vez (ADR 003 §3.c.2 y §3.d.1);
  # `reduction_eligible_value` ya está acotada en `$0`, así que el producto no puede ser negativo.
  label rural_land_reduction_art_8_nueve
  exception no_right_to_rural_land_reduction_art_8_nueve
  definition rural_land_reduction
  under condition rural_land_reduction_applies
  consequence equals
    reduction_eligible_value * 99%
```
