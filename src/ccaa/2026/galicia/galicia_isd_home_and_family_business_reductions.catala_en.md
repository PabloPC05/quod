> Module Galicia_isd_home_and_family_business_reductions

# Decreto Legislativo 1/2011 (Galicia) — Artículo 8.Tres y 8.Cuatro. Reducción del 95 % por dinero donado para la primera vivienda habitual y del 99 % por empresa familiar

Las dos reducciones gallegas de la base imponible del impuesto sobre sucesiones y donaciones que
premian una donación con destino tasado: la del art. 8.Tres, por el dinero entregado a hijos y
descendientes para adquirir su primera vivienda habitual en Galicia, con seis requisitos
acumulativos y un límite único de 60.000 euros, y la del art. 8.Cuatro, por la transmisión de una
empresa individual, un negocio profesional o participaciones en entidades, con siete condiciones y
un porcentaje del 99 % sobre el valor de adquisición. Cada `scope` publica si la reducción procede y
su importe; la incompatibilidad del art. 8.Uno, la base sobre la que se aplica el porcentaje
(art. 8.Dos.2) y el resto de reducciones del artículo son de los tickets `W5-ISD-GA-01` y
`W5-ISD-GA-03`.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`) y de
`sources/isd_29_1987/2026/BOE-A-1987-28141.md` (norma `ISD_29_1987` del `sources/MANIFEST.json`,
commit `ecc4d995586c21893790b4a1b83594d88cdb9b58`).

Decisiones de modelado que la letra de los dos apartados no cierra y que se aplican aquí:

1. **Las dos ramas de la letra a) del art. 8.Tres son hechos del llamador, no una disyuntiva que el
   módulo tenga que resolver con datos que no tiene.** «La persona donataria deberá ser menor de 35
   años o mujer víctima de violencia de género»: la edad entra ya cumplida en años
   (`donee_completed_age`), porque el cómputo del aniversario es del ticket de tipos y del ADR 002, y
   la condición de víctima entra como hecho acreditado con la Ley 11/2007 gallega, que no está fijada
   en `sources/` (ADR 003 §4.2 y ADR 012 §10). Cada rama arrastra su propio requisito —«en el primer
   caso debe tratarse de la adquisición de su primera vivienda habitual. En el segundo, no debe ser
   titular de otra vivienda»—, de modo que la condición se escribe como la disyunción de los dos
   pares y no como un requisito común a las dos.
2. **«Menor de 35 años» es `completed_age < 35` y «no debe ser titular de otra vivienda» es una
   negación del hecho que declara el llamador.** La tabla del ADR 003 §1.1 fija el operador de
   «menor de N años» y el segundo requisito se escribe como `not (donee_owns_another_home)`: no es
   una condición negativa que silencie un `Conflict`, porque no hay dos supuestos legales que
   concurran sobre la misma definición, sino un requisito del texto copiado tal cual (AGENTS.md §1.2).
3. **El límite de 60.000 euros del art. 8.Tres.b) es una exclusión y se comprueba sobre la suma.** El
   texto dice que «no habrá derecho a reducción alguna» si el importe de la donación o donaciones
   «sobrepasase esta cantidad», así que el módulo recibe las donaciones anteriores a la misma
   donataria (`previous_donations_to_same_donee_amount`), las suma a la que se liquida y compara el
   total con `<=`, que es el operador de «no podrá sobrepasar» (ADR 003 §1.1). No hay prorrateo ni
   reducción parcial: 60.000,00 euros exactos dan derecho y un céntimo más lo quita (ADR 012 §9.4).
4. **El límite de 30.000 euros del art. 8.Tres.c) se compara en `money`, sin conversión.** «no podrá
   ser superior a 30.000 euros» es `<=` (ADR 003 §1.1) sobre la magnitud que el llamador ya calcula
   —la base imponible total menos el mínimo personal y familiar del donatario en su último IRPF
   declarado, con el período que fija el propio precepto—. El módulo no reconstruye esa base: la
   recibe (ADR 003 §4.2 y ADR 012 §11.2).
5. **El plazo del art. 8.Tres.e) se computa con `Date.add_round_down` desde la primera donación y con
   la ventana «inicio excluido, final incluido».** «en los seis meses siguientes a la donación» es
   `first_donation_date < fecha <= Date.add_round_down of first_donation_date, 6 month` (ADR 003 §2.1
   y §2.2), y la suma se hace con `add_round_down` para que un 31 de agosto venza el último día del
   mes de febrero sin lanzar `ambiguous date computation`. «En caso de haber varias donaciones, el
   plazo se computará desde la fecha de la primera donación» es lo que hace que la fecha de anclaje
   del contrato sea `first_donation_date`.
6. **El último párrafo de la letra e) del art. 8.Tres se resuelve con dos hechos del llamador.** La
   reducción no alcanza a las donaciones posteriores a la compra «salvo en los supuestos de
   adquisición con precio aplazado o financiación ajena», y en ese caso el plazo de seis meses «se
   hará para cada donación»: el módulo admite la compra anterior a la donación solo cuando
   `donation_paid_pending_price_or_third_party_financing` lo acredita, y entonces el requisito del
   plazo deja de exigirse sobre la primera fecha. La existencia de la compra se lee en
   `home_acquisition_date`: si llega `Absent` no hay vivienda adquirida a la que anclar la reducción y
   el requisito no se cumple.
7. **Los siete requisitos del art. 8.Cuatro se acumulan y ninguno se prorratea.** Las letras a) a g)
   se exigen a la vez —«siempre que concurran las siguientes condiciones»—, de modo que la salida
   `family_business_reduction_applies` es la conjunción de los hechos que publica la spec congelada y
   de los dos umbrales que el texto fija en años: `donor_completed_age >= 65`, que es el operador de
   «tenga 65 años o más» (ADR 003 §1.1), y la condición alternativa de incapacidad permanente
   absoluta o gran invalidez. Los plazos de un año, dos años y cinco años, y la exención del art. 4.8
   de la Ley 19/1991, entran como hechos acreditados (ADR 003 §4.2 y ADR 012 §10): la Ley 19/1991 no
   está fijada en `sources/` y el módulo no la parafrasea.
8. **La proporción del derecho parcial a la exención del art. 8.Cuatro, párrafo cuarto, entra como
   fracción.** «En caso de que tan solo se tenga derecho parcial a la exención [...] también será de
   aplicación, en la misma proporción, esta reducción»: el grado de derecho a la exención del art. 4.8
   de la Ley 19/1991 viaja en `wealth_tax_business_exemption_fraction`, una fracción en `[0, 1]` en la
   escala de `ADR 003` §3.e.2 —`0` no tener derecho, `1` la exención plena y el valor intermedio el
   derecho parcial—, y la reducción se aplica multiplicada por esa fracción. El módulo no presume el
   porcentaje, no lo recorta con `Decimal.min`/`Decimal.max` y no lo sustituye por el 99 % entero: una
   fracción fuera de `[0, 1]` es un dato fuera de dominio del llamador y se documenta como tal
   (`ADR 003` §4.4, `ADR 038` §2).
9. **Sin derecho, importe cero: una regla base y una única excepción positiva.** Las dos reducciones
   se modelan igual que el resto de la capa autonómica: una regla general de importe `$0` con su
   `label` y la concesión como `exception` de la anterior bajo la condición positiva del supuesto de
   hecho, sin ninguna condición negativa en la regla general (AGENTS.md §1.2 y ADR 003 §4.3). El
   supuesto de hecho del art. 8.Cuatro incluye `wealth_tax_business_exemption_fraction > 0`: cualquier
   grado de derecho a la exención —pleno o parcial— abre la reducción, como manda el párrafo cuarto.
10. **Un solo redondeo por importe legal (ADR 003 §3.d y ADR 012 §11.1).** La reducción del art. 8.Tres
    es un producto único sobre `money` —el 95 % del dinero donado— y la del 8.Cuatro es una magnitud
    compuesta de dos factores —el 99 % del valor de adquisición y la fracción de exención—, que se
    arrastra en `decimal` y se convierte a `money` una sola vez: `$1.00 * (99% * fracción * valor)`. Las
    dos se acotan en `$0` con `Money.max` porque una reducción es una minoración y nunca negativa
    (ADR 003 §4.1 y ADR 012 §11.3).

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave5_backlog/isd_donaciones.json`,
huella `baf304699258c1ea2eb3ccd6aa4bac5dac17ab76861a18036d98f2bc6761a56b`). No se modifica sin pasar
por el Planner.

