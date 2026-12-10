> Module Joint_filing
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Título IX. Tributación familiar (arts. 82, 83 y 84)

Texto literal copiado de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, texto consolidado fijado en `sources/MANIFEST.json`). Ninguno de los artículos 82, 83 y 84 figura entre los afectados por reformas con efectos 1-1-2027 que enumera `sources/README.md` (arts. 24, 85 y 101 y DA 61.ª LIRPF), así que la redacción fijada es la vigente en el ejercicio 2026 y no se necesita la copia `pre2027/`.

Se modelan dos *scopes*: `FamilyUnitEligibility` (arts. 82 y 83: determinación de la modalidad de unidad familiar y del régimen de declaración que resulta) y `JointFilingReduction` (art. 84.2.3.º y 4.º: reducción de la base imponible en la tributación conjunta y su orden de aplicación a la base imponible general y a la del ahorro). Los apartados del art. 84 que no producen un cálculo propio se citan literalmente y se explican en las notas de modelado del final.

## Artículo 82. Tributación conjunta.

1\. Podrán tributar conjuntamente las personas que formen parte de alguna de las siguientes modalidades de unidad familiar:

1.ª La integrada por los cónyuges no separados legalmente y, si los hubiera:

a) Los hijos menores, con excepción de los que, con el consentimiento de los padres, vivan independientes de éstos.

b) Los hijos mayores de edad incapacitados judicialmente sujetos a patria potestad prorrogada o rehabilitada.

2.ª En los casos de separación legal, o cuando no existiera vínculo matrimonial, la formada por el padre o la madre y todos los hijos que convivan con uno u otro y que reúnan los requisitos a que se refiere la regla 1.ª de este artículo.

2\. Nadie podrá formar parte de dos unidades familiares al mismo tiempo.

3\. La determinación de los miembros de la unidad familiar se realizará atendiendo a la situación existente a 31 de diciembre de cada año.

## Artículo 83. Opción por la tributación conjunta.

1\. Las personas físicas integradas en una unidad familiar podrán optar, en cualquier período impositivo, por tributar conjuntamente en el Impuesto sobre la Renta de las Personas Físicas, con arreglo a las normas generales del impuesto y las disposiciones de este título, siempre que todos sus miembros sean contribuyentes por este impuesto.

La opción por la tributación conjunta no vinculará para períodos sucesivos.

2\. La opción por la tributación conjunta deberá abarcar a la totalidad de los miembros de la unidad familiar. Si uno de ellos presenta declaración individual, los restantes deberán utilizar el mismo régimen.

La opción ejercitada para un período impositivo no podrá ser modificada con posterioridad respecto del mismo una vez finalizado el plazo reglamentario de declaración.

En caso de falta de declaración, los contribuyentes tributarán individualmente, salvo que manifiesten expresamente su opción en el plazo de 10 días a partir del requerimiento de la Administración tributaria.

## Artículo 84. Normas aplicables en la tributación conjunta.

1\. En la tributación conjunta serán aplicables las reglas generales del impuesto sobre determinación de la renta de los contribuyentes, determinación de las bases imponible y liquidable y determinación de la deuda tributaria, con las especialidades que se fijan en los apartados siguientes.

2\. Los importes y límites cuantitativos establecidos a efectos de la tributación individual se aplicarán en idéntica cuantía en la tributación conjunta, sin que proceda su elevación o multiplicación en función del número de miembros de la unidad familiar.

No obstante:

1.º Los límites máximos de reducción en la base imponible previstos en los artículos 52, 53 y 54 y en la disposición adicional undécima de esta Ley, serán aplicados individualmente por cada partícipe o mutualista integrado en la unidad familiar.

2.º En cualquiera de las modalidades de unidad familiar, se aplicará, con independencia del número de miembros integrados en la misma, el importe del mínimo previsto en el apartado 1 del artículo 57, incrementado o disminuido en su caso para el cálculo del gravamen autonómico en los términos previstos en el artículo 56.3 de esta Ley.

Para la cuantificación del mínimo a que se refiere el apartado 2 del artículo 57 y el apartado 1 del artículo 60, ambos de esta Ley, se tendrán en cuenta las circunstancias personales de cada uno de los cónyuges integrados en la unidad familiar.

