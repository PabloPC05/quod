> Module Galicia_isd_new_business_and_fire_reductions

# W5-ISD-GA-04 — Reducción gallega del 95 % con límite por creación de empresa y del 100 % por los incendios forestales de 2025

Implementa los apartados Ocho y Diez del art. 8 del texto refundido de las disposiciones legales de la
Comunidad Autónoma de Galicia en materia de tributos cedidos por el Estado (Decreto Legislativo 1/2011),
con la `catala-metadata` congelada por el Planner (`docs/wave5_backlog/isd_donaciones.json`, ticket
`W5-ISD-GA-04`, huella `3ea161ace76ae3d8ae296fef0cc80c3ca4cda0b115d2d748a04b0722292d72a5`), que se
reproduce completa y sin cambios en la sección «El `scope` del ticket».

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`), líneas
1040-1066 (apartado Ocho) y 1088-1110 (apartado Diez), y de
`sources/isd_29_1987/2026/BOE-A-1987-28141.md` (norma `ISD_29_1987`, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`), líneas 366-378 (art. 20.6 estatal, del que el apartado
Ocho es mejora autonómica, ADR 012 §9.1 y §6).

## Decisiones de modelado

1. **El límite del apartado Ocho grava la reducción, no la base.** El párrafo primero encabeza «una
   reducción del 95 % de la base imponible [...] con un límite de 118.750 euros», de modo que el tope
   recae sobre la cuantía de la reducción y no sobre el valor donado; con discapacidad igual o superior
   al 33 % el tope es de 237.500 euros. `statutory_limit` es un importe legal alternativo que se elige
   con el hecho de la discapacidad y que no se prorratea (ADR 012 §11).
2. **El límite es único y acumulado por donataria.** El párrafo segundo lo aplica «tanto en el caso de
   una sola donación como en el caso de donaciones sucesivas, siempre que se otorguen a favor de la
   misma persona». `previous_donations_to_same_donee_amount` llega ya sumado por el llamador y su 95 %
   consume el límite; si lo agota, esta donación no genera reducción y `new_business_reduction_applies`
   es falso. El exceso sobre el límite no prorratea la reducción: se acota con `Money.min` y el resto
   simplemente no se reduce (ADR 012 §11.1 y §11.3).
3. **Un solo producto al 95 % por importe legal.** La reducción de esta donación y la de las anteriores
   son dos productos independientes, cada uno con su único redondeo al céntimo; la resta del límite y la
   comparación se hacen ya en `money`, que es exacto en céntimos, y la cuantía se acota en `$0` con
   `Money.max` (ADR 003 §3.d y §4.1; ADR 012 §11.1 y §11.2). La cadena no encadena dos productos ni
   divisiones sobre `money`.
4. **Los dos umbrales del apartado 2.a) son comparaciones en `money` con el lado cerrado.** «no podrá ser
   superior a 30.000 euros» y «no podrá superar el importe de 250.000 euros» son `<=`, de modo que el
   importe exacto del umbral sigue cumpliendo el requisito (ADR 003 §1.1 y §1.2; ADR 012 §11.2).
5. **Los requisitos de las letras b) a f) del apartado 2 son hechos acreditados del llamador.** La
   escritura pública con la voluntad del destino, el plazo de seis meses, la ubicación y el mantenimiento
   del centro de gestión o domicilio fiscal durante cuatro años, el contrato laboral a jornada completa y
   el mantenimiento de la actividad y del nivel de inversión son acreditaciones documentales que el
   módulo recibe ya calificadas (ADR 003 §4.2). El cómputo del plazo de seis meses queda como duda abierta
   del ticket: el texto no fija el día inicial y, con varias donaciones, manda contar desde la primera.
6. **La ventana del apartado Diez se modela con dos comparaciones de fecha, no con un booleano.** «entre
   el 28 de julio de 2025 y el 30 de junio de 2026, ambos inclusive» son los dos extremos cerrados de
   `donation_within_eligibility_dates` sobre la fecha de la donación (ADR 003 §1.2). Es la única
   reducción del capítulo gallego con un intervalo temporal explícito y por eso el Planner la congeló
   como fecha en la interfaz.