```catala-metadata
# Art. 8, apartados Tres y Cuatro, del Decreto Legislativo 1/2011 (Galicia): reducción del 95 %
# por dinero donado para la primera vivienda habitual y del 99 % por empresa familiar.
declaration scope GaliciaIsdFirstHomeDonationReduction:
  # Art. 8.Tres: «En las donaciones a hijos y descendientes de dinero destinado a la adquisición
  # de su vivienda habitual se aplicará una reducción del 95% de la base imponible del impuesto,
  # siempre que se cumplan los siguientes requisitos».
  input donation_amount content money
  # Art. 8.Tres.b): «El importe de la donación no podrá sobrepasar los 60.000 euros. Este límite
  # es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones
  # sucesivas [...] En caso de que el importe de la donación o donaciones [...] sobrepasase esta
  # cantidad, no habrá derecho a reducción alguna».
  input previous_donations_to_same_donee_amount content money
  # Art. 8.Tres.a): «La persona donataria deberá ser menor de 35 años o mujer víctima de
  # violencia de género. En el primer caso debe tratarse de la adquisición de su primera
  # vivienda habitual. En el segundo, no debe ser titular de otra vivienda».
  input donee_completed_age content integer
  input donee_is_gender_violence_victim content boolean
  input home_is_donee_first_habitational_home content boolean
  input donee_owns_another_home content boolean
  # Art. 8.Tres.c): «La suma de la base imponible total menos el mínimo personal y familiar a
  # efectos del IRPF del donatario [...] no podrá ser superior a 30.000 euros».
  input donee_income_tax_base_minus_allowance content money
  # Art. 8.Tres.d): escritura pública con la voluntad de destinar el dinero y declaración
  # simultánea a la donación.
  input donation_formalized_in_public_deed content boolean
  input purpose_declaration_simultaneous_with_donation content boolean
  # Art. 8.Tres.e): «deberá adquirir una vivienda ubicada en Galicia en los seis meses
  # siguientes a la donación. En caso de haber varias donaciones, el plazo se computará desde
  # la fecha de la primera donación». El plazo se modela con `Date.add_round_down` (ADR 003
  # §2.1 y §2.2).
  input first_donation_date content date
  input home_acquisition_date content optional of date
  input home_located_in_galicia content boolean
  input donation_paid_pending_price_or_third_party_financing content boolean
  internal qualifying_donee content boolean
  internal donations_within_limit content boolean
  internal donee_income_within_limit content boolean
  internal acquisition_deadline content date
  internal home_acquired_within_deadline content boolean
  output first_home_donation_reduction_applies content boolean
  output first_home_donation_reduction content money

declaration scope GaliciaIsdFamilyBusinessReduction:
  # Art. 8.Cuatro: «se aplicará una reducción en la base imponible, para determinar la base
  # liquidable, del 99 % del valor de adquisición».
  input donated_business_acquisition_value content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  # Art. 8.Cuatro.b): dejar de ejercer y percibir remuneraciones «en el plazo de un año desde el
  # momento de la transmisión».
  input donor_ceased_director_functions_within_one_year content boolean
  # Art. 8.Cuatro.c): centro principal de gestión o domicilio fiscal en Galicia, mantenido
  # durante los cinco años siguientes al devengo.
  input management_centre_or_tax_domicile_in_galicia content boolean
  input management_centre_kept_five_years content boolean
  # Art. 8.Cuatro.d): «a la empresa individual, al negocio profesional o a las participaciones les
  # sea aplicable la exención regulada en el número 8 del artículo 4 de la Ley 19/1991». Su
  # párrafo cuarto añade: «En caso de que tan solo se tenga derecho parcial a la exención [...]
  # también será de aplicación, en la misma proporción, esta reducción». El grado de derecho a la
  # exención entra como fracción en [0, 1] (ADR 003 §3.e.2): 0 es no tener derecho alguno, 1 la
  # exención plena y el valor intermedio el derecho parcial, que reduce el 99 % «en la misma
  # proporción». El módulo no presume la fracción ni la acota, y publica el producto tal cual:
  # fuera de [0, 1] el dato es del llamador y se documenta como tal, sin recortarlo (ADR 003
  # §4.4, ADR 038 §2).
  input wealth_tax_business_exemption_fraction content decimal
  # Art. 8.Cuatro.e) y f): parentesco admitido y mantenimiento de lo adquirido cinco años.
  input donee_relationship_within_allowed_degrees content boolean
  input donee_keeps_assets_and_exemption_five_years content boolean
  # Art. 8.Cuatro.g): actividad ejercida durante un período superior a los dos años anteriores.
  input business_activity_period_over_two_years content boolean
  output family_business_reduction_applies content boolean
  output family_business_reduction content money
```