En ningún caso procederá la aplicación de los citados mínimos por los hijos, sin perjuicio de la cuantía que proceda por el mínimo por descendientes y discapacidad.

3.º En la primera de las modalidades de unidad familiar del artículo 82 de esta ley, la base imponible, con carácter previo a las reducciones previstas en los artículos 51, 53 y 54 y en la disposición adicional undécima de esta Ley, se reducirá en 3.400 euros anuales. A tal efecto, la reducción se aplicará, en primer lugar, a la base imponible general sin que pueda resultar negativa como consecuencia de tal minoración. El remanente, si lo hubiera, minorará la base imponible del ahorro, que tampoco podrá resultar negativa.

4.º En la segunda de las modalidades de unidad familiar del artículo 82 de esta ley, la base imponible, con carácter previo a las reducciones previstas en los artículos 51, 53 y 54 y en la disposición adicional undécima de esta Ley, se reducirá en 2.150 euros anuales. A tal efecto, la reducción se aplicará, en primer lugar, a la base imponible general sin que pueda resultar negativa como consecuencia de tal minoración. El remanente, si lo hubiera, minorará la base imponible del ahorro, que tampoco podrá resultar negativa.

No se aplicará esta reducción cuando el contribuyente conviva con el padre o la madre de alguno de los hijos que forman parte de su unidad familiar.

3\. En la tributación conjunta serán compensables, con arreglo a las normas generales del impuesto, las pérdidas patrimoniales y las bases liquidables generales negativas, realizadas y no compensadas por los contribuyentes componentes de la unidad familiar en períodos impositivos anteriores en que hayan tributado individualmente.

4\. Los mismos conceptos determinados en tributación conjunta serán compensables exclusivamente, en caso de tributación individual posterior, por aquellos contribuyentes a quienes correspondan de acuerdo con las reglas sobre individualización de rentas contenidas en esta ley.

5\. Las rentas de cualquier tipo obtenidas por las personas físicas integradas en una unidad familiar que hayan optado por la tributación conjunta serán gravadas acumuladamente.

6\. Todos los miembros de la unidad familiar quedarán conjunta y solidariamente sometidos al impuesto, sin perjuicio del derecho a prorratear entre sí la deuda tributaria, según la parte de renta sujeta que corresponda a cada uno de ellos.

## 1. Modalidades de unidad familiar (art. 82.1)

Las dos modalidades del art. 82.1 son alternativas y mutuamente excluyentes por construcción: la 1.ª exige vínculo matrimonial **y** ausencia de separación legal, y la 2.ª exige separación legal **o** ausencia de vínculo matrimonial. Una persona que no forma parte de ninguna de ellas no puede optar por la tributación conjunta (art. 83.1, que habla de «las personas físicas integradas en una unidad familiar»), de ahí el constructor `NotInFamilyUnit`.

```catala-metadata
declaration enumeration FamilyUnitModality:
  # Art. 82.1.1.ª: la integrada por los cónyuges no separados legalmente.
  -- SpousesModality
  # Art. 82.1.2.ª: la formada por el padre o la madre y todos los hijos.
  -- ParentAndChildrenModality
  # No se forma parte de ninguna de las dos modalidades del art. 82.1.
  -- NotInFamilyUnit
```

La regla 2.ª remite a «los requisitos a que se refiere la regla 1.ª»: son hijos integrantes de la unidad los menores, salvo los que con consentimiento de los padres vivan independientes, y los mayores de edad incapacitados judicialmente sujetos a patria potestad prorrogada o rehabilitada. La regla 2.ª añade la convivencia («todos los hijos que convivan con uno u otro»), que la regla 1.ª no exige porque la unidad de los cónyuges ya presupone la convivencia familiar.

```catala-metadata
declaration structure FamilyUnitChild:
  # Regla 1.ª a) y b): menor de edad o mayor de edad.
  data is_minor content boolean
  # Regla 1.ª a): «con excepción de los que, con el consentimiento de los padres,
  # vivan independientes de éstos».
  data lives_independently_with_parental_consent content boolean
  # Regla 1.ª b): «incapacitados judicialmente».
  data judicially_incapacitated content boolean
  # Regla 1.ª b): «sujetos a patria potestad prorrogada o rehabilitada».
  data subject_to_prorogued_or_rehabilitated_parental_authority content boolean
  # Regla 2.ª: «los hijos que convivan con uno u otro».
  data cohabits_with_taxpayer content boolean
```