7. **La reducción del apartado Diez es el mínimo de tres importes legales.** El 100 % hace que la
   reducción sea el importe donado, sin producto: se compara con el daño no cubierto —«la diferencia
   entre el daño sufrido y las cantidades recibidas por ayudas o coberturas de seguro», letra c)— y con
   lo que reste del tope de 250.000 euros por contribuyente —letra a), acumulado sobre «una o varias
   donaciones, de uno o varios donadores»—. El texto no autoriza prorrateo: tres `Money.min` y el suelo
   en `$0` (ADR 003 §3.b, §4.1).
8. **El daño no cubierto y el margen del tope nunca son negativos.** Si las ayudas y los seguros superan
   el daño, la letra c) no deja cantidad que reducir, y si las reducciones previas ya consumieron los
   250.000 euros no queda margen; los dos importes se acotan en `$0` con `Money.max` antes de compararse
   (ADR 003 §4.1).
9. **El umbral de 4.000 euros de la letra f) es una frontera de forma, no de cálculo.** La letra f) exige
   documento público por encima de ese valor y admite formalizarlo dentro del plazo de autoliquidación; la
   forma del documento no es un importe que el módulo pueda componer, así que entra como hecho del
   llamador (`acquisition_formalized_in_public_deed`) y el umbral se deja fijado en los tests para que el
   contrato de la entrada conserve su cita.
10. **Las letras d), e) y h) del apartado Diez no cambian la cuantía.** La baja definitiva del vehículo en
    el Registro General de Vehículos, los medios de entrega del dinero y la documentación acreditativa son
    requisitos de acreditación que no alteran el importe de la reducción; el módulo no los modela y la
    duda queda anotada (ADR 003 §4.2).
11. **La incompatibilidad del art. 8.Uno la resuelve el llamador.** El art. 8.Uno declara incompatibles
    entre sí las reducciones del artículo y con las estatales establecidas en consideración a la naturaleza
    del bien; cada `scope` publica la suya y la elección es del contribuyente, sin que el módulo sume ni
    reste reducciones (ADR 012 §9.3).
12. **Suelo en `$0` y ningún divisor.** Las dos reducciones son minoraciones de la base y nunca negativas,
    así que se acotan en `$0`; el módulo no divide ni prorratea, de modo que la clase de entrada
    `zero_divisor` no se ejercita (ADR 003 §4.1).

## Art. 8, apartado Ocho. Reducción por la adquisición de bienes destinados a la creación de una empresa o negocio profesional

Ocho. Reducción por la adquisición de bienes destinados a la creación de una empresa o negocio profesional.

1\. En las donaciones a hijos e hijas y descendientes de cualquier tipo de bien, destinado a la constitución o adquisición de una empresa o negocio profesional, se establece una reducción del 95 % de la base imponible del impuesto sobre sucesiones y donaciones, con un límite de 118.750 euros. En caso de que la persona que recibe la donación acredite un grado de discapacidad igual o superior al 33 %, el límite será de 237.500 euros.

Este límite es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones sucesivas, siempre que se otorguen a favor de la misma persona, provengan de uno o de distintos ascendientes.

Por constitución de una empresa o negocio profesional se entenderá el inicio del ejercicio de una actividad económica por una persona física o por medio de una de las entidades a que se refiere el artículo 35.4 de la Ley 58/2003, general tributaria, o la constitución de cualquier forma de sociedad que tenga por objeto la realización de una actividad económica, siempre que el número de socios y socias o partícipes no sea superior a cinco, salvo en el caso de sociedades laborales y sociedades cooperativas.

A efectos de la aplicación de la reducción, se entenderá producida la constitución cuando se cause alta por primera vez en el censo de empresarios/as, profesionales y retenedores/as como consecuencia de lo establecido en el artículo 3.2.a) del Real decreto 1065/2007, de 27 de julio, por el que se aprueba el Reglamento general de las actuaciones y de los procedimientos de gestión e inspección tributaria. En el caso de personas jurídicas societarias o entidades a que se refiere el artículo 35.4 de la Ley 58/2003, general tributaria, los socios y socias o partícipes deben ser personas físicas que no estén o estén con anterioridad de alta en el citado censo.

Por adquisición de una empresa o negocio profesional se entenderá la adquisición del pleno dominio de un conjunto patrimonial de bienes y derechos afectos al ejercicio de una actividad económica o la adquisición del pleno dominio de acciones o participaciones que permitan el control de una sociedad, sin que pueda considerarse como tal la adquisición de elementos aislados.