## Artículo 8.Tres. Reducción por la adquisición de dinero destinado a la adquisición de una vivienda habitual en Galicia

Tres. Reducción por la adquisición de dinero destinado a la adquisición de una vivienda habitual en Galicia.

En las donaciones a hijos y descendientes de dinero destinado a la adquisición de su vivienda habitual se aplicará una reducción del 95% de la base imponible del impuesto, siempre que se cumplan los siguientes requisitos:

a) La persona donataria deberá ser menor de 35 años o mujer víctima de violencia de género. En el primer caso debe tratarse de la adquisición de su primera vivienda habitual. En el segundo, no debe ser titular de otra vivienda.

b) El importe de la donación no podrá sobrepasar los 60.000 euros. Este límite es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones sucesivas, siempre que se otorgasen a favor de la misma persona donataria, provengan de uno o de distintos ascendientes. En caso de que el importe de la donación o donaciones a que se refiere este artículo sobrepasase esta cantidad, no habrá derecho a reducción alguna.

c) La suma de la base imponible total menos el mínimo personal y familiar a efectos del IRPF del donatario, correspondiente al último periodo impositivo, cuyo plazo reglamentario de declaración estuviese concluido a la fecha del devengo de la primera donación, no podrá ser superior a 30.000 euros.

d) La donación ha de formalizarse en escritura pública en la que se exprese la voluntad de que el dinero donado se destine a la adquisición de la vivienda habitual de la persona donataria. En caso de los menores de 35 años habrá de constar también que se trata de su primera vivienda habitual. Esta declaración de voluntad habrá de ser simultánea a la donación.