## 2. Determinación de la unidad familiar y del régimen de declaración (arts. 82 y 83)

Art. 82.3 ancla los datos de entrada: quien llama al *scope* debe describir la situación existente a 31 de diciembre del ejercicio (el devengo del art. 12.2 LIRPF, modelado en `Fiscal_types.TaxPeriod`). Los hechos posteriores —o anteriores— no alteran la unidad familiar del ejercicio.

```catala-metadata
declaration scope FamilyUnitEligibility:
  # Art. 82.1: datos de la situación a 31 de diciembre (art. 82.3).
  input marital_bond content boolean
  input legally_separated content boolean
  input children content list of FamilyUnitChild
  # Art. 82.2: nadie puede formar parte de dos unidades familiares al mismo tiempo.
  input belongs_to_another_family_unit content boolean
  # Art. 83.1: «siempre que todos sus miembros sean contribuyentes por este impuesto».
  input all_members_are_taxpayers content boolean
  # Art. 83.1 y 83.2: ejercicio de la opción y consistencia de la declaración.
  input joint_filing_option_expressed content boolean
  input some_member_files_individually content boolean
  input declaration_filed content boolean
  input option_manifested_within_10_days_of_requirement content boolean
  internal children_of_parent_and_children_modality content list of FamilyUnitChild
  internal spouses_modality_available content boolean
  internal parent_and_children_modality_available content boolean
  internal single_family_unit_membership content boolean
  # Art. 82.3: los miembros de la unidad familiar se determinan a 31 de
  # diciembre; los hijos que reúnen los requisitos de la regla 1.ª son los que
  # pueden integrarla.
  output children_meeting_rule_1_requirements content list of FamilyUnitChild
  output family_unit_modality content FamilyUnitModality
  output may_file_jointly content boolean
  output filing_mode content Fiscal_types.FilingMode
```

```catala
scope FamilyUnitEligibility:
  # Regla 1.ª a): los hijos menores, salvo los que con consentimiento de los
  # padres vivan independientes. Regla 1.ª b): los mayores de edad incapacitados
  # judicialmente sujetos a patria potestad prorrogada o rehabilitada.
  definition children_meeting_rule_1_requirements equals
    list of child among children such that
      (child.is_minor and not child.lives_independently_with_parental_consent)
      or (not child.is_minor and child.judicially_incapacitated
        and child.subject_to_prorogued_or_rehabilitated_parental_authority)

  # Regla 2.ª: «todos los hijos que convivan con uno u otro y que reúnan los
  # requisitos a que se refiere la regla 1.ª».
  definition children_of_parent_and_children_modality equals
    list of child among children_meeting_rule_1_requirements such that
      child.cohabits_with_taxpayer

  # Regla 1.ª: «los cónyuges no separados legalmente».
  definition spouses_modality_available equals
    marital_bond and not legally_separated

  # Regla 2.ª: «en los casos de separación legal, o cuando no existiera vínculo
  # matrimonial», con al menos un hijo de los descritos en la regla.
  definition parent_and_children_modality_available equals
    (legally_separated or not marital_bond)
    and (number of children_of_parent_and_children_modality) >= 1

  label no_family_unit_modality_rule_art_82_1
  definition family_unit_modality equals NotInFamilyUnit

  label spouses_modality_rule_art_82_1_1
  exception no_family_unit_modality_rule_art_82_1
  definition family_unit_modality
  under condition spouses_modality_available
  consequence equals SpousesModality

  label parent_and_children_modality_rule_art_82_1_2
  exception no_family_unit_modality_rule_art_82_1
  definition family_unit_modality
  under condition parent_and_children_modality_available
  consequence equals ParentAndChildrenModality

  # Art. 82.2: «nadie podrá formar parte de dos unidades familiares al mismo
  # tiempo».
  definition single_family_unit_membership equals
    not belongs_to_another_family_unit

  # Art. 83.1: solo optan quienes integran una unidad familiar y solo si todos
  # sus miembros son contribuyentes; art. 82.2 veta la doble pertenencia.
  label joint_filing_option_requisites_rule_art_83_1
  definition may_file_jointly equals
    family_unit_modality != NotInFamilyUnit
    and all_members_are_taxpayers
    and single_family_unit_membership

  # Art. 83.2: «si uno de ellos presenta declaración individual, los restantes
  # deberán utilizar el mismo régimen».
  label whole_unit_option_rule_art_83_2
  exception joint_filing_option_requisites_rule_art_83_1
  definition may_file_jointly
  under condition some_member_files_individually
  consequence equals false

  # Art. 83.2, párrafo tercero: en caso de falta de declaración los
  # contribuyentes tributan individualmente.
  label individual_filing_rule_art_83_2
  definition filing_mode equals Individual

  # Art. 83.1: la opción ejercitada dentro de los requisitos da lugar a la
  # tributación conjunta.
  label joint_filing_option_rule_art_83_1
  exception individual_filing_rule_art_83_2
  definition filing_mode
  under condition may_file_jointly and joint_filing_option_expressed
  consequence equals Joint

  # Art. 83.2, párrafo tercero: «salvo que manifiesten expresamente su opción en
  # el plazo de 10 días a partir del requerimiento de la Administración
  # tributaria». Sin declaración y sin manifestación tempestiva de la opción, el
  # régimen es el individual.
  label missing_declaration_rule_art_83_2
  exception joint_filing_option_rule_art_83_1
  definition filing_mode
  under condition
    joint_filing_option_expressed
    and (not declaration_filed)
    and (not option_manifested_within_10_days_of_requirement)
  consequence equals Individual
```