Para determinar si existe actividad económica y si un elemento patrimonial está afecto a una actividad económica, habrá que estar a lo dispuesto en el impuesto sobre la renta de las personas físicas, sin que la reducción sea de aplicación en ningún caso a la actividad de arrendamiento de inmuebles ni cuando la actividad principal sea la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto en el artículo 4.8.º Dos.a) de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

2\. Para la aplicación de la reducción han de cumplirse los siguientes requisitos:

a) La suma de la base imponible total menos el mínimo personal y familiar a efectos del impuesto sobre la renta de las personas físicas de la persona que recibe la donación, correspondiente al último periodo impositivo, cuyo plazo reglamentario de declaración estuviese concluido en la fecha del devengo de la primera donación, no podrá ser superior a 30.000 euros. En la misma fecha, y conforme a las reglas de valoración establecidas en el impuesto sobre el patrimonio, el patrimonio neto de este no podrá superar el importe de 250.000 euros, excluida su vivienda habitual.

b) La aceptación de la transmisión ha de formalizarse en escritura pública, en la que se exprese la voluntad de que, si es dinero, se destine a la constitución o adquisición de una empresa o negocio profesional, y si es un bien de otra naturaleza, se afecte a esa actividad. No podrá aplicarse la reducción si esta declaración no consta en el documento público, ni tampoco en el caso de que se hagan rectificaciones del documento a fin de subsanar su omisión, salvo que se hagan dentro del periodo voluntario de autoliquidación del impuesto.

c) La constitución o adquisición de la empresa o del negocio profesional debe producirse en el plazo de seis meses, a contar desde la fecha de formalización de la donación. En caso de haber varias donaciones, el plazo se computará desde la fecha de la primera donación. La reducción no se aplicará a las donaciones de dinero posteriores a la constitución o adquisición de la empresa o del negocio profesional, salvo en los supuestos de pago aplazado o financiación ajena para la constitución o adquisición de la empresa o del negocio profesional que tuviese lugar en los cuarenta y dos meses anteriores a la donación, siempre que se hubiese acreditado que en el plazo de seis meses el importe del dinero se destinó al pago del precio pendiente o a la cancelación total o parcial del crédito. En caso de que se tratara de bienes distintos de dinero, la afectación de dicho bien a la actividad debe producirse en el plazo de seis meses, a contar desde la constitución o adquisición de la empresa o del negocio profesional, y deberá mantenerse por un plazo de cuatro años desde la afectación. No se entenderá que se incumple este requisito si el bien se cambia por otro de igual o superior valor.

d) El centro principal de gestión de la empresa o del negocio profesional, o el domicilio fiscal de la entidad, debe encontrarse ubicado en Galicia y mantenerse durante los cuatro años siguientes a la fecha del devengo del impuesto.

e) En este periodo de cuatro años se deberán formalizar y mantener un contrato laboral y a jornada completa, con una duración mínima de un año y con alta en el régimen general de la Seguridad Social, con personas con residencia habitual en Galicia distintas del/la contribuyente que aplique la reducción y de los socios y socias o partícipes de la empresa o del negocio profesional, salvo en el caso de sociedades laborales o sociedades cooperativas.

f) Durante el mismo plazo deberán mantenerse la actividad económica y el nivel de inversión que se tome como base de la reducción.

## Art. 8, apartado Diez. Reducción por los incendios forestales de 2025

Diez. Reducción por la adquisición de bienes y derechos destinados a reparar o reponer los dañados por los incendios forestales acaecidos en Galicia en 2025.

Se establece una reducción del 100 % para las donaciones y demás negocios jurídicos a título gratuito *inter vivos,* de bienes y derechos destinados a reparar o reponer bienes dañados directamente por los incendios forestales que provocaron la activación del Peifoga en situación 2, de acuerdo con los datos facilitados por la Axega, acaecidos en Galicia en 2025.

La reducción se aplicará a las donaciones o negocios jurídicos a título gratuito *inter vivos* realizados entre el 28 de julio de 2025 y el 30 de junio de 2026, ambos inclusive, que cumplan los siguientes requisitos:

a) La base máxima de la reducción para el contribuyente, haya habido una o varias donaciones, de uno o varios donadores, no podrá exceder los 250.000 euros.

b) El patrimonio previo del contribuyente no podrá exceder los 402.678,11 euros, computado conforme a lo establecido en la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

c) En ningún caso la cantidad objeto de reducción para cada bien podrá ser superior a la diferencia entre el daño sufrido y las cantidades recibidas por ayudas o coberturas de seguro.