e) La persona donataria deberá adquirir una vivienda ubicada en Galicia en los seis meses siguientes a la donación. En caso de haber varias donaciones, el plazo se computará desde la fecha de la primera donación. La reducción no se aplicará a donaciones de dinero posteriores a la compra de la vivienda, salvo en los supuestos de adquisición con precio aplazado o financiación ajena, siempre que se acreditase que el importe del dinero donado se destina al pago del precio pendiente o a la cancelación total o parcial del crédito, con el plazo, límites y requisitos establecidos en los apartados anteriores, salvo en la forma de computar el plazo de seis meses, que se hará para cada donación.

f) La acreditación de la situación de violencia de género se hará según lo dispuesto en la Ley 11/2007, de 27 de julio, gallega para la prevención y el tratamiento integral de la violencia de género.

El 95 % del dinero donado cuando concurren las dos ramas de la letra a), el límite único de la letra
b), el de la letra c), la escritura y su declaración simultánea de la letra d), y la compra dentro
del plazo de la letra e) (notas 1 a 6 y 9 a 10).

```catala
scope GaliciaIsdFirstHomeDonationReduction:
  # Art. 8.Tres.a): «deberá ser menor de 35 años o mujer víctima de violencia de género. En el
  # primer caso debe tratarse de la adquisición de su primera vivienda habitual. En el segundo, no
  # debe ser titular de otra vivienda». «Menor de 35 años» es `completed_age < 35` (ADR 002 y
  # ADR 003 §1.1) y cada rama arrastra su propio requisito (nota 1). El «no debe ser titular»
  # niega el hecho que declara el llamador, no un supuesto legal concurrente (nota 2).
  definition qualifying_donee equals
    (donee_completed_age < 35 and home_is_donee_first_habitational_home)
    or (donee_is_gender_violence_victim and not (donee_owns_another_home))

  # Art. 8.Tres.b): «El importe de la donación no podrá sobrepasar los 60.000 euros. Este límite es
  # único y se aplica tanto en el caso de una sola donación como en el caso de donaciones sucesivas
  # [...] En caso de que el importe [...] sobrepasase esta cantidad, no habrá derecho a reducción
  # alguna». «No podrá sobrepasar» es `<=` (ADR 003 §1.1) sobre la suma de las donaciones a la misma
  # donataria y no se prorratea (nota 3).
  definition donations_within_limit equals
    (donation_amount + previous_donations_to_same_donee_amount) <= $60,000.00

  # Art. 8.Tres.c): «no podrá ser superior a 30.000 euros» es `<=` (ADR 003 §1.1) sobre la base del
  # IRPF del donatario que calcula el llamador (nota 4).
  definition donee_income_within_limit equals
    donee_income_tax_base_minus_allowance <= $30,000.00

  # Art. 8.Tres.e): «en los seis meses siguientes a la donación. En caso de haber varias donaciones,
  # el plazo se computará desde la fecha de la primera donación». La suma se hace con
  # `Date.add_round_down` para que el vencimiento de un 31 de agosto caiga el último día de febrero
  # (ADR 003 §2.1 y §2.2, nota 5).
  definition acquisition_deadline equals
    Date.add_round_down of first_donation_date, 6 month

  # Art. 8.Tres.e): la ventana es «inicio excluido, final incluido» (ADR 003 §2.1). El último
  # párrafo admite la donación posterior a la compra solo «en los supuestos de adquisición con
  # precio aplazado o financiación ajena»; sin fecha de adquisición no hay vivienda a la que anclar
  # la reducción (nota 6).
  definition home_acquired_within_deadline equals
    match home_acquisition_date with pattern
    -- Absent: false
    -- Present content acquisition_date:
        (acquisition_date > first_donation_date and acquisition_date <= acquisition_deadline)
        or (acquisition_date <= first_donation_date
            and donation_paid_pending_price_or_third_party_financing)

  # Art. 8.Tres: la reducción exige que se cumplan todos los requisitos de las letras a) a e) a la
  # vez —«siempre que se cumplan los siguientes requisitos»—, sin prelación entre ellos.
  definition first_home_donation_reduction_applies equals
    qualifying_donee
    and donations_within_limit
    and donee_income_within_limit
    and donation_formalized_in_public_deed
    and purpose_declaration_simultaneous_with_donation
    and home_located_in_galicia
    and home_acquired_within_deadline

  # Art. 8.Tres: sin los requisitos de las letras a) a e) no hay reducción (nota 9).
  label no_right_to_first_home_donation_reduction_art_8_tres
  definition first_home_donation_reduction equals $0

  # Art. 8.Tres: «una reducción del 95% de la base imponible del impuesto» sobre el dinero donado.
  # Un solo producto sobre `money` redondea una vez al céntimo (ADR 003 §3.d y ADR 012 §11.1) y la
  # reducción nunca es negativa (ADR 003 §4.1, nota 10).
  label first_home_donation_reduction_art_8_tres
  exception no_right_to_first_home_donation_reduction_art_8_tres
  definition first_home_donation_reduction
  under condition first_home_donation_reduction_applies
  consequence equals
    Money.max of $0, (donation_amount * 95%)
```