## 3. Reducción de la base imponible en la tributación conjunta (art. 84.2.3.º y 4.º)

El art. 84.2 encabeza las especialidades con dos reglas generales (los importes no se elevan ni se multiplican, y los mínimos de los arts. 57 y 60 se aplican con independencia del número de miembros) y localiza las dos reducciones de base imponible en las modalidades de unidad familiar del art. 82. La reducción de 3.400 euros corresponde a la primera modalidad y la de 2.150 euros a la segunda, con la exclusión expresa de la segunda cuando el contribuyente convive con el padre o la madre de alguno de los hijos de la unidad.

Las dos reducciones son de la **tributación conjunta**: el art. 84 se titula «Normas aplicables en la tributación conjunta» y su apartado 1 remite a las reglas generales «con las especialidades que se fijan en los apartados siguientes». Por eso el *scope* exige `filing_mode = Joint` además de la modalidad.

```catala-metadata
declaration scope JointFilingReduction:
  # Art. 84.2.3.º y 4.º: la reducción solo opera en la tributación conjunta.
  input filing_mode content Fiscal_types.FilingMode
  input family_unit_modality content FamilyUnitModality
  # Bases imponibles de los arts. 48 y 49 LIRPF (aportadas por sus módulos: la
  # reducción se aplica «con carácter previo a las reducciones previstas en los
  # artículos 51, 53 y 54 y en la disposición adicional undécima»). La base
  # imponible general puede ser negativa (art. 48.a); la del ahorro, no
  # (art. 49.1).
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 84.2.4.º, párrafo final: «cuando el contribuyente conviva con el padre o
  # la madre de alguno de los hijos que forman parte de su unidad familiar».
  input lives_with_parent_of_a_member_child content boolean
  internal reduction_remaining content money
  output joint_filing_reduction content money
  output reduction_applied_to_general_base content money
  output reduction_applied_to_savings_base content money
  output general_tax_base_after_joint_filing_reduction content money
  output savings_tax_base_after_joint_filing_reduction content money
```