d) En caso de que el destino de los bienes recibidos sea la reposición o la sustitución de un vehículo será imprescindible que este último haya sido dado de baja definitiva en el Registro General de Vehículos.

e) La entrega de los importes en dinero habrá de realizarse mediante transferencia bancaria, cheque nominativo, ingreso en cuentas en entidades de crédito o a través de plataformas de servicios de pagos electrónicos instantáneos autorizadas en España.

f) La adquisición deberá efectuarse en documento público o formalizarse de este modo dentro del plazo de presentación de la autoliquidación del impuesto, en aquellos supuestos en los que el valor de lo donado, en la misma o en distintas entregas entre la misma persona donadora y la persona donataria, exceda los 4.000 euros. Si en el momento de la entrada en vigor de esta ley el plazo de presentación ya estuviese iniciado, el plazo para la formalización del documento público se extenderá hasta el 31 de enero de 2026. En ese documento deberá constar expresamente que los bienes adquiridos se van a destinar, por parte de la persona donataria, exclusivamente, para las finalidades previstas en este apartado diez.

g) En el plazo máximo de doce meses desde la adquisición, los bienes o derechos recibidos se deberán destinar a reparar o reponer bienes de los que sea titular la persona donataria que hayan sido dañados de forma directa y determinante por los incendios forestales que provocaron la activación del Peifoga en situación 2, de acuerdo con los datos facilitados por la Axega, acaecidos en Galicia en 2025.

h) El contribuyente mantendrá a disposición de la Administración la documentación acreditativa del bien afectado por los incendios, de las cantidades obtenidas por ayudas e indemnización de los seguros y de las percibidas por donación o cualquier otro negocio jurídico *inter vivos,* de la reparación efectuada o, en su caso, del bien sustituto.

En caso de que el contribuyente tenga derecho a la aplicación de la reducción y ya hubiese abonado la cuota tributaria en el momento de la entrada en vigor de la ley, podrá pedir la devolución de las cantidades ingresadas, una vez formalizada la adquisición en documento público, si fuese necesario con arreglo a lo dispuesto en la letra f).

## Art. 20.6 del ISD. La reducción estatal de la que el apartado Ocho es mejora autonómica

6\. En los casos de transmisión de participaciones "ínter vivos", en favor del cónyuge, descendientes o adoptados, de una empresa individual, un negocio profesional o de participaciones en entidades del donante a los que sea de aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se aplicará una reducción en la base imponible para determinar la liquidable del 95 por 100 del valor de adquisición, siempre que concurran las condiciones siguientes:

a) Que el donante tuviese sesenta y cinco o más años o se encontrase en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante viniere ejerciendo funciones de dirección, dejara de ejercer y de percibir remuneraciones por el ejercicio de dichas funciones desde el momento de la transmisión.

A estos efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al Consejo de Administración de la sociedad.

c) En cuanto al donatario, deberá mantener lo adquirido y tener derecho a la exención en el Impuesto sobre el Patrimonio durante los diez años siguientes a la fecha de la escritura pública de donación, salvo que falleciera dentro de este plazo.

Asimismo, el donatario no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición. Dicha obligación también resultará de aplicación en los casos de adquisiciones "mortis causa" a que se refiere la letra c) del apartado 2 de este artículo.

En el caso de no cumplirse los requisitos a que se refiere el presente apartado, deberá pagarse la parte del impuesto que se hubiere dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner, completa y sin cambios:

```catala-metadata
# Art. 8, apartados Ocho y Diez, del Decreto Legislativo 1/2011 (Galicia): reducción del 95 %
# con límite por la creación de empresa y reducción del 100 % por los incendios forestales de
# 2025 (apartado añadido por el art. 4 de la Ley 5/2025, con efectos desde el 28 de julio de
# 2025).
declaration scope GaliciaIsdNewBusinessReduction:
  # Art. 8.Ocho.1: «se establece una reducción del 95 % de la base imponible del impuesto sobre
  # sucesiones y donaciones, con un límite de 118.750 euros. En caso de que la persona que
  # recibe la donación acredite un grado de discapacidad igual o superior al 33 %, el límite
  # será de 237.500 euros».
  input donation_amount content money
  input donee_disability_degree_at_least_33 content boolean
  # Art. 8.Ocho.1, párrafo segundo: «Este límite es único y se aplica tanto en el caso de una
  # sola donación como en el caso de donaciones sucesivas».
  input previous_donations_to_same_donee_amount content money
  # Art. 8.Ocho.2.a): base imponible total menos mínimo personal y familiar del donatario
  # (30.000 euros) y patrimonio neto (250.000 euros, excluida la vivienda habitual).
  input donee_income_tax_base_minus_allowance content money
  input donee_net_wealth_excluding_habitual_home content money
  # Art. 8.Ocho.2.b): aceptación en escritura pública con la voluntad del destino.
  input acceptance_formalized_in_public_deed_with_purpose content boolean
  # Art. 8.Ocho.2.c): constitución o adquisición en el plazo de seis meses desde la donación.
  input business_constituted_or_acquired_within_six_months content boolean
  # Art. 8.Ocho.2.d) y e): centro de gestión o domicilio fiscal en Galicia, mantenido cuatro
  # años, con contrato laboral a jornada completa.
  input management_centre_or_tax_domicile_in_galicia content boolean
  input management_centre_kept_four_years content boolean
  input employment_contract_maintained_four_years content boolean
  # Art. 8.Ocho.2.f): mantenimiento de la actividad y del nivel de inversión.
  input activity_and_investment_level_maintained content boolean
  internal statutory_limit content money
  internal donations_within_statutory_limit content boolean
  output new_business_reduction_applies content boolean
  output new_business_reduction content money

declaration scope GaliciaIsdWildfireRepairReduction:
  # Art. 8.Diez: «Se establece una reducción del 100 % para las donaciones y demás negocios
  # jurídicos a título gratuito inter vivos, de bienes y derechos destinados a reparar o
  # reponer bienes dañados directamente por los incendios forestales [...] acaecidos en Galicia
  # en 2025», aplicable a las donaciones «realizados entre el 28 de julio de 2025 y el 30 de
  # junio de 2026, ambos inclusive».
  input donation_date content date
  input donated_amount content money
  # Art. 8.Diez.a): «La base máxima de la reducción para el contribuyente, haya habido una o
  # varias donaciones, de uno o varios donadores, no podrá exceder los 250.000 euros».
  input previous_reductions_to_same_taxpayer_amount content money
  # Art. 8.Diez.b): «El patrimonio previo del contribuyente no podrá exceder los 402.678,11
  # euros, computado conforme a lo establecido en la Ley 19/1991».
  input donee_previous_wealth content money
  # Art. 8.Diez.c): la reducción por bien no supera el daño sufrido menos ayudas y seguros.
  input suffered_damage_amount content money
  input public_aid_and_insurance_received content money
  # Art. 8.Diez.f) y g): documento público y destino a la reparación en doce meses.
  input acquisition_formalized_in_public_deed content boolean
  input goods_destined_to_repair_within_twelve_months content boolean
  internal donation_within_eligibility_dates content boolean
  internal damage_not_covered_amount content money
  internal reduction_limit content money
  output wildfire_repair_reduction_applies content boolean
  output wildfire_repair_reduction content money
```


## Art. 8.Ocho. Límite único del 95 % por la creación de una empresa o negocio profesional

El tope, la comprobación de que el límite compartido no está agotado y la conjunción de requisitos del
apartado 2 se resuelven en `money`, sin producto encadenado (notas 1 a 5).

```catala
scope GaliciaIsdNewBusinessReduction:
  # Art. 8.Ocho.1: «con un límite de 118.750 euros. En caso de que la persona que recibe la
  # donación acredite un grado de discapacidad igual o superior al 33 %, el límite será de
  # 237.500 euros». Importe legal alternativo que no se prorratea (nota 1).
  definition statutory_limit equals
    (if donee_disability_degree_at_least_33 then $237,500 else $118,750)

  # Art. 8.Ocho.1, párrafo segundo: «Este límite es único y se aplica tanto en el caso de una
  # sola donación como en el caso de donaciones sucesivas». El 95 % de lo ya donado a la misma
  # donataria consume el límite; si lo agota, esta donación no genera reducción (nota 2).
  definition donations_within_statutory_limit equals
    (previous_donations_to_same_donee_amount * 95%) < statutory_limit

  # Art. 8.Ocho.2: los requisitos de las letras a) a f) son condiciones del derecho a la
  # reducción. Las dos magnitudes de la letra a) se comparan en `money` con el lado cerrado
  # (nota 4) y las letras b) a f) llegan como hechos acreditados del llamador (nota 5).
  definition new_business_reduction_applies equals
    (donee_income_tax_base_minus_allowance <= $30,000)
    and (donee_net_wealth_excluding_habitual_home <= $250,000)
    and acceptance_formalized_in_public_deed_with_purpose
    and business_constituted_or_acquired_within_six_months
    and management_centre_or_tax_domicile_in_galicia
    and management_centre_kept_four_years
    and employment_contract_maintained_four_years
    and activity_and_investment_level_maintained
    and donations_within_statutory_limit
```