## Artículo 8.Cuatro. Reducción por la adquisición de bienes y derechos afectos a una actividad económica y de participaciones en entidades

Cuatro. Reducción por la adquisición de bienes y derechos afectos a una actividad económica y de participaciones en entidades.

En los casos de transmisión de participaciones inter vivos de una empresa individual o de un negocio profesional o de participaciones en entidades, se aplicará una reducción en la base imponible, para determinar la base liquidable, del 99 % del valor de adquisición, siempre que concurran las siguientes condiciones:

a) Que la persona donante tenga 65 años o más o se encuentre en situación de incapacidad permanente en grado de absoluta o grande invalidez.

b) Que, si la persona donante viene ejerciendo funciones de dirección, deje de ejercer y percibir remuneraciones por el ejercicio de dichas funciones en el plazo de un año desde el momento de la transmisión.

A estos efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al consejo de administración de la sociedad.

c) Que el centro principal de gestión de la empresa o del negocio profesional, o el domicilio fiscal de la entidad, se encuentre situado en Galicia y que se mantenga durante los cinco años siguientes a la fecha del devengo del impuesto.

d) Que, en la fecha del devengo del impuesto, a la empresa individual, al negocio profesional o a las participaciones les sea aplicable la exención regulada en el número 8 del artículo 4 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio. A estos efectos, la participación del sujeto pasivo en el capital de la entidad debe ser:

d.1) Con carácter general, del 50 % como mínimo, ya sea de forma individual o conjuntamente con su cónyuge, ascendientes, descendientes o colaterales de hasta el sexto grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción.

d.2) Del 5 % computado de forma individual, o del 20 % conjuntamente con su cónyuge, ascendientes, descendientes o colaterales de hasta el sexto grado, ya tenga su origen el parentesco en la consanguinidad, en la afinidad o en la adopción, cuando se trate de participaciones en entidades que tengan la consideración de empresas de reducida dimensión de acuerdo con lo dispuesto en el artículo 101 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

En caso de que tan solo se tenga derecho parcial a la exención regulada en el número 8 del artículo 4 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, también será de aplicación, en la misma proporción, esta reducción. No obstante, también será aplicable la reducción a la tesorería, los activos representativos de la participación en fondos propios de una entidad y de la cesión de capitales a terceros cuyo precio de adquisición no supere el importe de los beneficios no distribuidos obtenidos por la entidad, siempre que dichos beneficios provengan de la realización de actividades económicas, con el límite del importe de los beneficios obtenidos tanto en el propio ejercicio como en los diez ejercicios anteriores. A estos efectos, se asimilan a los beneficios procedentes de actividades económicas los dividendos que procedan de los valores de entidades participadas cuando los ingresos obtenidos por estas procedan, al menos en el 90 %, de la realización de actividades económicas.

e) Que la adquisición corresponda al cónyuge, descendientes o adoptados y colaterales, por consanguinidad hasta el tercer grado inclusive, de la persona donante.

f) Que la persona adquirente mantenga lo adquirido y cumpla los requisitos de la exención del impuesto sobre el patrimonio durante los cinco años siguientes al devengo del impuesto de acuerdo con lo establecido en los apartados anteriores de este artículo, salvo que dentro de dicho plazo fallezca la persona adquirente o transmita la adquisición en virtud de pacto sucesorio conforme a lo previsto en la Ley de derecho civil de Galicia. En el supuesto de que la persona donante no dejase de ejercer y percibir remuneraciones por el ejercicio de las funciones de dirección en el plazo del año a que se refiere la letra b) no será tenida en cuenta para determinar el grupo de parentesco a los efectos del cumplimiento en la persona adquirente de los requisitos de ejercicio de funciones directivas y remuneraciones por dicho ejercicio.

g) Que la empresa individual o la entidad viniera ejerciendo efectivamente las actividades de su objeto social durante un período superior a los dos años anteriores al devengo del impuesto.

El 99 % del valor de adquisición cuando concurren las siete condiciones de las letras a) a g) a la vez
(notas 7 a 10).