```catala
scope JointFilingReduction:
  label no_joint_filing_reduction_rule
  definition joint_filing_reduction equals $0

  # Art. 84.2.3.º: primera modalidad de unidad familiar del art. 82.
  label spouses_modality_reduction_rule_art_84_2_3
  exception no_joint_filing_reduction_rule
  definition joint_filing_reduction
  under condition filing_mode = Joint and family_unit_modality = SpousesModality
  consequence equals $3,400

  # Art. 84.2.4.º: segunda modalidad de unidad familiar del art. 82.
  label parent_and_children_modality_reduction_rule_art_84_2_4
  exception no_joint_filing_reduction_rule
  definition joint_filing_reduction
  under condition
    filing_mode = Joint and family_unit_modality = ParentAndChildrenModality
  consequence equals $2,150

  # Art. 84.2.4.º, párrafo final: «no se aplicará esta reducción cuando el
  # contribuyente conviva con el padre o la madre de alguno de los hijos que
  # forman parte de su unidad familiar».
  label cohabitation_with_childs_parent_exclusion_art_84_2_4
  exception parent_and_children_modality_reduction_rule_art_84_2_4
  definition joint_filing_reduction
  under condition
    filing_mode = Joint
    and family_unit_modality = ParentAndChildrenModality
    and lives_with_parent_of_a_member_child
  consequence equals $0

  # Art. 84.2.3.º y 4.º: «la reducción se aplicará, en primer lugar, a la base
  # imponible general sin que pueda resultar negativa como consecuencia de tal
  # minoración». La cláusula acota la minoración, no el signo de la base: el
  # art. 48.a permite que la base imponible general sea negativa («El saldo
  # resultante de integrar y compensar entre sí, sin limitación alguna»), y esa
  # base negativa no nace de esta reducción. Por eso la reducción se limita a la
  # parte positiva de la base que encuentra y la base negativa pasa intacta,
  # que es lo que el art. 50.3 necesita para compensarla en los cuatro años
  # siguientes («Si la base liquidable general resultase negativa, su importe
  # podrá ser compensado con los de las bases liquidables generales positivas
  # que se obtengan en los cuatro años siguientes»).
  definition reduction_applied_to_general_base equals
    Money.min of
      joint_filing_reduction,
      (Money.max of $0, general_tax_base)

  # «El remanente, si lo hubiera, minorará la base imponible del ahorro, que
  # tampoco podrá resultar negativa». El remanente es lo que la reducción no ha
  # podido aplicar a la parte positiva de la base general, de modo que nunca
  # supera la reducción ni es negativo: 0 <= aplicado <= reducción.
  definition reduction_remaining equals
    joint_filing_reduction - reduction_applied_to_general_base

  # La misma cláusula de no negatividad sobre la base imponible del ahorro: si
  # llegara negativa (no debería, art. 49.1: «La base imponible del ahorro
  # estará constituida por el saldo positivo de sumar los siguientes saldos»),
  # la minoración es $0 y la base pasa intacta en lugar de generar un remanente
  # falso con el que se minoraría otra base.
  definition reduction_applied_to_savings_base equals
    Money.min of
      reduction_remaining,
      (Money.max of $0, savings_tax_base)

  definition general_tax_base_after_joint_filing_reduction equals
    general_tax_base - reduction_applied_to_general_base

  definition savings_tax_base_after_joint_filing_reduction equals
    savings_tax_base - reduction_applied_to_savings_base
```

## 4. Notas de modelado