```catala
scope GaliciaIsdNewBusinessReduction:
  # Art. 8.Ocho.2: sin los requisitos del apartado 2 no hay derecho a la reducción.
  label no_right_to_new_business_reduction_art_8_ocho
  definition new_business_reduction equals $0

  # Art. 8.Ocho.1: el 95 % del valor donado, acotado por lo que reste del límite único. Los dos
  # productos del 95 % son importes legales independientes con su único redondeo; la resta y la
  # comparación van en `money`, exacta en céntimos, y la cuantía se acota en `$0` (nota 3).
  label new_business_reduction_art_8_ocho
  exception no_right_to_new_business_reduction_art_8_ocho
  definition new_business_reduction
  under condition new_business_reduction_applies
  consequence equals
    Money.max of $0, (Money.min of (donation_amount * 95%), (statutory_limit - (previous_donations_to_same_donee_amount * 95%)))
```

## Art. 8.Diez. Reducción del 100 % por los bienes destinados a reparar los daños de los incendios de 2025

La ventana de fechas, los dos topes acotados en `$0` y el mínimo de los tres importes legales
(notas 6 a 8).

```catala
scope GaliciaIsdWildfireRepairReduction:
  # Art. 8.Diez, párrafo tercero: «realizados entre el 28 de julio de 2025 y el 30 de junio de
  # 2026, ambos inclusive»: dos extremos cerrados sobre la fecha de la donación (nota 6).
  definition donation_within_eligibility_dates equals
    (donation_date >= |2025-07-28|) and (donation_date <= |2026-06-30|)

  # Art. 8.Diez.c): «la diferencia entre el daño sufrido y las cantidades recibidas por ayudas o
  # coberturas de seguro». Si las ayudas cubren el daño no queda cantidad que reducir (nota 8).
  definition damage_not_covered_amount equals
    Money.max of $0, (suffered_damage_amount - public_aid_and_insurance_received)

  # Art. 8.Diez.a): «La base máxima de la reducción para el contribuyente, haya habido una o
  # varias donaciones, de uno o varios donadores, no podrá exceder los 250.000 euros»: el margen
  # que dejan las reducciones ya aplicadas (nota 7 y 8).
  definition reduction_limit equals
    Money.max of $0, ($250,000 - previous_reductions_to_same_taxpayer_amount)

  # Art. 8.Diez.b): «El patrimonio previo del contribuyente no podrá exceder los 402.678,11
  # euros», con el lado cerrado (nota 4); las letras f) y g) llegan como hechos del llamador
  # (notas 9 y 10).
  definition wildfire_repair_reduction_applies equals
    donation_within_eligibility_dates
    and (donee_previous_wealth <= $402,678.11)
    and acquisition_formalized_in_public_deed
    and goods_destined_to_repair_within_twelve_months
```

```catala
scope GaliciaIsdWildfireRepairReduction:
  # Art. 8.Diez: fuera de la ventana de fechas o sin los requisitos de las letras b), f) y g) no
  # hay derecho a la reducción.
  label no_right_to_wildfire_repair_reduction_art_8_diez
  definition wildfire_repair_reduction equals $0

  # Art. 8.Diez: el 100 % del importe donado, acotado por el daño no cubierto de la letra c) y
  # por el margen del tope de la letra a). Tres importes legales comparados en `money`, sin
  # producto ni división, y la cuantía acotada en `$0` (nota 7 y 12).
  label wildfire_repair_reduction_art_8_diez
  exception no_right_to_wildfire_repair_reduction_art_8_diez
  definition wildfire_repair_reduction
  under condition wildfire_repair_reduction_applies
  consequence equals
    Money.max of $0, (Money.min of (donated_amount, (Money.min of (reduction_limit, (damage_not_covered_amount)))))
```