```catala
scope GaliciaIsdFamilyBusinessReduction:
  # Art. 8.Cuatro: «siempre que concurran las siguientes condiciones», todas a la vez y sin
  # prorrateo. La letra a) exige «65 años o más» —`>= 65`, ADR 003 §1.1— o la incapacidad
  # permanente absoluta o de gran invalidez; las letras b) a g) son hechos acreditados del
  # llamador, porque los plazos de uno, dos y cinco años y la exención del art. 4.8 de la Ley
  # 19/1991 no son magnitudes que este módulo reconstruya (nota 7).
  definition family_business_reduction_applies equals
    (donor_completed_age >= 65 or donor_permanent_absolute_or_greater_disability)
    and donor_ceased_director_functions_within_one_year
    and management_centre_or_tax_domicile_in_galicia
    and management_centre_kept_five_years
    # Art. 8.Cuatro.d) con su párrafo cuarto: cualquier grado de derecho a la exención del art. 4.8
    # de la Ley 19/1991 abre la reducción, y el grado parcial la reduce «en la misma proporción»
    # (nota 8). Una fracción negativa es un dato fuera de dominio del llamador y no se corrige.
    and wealth_tax_business_exemption_fraction > 0.0
    and donee_relationship_within_allowed_degrees
    and donee_keeps_assets_and_exemption_five_years
    and business_activity_period_over_two_years

  # Art. 8.Cuatro: sin las siete condiciones no hay reducción (nota 9).
  label no_right_to_family_business_reduction_art_8_cuatro
  definition family_business_reduction equals $0

  # Art. 8.Cuatro: «una reducción en la base imponible, para determinar la base liquidable, del
  # 99 % del valor de adquisición», y su párrafo cuarto, «en la misma proporción», cuando el derecho
  # a la exención es parcial. La magnitud es compuesta —99 % por fracción de exención por valor—, así
  # que se arrastra en `decimal` y se convierte a `money` una sola vez con `$1.00 * (...)` (ADR 003
  # §3.c.2 y §3.d, ADR 012 §11.1). La reducción nunca es negativa (ADR 003 §4.1, nota 10), pero la
  # fracción no se acota: fuera de `[0, 1]` es un dato fuera de dominio del llamador (nota 8).
  label family_business_reduction_art_8_cuatro
  exception no_right_to_family_business_reduction_art_8_cuatro
  definition family_business_reduction
  under condition family_business_reduction_applies
  consequence equals
    Money.max of $0,
      ($1.00
        * (99% * wealth_tax_business_exemption_fraction
          * (decimal of donated_business_acquisition_value)))
```

## La base sobre la que se aplican los dos porcentajes

Los dos apartados reducen «la base imponible» y el art. 8.Dos.2 de la misma ley gallega la fija como
el valor del bien o derecho minorado en las cargas del art. 12 y en la parte proporcional de las
deudas del art. 17 de la Ley 29/1987. Ese cálculo es del ticket `W5-ISD-GA-01` y el módulo recibe su
resultado ya determinado: el importe que acompaña a cada donación y el valor de adquisición de lo
donado. Los tres preceptos estatales se transcriben aquí porque son la base legal del importe sobre
el que se aplican los dos porcentajes.

b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.

###### Artículo 16. Cargas deducibles.

En las donaciones y demás transmisiones lucrativas "inter vivos" equiparables, del valor de los bienes y derechos adquiridos se deducirán las cargas que reúnan los requisitos establecidos en el artículo 12 de esta Ley.

###### Artículo 17. Deudas deducibles.

Del valor de los bienes donados o adquiridos por otro título lucrativo «inter vivos» equiparable, sólo serán deducibles las deudas que estuviesen garantizadas con derechos reales que recaigan sobre los mismos bienes transmitidos, en el caso de que el adquirente haya asumido fehacientemente la obligación de pagar la deuda garantizada.

Si no asumiese fehacientemente esta obligación no será deducible el importe de la deuda, sin perjuicio del derecho del adquirente a la devolución de la porción de la cuota tributaria correspondiente a dicho importe, si acreditase fehacientemente el pago de la deuda por su cuenta dentro del plazo de prescripción del impuesto. Reglamentariamente se regulará la forma de practicar la devolución.