1. **Art. 82.3 — fecha de referencia.** Los datos de `FamilyUnitEligibility` describen la situación a 31 de diciembre del ejercicio, que es el devengo del art. 12.2 LIRPF (`Fiscal_types.TaxPeriod.accrual_date`). No se añade un campo de fecha porque la ley no regula ningún efecto del cambio de circunstancias dentro del año: fija una única fecha de observación, que es una precondición de quien llama al *scope*.
2. **Art. 83.1, párrafo segundo — opción no vinculante.** «La opción por la tributación conjunta no vinculará para períodos sucesivos» no genera ningún cálculo: la opción se ejerce ejercicio a ejercicio, y `FamilyUnitEligibility` recibe los datos de un único ejercicio.
3. **Art. 83.2, párrafo segundo — irrevocabilidad.** «La opción ejercitada para un período impositivo no podrá ser modificada con posterioridad respecto del mismo una vez finalizado el plazo reglamentario de declaración» es una regla de procedimiento sobre el plazo reglamentario de declaración, que no está fijado en la LIRPF (lo está en el RIRPF y en la orden de campaña). Este módulo calcula el régimen que resulta de la opción, no la admisibilidad temporal de su modificación, que exigiría modelar ese plazo.
4. **Art. 83.2, párrafo tercero — 10 días desde el requerimiento.** El cómputo del plazo de 10 días (días hábiles o naturales, *dies a quo*) no está regulado en la LIRPF ni en las normas fijadas en `sources/`, así que se recibe como hecho ya determinado en `option_manifested_within_10_days_of_requirement`. No se inventa ninguna regla de cómputo de plazos: el *scope* solo decide el régimen de declaración que la ley anuda a ese hecho, que es la regla del art. 83.2. La misma regla se aplica igualmente si la opción se manifiesta sin declaración previa.
5. **Art. 84.2, párrafo primero — importes idénticos.** «Los importes y límites cuantitativos establecidos a efectos de la tributación individual se aplicarán en idéntica cuantía en la tributación conjunta, sin que proceda su elevación o multiplicación» es una prohibición de escalar importes, no un cálculo: se cumple por construcción, porque ningún *scope* de este módulo multiplica un importe por el número de miembros.
6. **Art. 84.2.2.º — mínimos del art. 57.1 y de los arts. 57.2 y 60.1.** La aplicación del mínimo del contribuyente sin elevación por el número de miembros y la toma en cuenta de las circunstancias personales de cada cónyuge son reglas del mínimo, que se modelan en el módulo del art. 57 (`Minimo_personal`) y en los de los arts. 58, 59 y 60, no aquí. Este módulo no duplica ese cálculo ni declara tipos nuevos para ello.
7. **Art. 84.2.3.º y 4.º — la minoración no puede hacer negativa la base, pero tampoco puede borrar una base que ya lo era.** La cláusula «sin que pueda resultar negativa como consecuencia de tal minoración» acota el efecto de la reducción, no el signo de la base sobre la que opera. Las dos bases no son homogéneas: el art. 49.1 dice que «La base imponible del ahorro estará constituida por el saldo positivo de sumar los siguientes saldos», pero el art. 48.a integra en la base imponible general «El saldo resultante de integrar y compensar entre sí, sin limitación alguna», de modo que puede ser negativa (por ejemplo, rendimientos del trabajo de 20.000 euros y una pérdida patrimonial computable de 25.000 euros dan −5.000 euros). Por eso cada reducción se limita a la parte positiva de la base que encuentra —`Money.min of reduccion, (Money.max of $0, base)`— y tres cosas quedan garantizadas a la vez: la base no se hace más negativa de lo que ya era, una base negativa pasa intacta y el remanente nunca supera la reducción ni es negativo. Se conserva así la base liquidable general negativa que el art. 50.3 permite compensar: «Si la base liquidable general resultase negativa, su importe podrá ser compensado con los de las bases liquidables generales positivas que se obtengan en los cuatro años siguientes». Recortar esa base a cero, o restarle un remanente inexistente, destruiría un derecho que la ley reconoce a cuatro años y, en el caso del remanente, minoraría indebidamente la base del ahorro, que solo admite el remanente de la reducción del art. 55 (art. 50.2). La base del ahorro negativa no está prevista por el art. 49.1, pero el *scope* la recibe como `input` y no genera un remanente falso si llega: la minoración es `$0` y la base pasa intacta, que es la lectura literal de «tampoco podrá resultar negativa».
8. **Art. 84.2.5 y 84.2.6 — acumulación y solidaridad.** La acumulación de rentas y la sujeción solidaria con derecho al prorrateo son reglas de imputación y de responsabilidad, no de cuantificación: el prorrateo «según la parte de renta sujeta que corresponda a cada uno» no tiene importe propio hasta que existan las rentas individualizadas de cada miembro.
9. **Art. 84.3 y 84.4 — compensación de pérdidas y bases negativas.** Trasladan a la tributación conjunta las reglas generales de compensación e impiden que esos conceptos se computen dos veces al pasar a la tributación individual. Dependen de las pérdidas patrimoniales y bases liquidables negativas de ejercicios anteriores, que no forman parte de este ticket: se modelarán donde se modelen esas bases.
