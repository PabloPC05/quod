> Module Minimo_personal_2024
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Arts. 56 a 61. Mínimo personal y familiar

Mínimo personal y familiar completo: mínimo del contribuyente (art. 57), por descendientes (art. 58), por ascendientes (art. 59), por discapacidad (art. 60), las normas comunes del art. 61 y la suma del art. 56.3.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2024/BOE-A-2006-20764.md`. La versión fijada no tiene reformas con efectos 2027-01-01 en los arts. 56 a 61 (ver `sources/README.md`), así que es la redacción vigente durante 2024. Se omiten las notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Edad.** Se calcula con `Fiscal_types.CompletedAge` tomando `accrual_date` como fecha de referencia (art. 61.3.ª), es decir `TaxPeriod.accrual_date`, salvo para el descendiente o ascendiente fallecido, cuya edad se computa a la fecha de fallecimiento (nota 4). El llamador aporta la fecha de devengo, no la edad.
2. **Orden de los descendientes (art. 58.1).** Ni el art. 58 ni el art. 61 fijan el criterio para decidir quién es «el primero», «el segundo», etc. No se inventa ninguno: el orden es el de la lista `descendants` que aporta el llamador, y los importes por tramo se asignan en ese orden.
3. **Concurrencia entre contribuyentes (art. 61.1.ª).** El prorrateo por partes iguales es **por persona**: cada `Descendant` y cada `Ascendant` lleva su propio `taxpayers_sharing_minimum`, que es el número de contribuyentes con derecho al mínimo de ese descendiente o ascendiente concreto (1 si no hay concurrencia). Un único número por declaración no representa el caso del artículo, que prorratea «respecto de los mismos ascendientes o descendientes»: un hijo compartido por dos progenitores puede convivir en la misma declaración con un padre compartido por tres hermanos, y cada uno se divide entre su propio número. El valor es un entero ≥ 1, que es una precondición del `scope`; un 0 o un negativo está fuera de contrato y se acota a 1 con `Integer.max` para que ninguna división sea por cero. El segundo párrafo del art. 61.1.ª (grado de parentesco más cercano) exige un modelo de parentescos que no es de este módulo: queda fuera del alcance de este ticket.
4. **Fallecimiento del descendiente o ascendiente (art. 61.4.ª).** Se aporta la fecha en `death_date` (presente = fallecimiento dentro del período impositivo) y la cuantía pasa a 2.400 euros o 1.150 euros por esa persona. El art. 61.4.ª fija «la cuantía» del mínimo de esa persona, por lo que sustituye también al aumento del art. 58.2 (menor de tres años) y al del art. 59.2 (mayor de 75 años). **La edad de una persona fallecida se computa a la fecha de fallecimiento, no a la de devengo:** el art. 61.3.ª ordena valorar la circunstancia «en la fecha de devengo», pero un fallecido no cumple años después de morir, de modo que computar el aniversario posterior al fallecimiento inventaría una edad que la persona nunca alcanzó (nacido el 15 de agosto de 1961 y fallecido el 10 de abril de 2024 tiene 63 años, no los 65 que cumpliría el 15 de agosto, y por tanto no genera derecho por edad; sí lo generaría por discapacidad, que no depende de la edad). Mientras la persona vive, la fecha de referencia sigue siendo `accrual_date`.
5. **Mínimo personal y familiar del art. 56.2.** El reparto entre base liquidable general y del ahorro no se modela aquí: depende de las bases liquidables, que son de otros módulos de la Oleada 1. Este módulo fija la cuantía del art. 56.3, no su imputación.
6. **Incremento o disminución autonómica (art. 56.3).** Los importes aprobados por cada Comunidad Autónoma no están en `sources/`; entran como `regional_allowance_adjustment` y la integración autonómica es de la Oleada 2.
7. **Discapacidad (art. 60.3).** Ser persona con discapacidad es acreditar un grado igual o superior al 33 por ciento, que es exactamente `Fiscal_types.DisabilityLevel` distinto de `None`.
8. **Etiquetas y excepciones.** Las reglas legales que sustituyen el importe de otra (arts. 57.2, 59.2, 60.1, 61.2.ª y 61.4.ª) se modelan con `label`/`exception` siempre que la definición modificada sea un escalar del `scope`. Cuando la definición modificada es el importe de un elemento de una lista (art. 60.2 y el tramo «cuarto y siguientes» del art. 58.1) Catala 1.3.2 no admite una etiqueta por elemento: se aplica una condición explícita, nunca un `not` para silenciar conflictos.

## Datos de entrada de los mínimos por descendientes y ascendientes

Estructuras propias del módulo: no hay tipos compartidos de estas personas en `Fiscal_types`. Se usan en los cuatro `scope` que consumen descendientes y ascendientes, para que el art. 60.2 pueda comprobar el mismo hecho que los arts. 58 y 59.

```catala-metadata
declaration structure Descendant2024:
  data descendant_birth_date content date
  data disability_level content Fiscal_types.DisabilityLevel
  data requires_assistance_or_reduced_mobility content boolean
  data lives_with_taxpayer content boolean
  data non_exempt_annual_income content money
  data files_declaration content boolean
  data declaration_income content money
  data adoption_or_foster_care_increase_period content boolean
  data death_date content optional of date
  data taxpayers_sharing_minimum content integer

declaration structure Ascendant2024:
  data ascendant_birth_date content date
  data disability_level content Fiscal_types.DisabilityLevel
  data requires_assistance_or_reduced_mobility content boolean
  data non_exempt_annual_income content money
  data files_declaration content boolean
  data declaration_income content money
  data cohabitation_period content Period
  data death_date content optional of date
  data taxpayers_sharing_minimum content integer
```

`non_exempt_annual_income` es el importe de «rentas anuales, excluidas las exentas» de los arts. 58.1 y 59.1 (umbral 8.000 euros). `declaration_income` son las rentas de la declaración del art. 61.2.ª (umbral 1.800 euros). Son dos magnitudes distintas en la ley y por eso son dos campos distintos.

`taxpayers_sharing_minimum` es el número de contribuyentes con derecho al mínimo de esa persona (art. 61.1.ª), individual y no por declaración (nota 3: un hijo compartido por dos progenitores y un padre compartido por tres hermanos llevan números distintos en la misma declaración). Precondición del `scope`: entero ≥ 1; la división se protege con `Integer.max` para que un valor fuera de contrato no divida por cero.

## Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

Los cuatro mínimos se calculan en los `scope` de este módulo; la suma y la modulación autonómica del apartado 3 se cierran en `TotalPersonalAndFamilyAllowance`.

```catala-metadata
declaration scope TotalPersonalAndFamilyAllowance2024:
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input ascendants_allowance content money
  input disability_allowance content money
  input regional_allowance_adjustment content money
  output state_personal_and_family_allowance content money
  output total_personal_and_family_allowance content money
```

```catala
scope TotalPersonalAndFamilyAllowance2024:
  label personal_and_family_allowance_sum_art_56_3
  definition state_personal_and_family_allowance equals
    taxpayer_personal_allowance
    + descendants_allowance
    + ascendants_allowance
    + disability_allowance

  # Art. 56.3: los importes aprobados por la Comunidad Autónoma incrementan o
  # disminuyen la suma anterior. Un importe negativo reduce el mínimo.
  label regional_allowance_adjustment_art_56_3
  definition total_personal_and_family_allowance equals
    state_personal_and_family_allowance + regional_allowance_adjustment
```

## Artículo 57. Mínimo del contribuyente.

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

Edad (art. 57.2): «superior a 65» y «superior a 75» se aplican con 65 y 75 años cumplidos o más a la fecha de devengo (art. 61.3.ª), criterio común del proyecto en `docs/ADR/002-umbrales-de-edad.md`, que sigue al Manual Práctico de la AEAT. Lo mismo vale para «mayor de 65/75» de los arts. 59.1 y 59.2.

```catala-metadata
declaration scope TaxpayerPersonalAllowance2024:
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output taxpayer_personal_allowance content money
```

```catala
scope TaxpayerPersonalAllowance2024:
  # Art. 61.3.ª: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  label general_allowance_art_57_1
  definition taxpayer_personal_allowance equals $5,550

  label over_65_increase_art_57_2
  exception general_allowance_art_57_1
  definition taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,550 + $1,150

  label over_75_additional_increase_art_57_2
  exception over_65_increase_art_57_2
  definition taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,550 + $1,150 + $1,400
```

## Artículo 58. Mínimo por descendientes.

1\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros, de:

2.400 euros anuales por el primero.

2.700 euros anuales por el segundo.

4.000 euros anuales por el tercero.

4.500 euros anuales por el cuarto y siguientes.

A estos efectos, se asimilarán a los descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación civil aplicable. Asimismo, se asimilará a la convivencia con el contribuyente, la dependencia respecto de este último salvo cuando resulte de aplicación lo dispuesto en los artículos 64 y 75 de esta Ley.

2\. Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 2.800 euros anuales.

En los supuestos de adopción o acogimiento, tanto preadoptivo como permanente, dicho aumento se producirá, con independencia de la edad del menor, en el período impositivo en que se inscriba en el Registro Civil y en los dos siguientes. Cuando la inscripción no sea necesaria, el aumento se podrá practicar en el período impositivo en que se produzca la resolución judicial o administrativa correspondiente y en los dos siguientes.

El umbral del apartado 1 es «superiores a 8.000 euros»: los 8.000 euros exactos no excluyen. Los dos párrafos del apartado 2 están en la misma regla de aumento: el de adopción o acogimiento sustituye al requisito de edad, por eso es una excepción a la condición «menor de tres años».

Dos asimilaciones del párrafo segundo del apartado 1 las aporta el llamador, no las calcula este módulo: las personas vinculadas por tutela o acogimiento entran en la lista `descendants` como cualquier descendiente, y la dependencia respecto del contribuyente se refleja en `lives_with_taxpayer`, que es el hecho de la convivencia. La salvedad de los arts. 64 y 75 (cuando la dependencia no se asimila a convivencia) también la decide el llamador al fijar ese campo.

```catala-metadata
declaration scope AllowanceGeneratingDescendants2024:
  input accrual_date content date
  input descendants content list of Descendant2024
  internal descendants_meeting_art_58_1 content list of Descendant2024
  internal descendants_with_declaration_over_threshold content list of Descendant2024
  internal has_declaration_over_threshold content boolean
  output allowance_generating_descendants content list of Descendant2024
```

```catala
scope AllowanceGeneratingDescendants2024:
  # Art. 61.3.ª y 61.4.ª: la edad se computa a la fecha de devengo y, si el
  # descendiente ha fallecido, a la fecha de fallecimiento (nota 4). Un
  # descendiente fallecido a los 24 años genera derecho aunque a 31 de diciembre
  # habría cumplido 25.
  definition descendants_meeting_art_58_1 equals
    list of d among descendants such that
      (let age_reference equals
         match d.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       d.disability_level != None
        or (output of Fiscal_types.CompletedAge with {
              -- birth_date: d.descendant_birth_date
              -- reference_date: age_reference
            }).completed_age < 25)
      and d.lives_with_taxpayer
      and d.non_exempt_annual_income <= $8,000

  definition descendants_with_declaration_over_threshold equals
    list of d among descendants_meeting_art_58_1 such that
      d.files_declaration and d.declaration_income > $1,800

  definition has_declaration_over_threshold equals
    number of descendants_with_declaration_over_threshold > 0

  label descendants_generating_allowance_art_58_1
  definition allowance_generating_descendants equals descendants_meeting_art_58_1

  # Art. 61.2.ª: no procede el mínimo por descendientes cuando el descendiente
  # presenta declaración con rentas superiores a 1.800 euros.
  label declaration_over_1800_exclusion_art_61_2
  exception descendants_generating_allowance_art_58_1
  definition allowance_generating_descendants
  under condition has_declaration_over_threshold
  consequence equals
    list of d among descendants_meeting_art_58_1 such that
      not (d.files_declaration and d.declaration_income > $1,800)
```

### Importe del mínimo por descendientes

```catala-metadata
declaration scope DescendantsAllowance2024:
  input accrual_date content date
  input descendants content list of Descendant2024
  internal allowance_generating_descendants content list of Descendant2024
  internal first_descendant content optional of Descendant2024
  internal second_descendant content optional of Descendant2024
  internal third_descendant content optional of Descendant2024
  internal following_descendants content list of Descendant2024
  internal first_descendant_died content boolean
  internal second_descendant_died content boolean
  internal third_descendant_died content boolean
  internal under_three_increases content list of money
  internal first_descendant_allowance content money
  internal second_descendant_allowance content money
  internal third_descendant_allowance content money
  internal first_descendant_share content integer
  internal second_descendant_share content integer
  internal third_descendant_share content integer
  internal first_descendant_prorated content decimal
  internal second_descendant_prorated content decimal
  internal third_descendant_prorated content decimal
  internal following_descendants_prorated content list of decimal
  output descendants_allowance content money
```

```catala
scope DescendantsAllowance2024:
  definition allowance_generating_descendants equals
    (output of AllowanceGeneratingDescendants2024 with {
      -- accrual_date: accrual_date
      -- descendants: descendants
    }).allowance_generating_descendants

  # El orden de la lista es el que aporta el llamador (ver nota 2 de la
  # cabecera): no hay criterio legal para el ordinal del art. 58.1.
  definition first_descendant equals
    List.nth_element of allowance_generating_descendants, 1

  definition second_descendant equals
    List.nth_element of allowance_generating_descendants, 2

  definition third_descendant equals
    List.nth_element of allowance_generating_descendants, 3

  definition following_descendants equals
    List.remove_first_element of
      (List.remove_first_element of
        (List.remove_first_element of allowance_generating_descendants))

  # Art. 58.2: aumento de 2.800 euros por cada descendiente menor de tres años.
  # El arreglo de la lista sigue el orden de los descendientes con derecho.
  # Por el descendiente fallecido la cuantía la fija el art. 61.4.ª, así que no
  # hay aumento; en la rama restante no hay fallecimiento y la fecha de
  # referencia es, por construcción, la de devengo (nota 4).
  definition under_three_increases equals
    map each d among allowance_generating_descendants to
      if d.death_date != Absent then $0
      else
        (if (output of Fiscal_types.CompletedAge with {
               -- birth_date: d.descendant_birth_date
               -- reference_date: accrual_date
             }).completed_age < 3
            or d.adoption_or_foster_care_increase_period
         then $2,800 else $0)

  definition first_descendant_died equals
    let slot equals first_descendant in
    match slot with pattern
    -- Absent: false
    -- Present content d: d.death_date != Absent

  definition second_descendant_died equals
    let slot equals second_descendant in
    match slot with pattern
    -- Absent: false
    -- Present content d: d.death_date != Absent

  definition third_descendant_died equals
    let slot equals third_descendant in
    match slot with pattern
    -- Absent: false
    -- Present content d: d.death_date != Absent

  label first_descendant_allowance_art_58_1
  definition first_descendant_allowance equals
    let slot_increase equals List.nth_element of under_three_increases, 1 in
    match slot_increase with pattern
    -- Absent: $0
    -- Present content increase: $2,400 + increase

  label first_descendant_death_allowance_art_61_4
  exception first_descendant_allowance_art_58_1
  definition first_descendant_allowance
  under condition first_descendant_died
  consequence equals $2,400

  label second_descendant_allowance_art_58_1
  definition second_descendant_allowance equals
    let slot_increase equals List.nth_element of under_three_increases, 2 in
    match slot_increase with pattern
    -- Absent: $0
    -- Present content increase: $2,700 + increase

  label second_descendant_death_allowance_art_61_4
  exception second_descendant_allowance_art_58_1
  definition second_descendant_allowance
  under condition second_descendant_died
  consequence equals $2,400

  label third_descendant_allowance_art_58_1
  definition third_descendant_allowance equals
    let slot_increase equals List.nth_element of under_three_increases, 3 in
    match slot_increase with pattern
    -- Absent: $0
    -- Present content increase: $4,000 + increase

  label third_descendant_death_allowance_art_61_4
  exception third_descendant_allowance_art_58_1
  definition third_descendant_allowance
  under condition third_descendant_died
  consequence equals $2,400

  label following_descendants_allowance_art_58_1
  definition following_descendants_prorated equals
    map each d among following_descendants to
      (let age_reference equals
         match d.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (decimal of ($4,500 + (if d.adoption_or_foster_care_increase_period
                                or (output of Fiscal_types.CompletedAge with {
                                      -- birth_date: d.descendant_birth_date
                                      -- reference_date: age_reference
                                    }).completed_age < 3
                              then $2,800 else $0)))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))

  # Art. 61.4.ª en el tramo «cuarto y siguientes».
  label following_descendants_death_allowance_art_61_4
  exception following_descendants_allowance_art_58_1
  definition following_descendants_prorated
  under condition
    exists d among following_descendants such that d.death_date != Absent
  consequence equals
    map each d among following_descendants to
      (let age_reference equals
         match d.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (decimal of (if d.death_date != Absent then $2,400
                    else
                      $4,500 + (if d.adoption_or_foster_care_increase_period
                                  or (output of Fiscal_types.CompletedAge with {
                                        -- birth_date: d.descendant_birth_date
                                        -- reference_date: age_reference
                                      }).completed_age < 3
                                then $2,800 else $0)))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))

  # Art. 61.1.ª: el número de contribuyentes con derecho se lee de cada persona
  # (`Descendant2024.taxpayers_sharing_minimum`, nota 3) y se acota a 1 para que
  # ningún prorrateo divida por cero.
  definition first_descendant_share equals
    let slot equals first_descendant in
    match slot with pattern
    -- Absent: 1
    -- Present content d: Integer.max of (d.taxpayers_sharing_minimum, 1)

  definition second_descendant_share equals
    let slot equals second_descendant in
    match slot with pattern
    -- Absent: 1
    -- Present content d: Integer.max of (d.taxpayers_sharing_minimum, 1)

  definition third_descendant_share equals
    let slot equals third_descendant in
    match slot with pattern
    -- Absent: 1
    -- Present content d: Integer.max of (d.taxpayers_sharing_minimum, 1)

  definition first_descendant_prorated equals
    (decimal of first_descendant_allowance) / (decimal of first_descendant_share)

  definition second_descendant_prorated equals
    (decimal of second_descendant_allowance) / (decimal of second_descendant_share)

  definition third_descendant_prorated equals
    (decimal of third_descendant_allowance) / (decimal of third_descendant_share)

  # Art. 61.1.ª: el prorrateo se hace por persona y la suma se lleva en `decimal`;
  # la conversión a `money` es única (ADR 003 §3.c.1). Dos ascendientes o
  # descendientes de 1.150 euros compartidos por tres contribuyentes suman
  # 766,67 euros (1.150 / 3 + 1.150 / 3 = 766,666…) y no los 766,66 de redondear
  # cada parte por separado.
  definition descendants_allowance equals
    $1.00 * (first_descendant_prorated
             + second_descendant_prorated
             + third_descendant_prorated
             + Decimal.sum of following_descendants_prorated)
```

## Artículo 59. Mínimo por ascendientes.

1\. El mínimo por ascendientes será de 1.150 euros anuales, por cada uno de ellos mayor de 65 años o con discapacidad cualquiera que sea su edad que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros.

Entre otros casos, se considerará que conviven con el contribuyente los ascendientes con discapacidad que, dependiendo del mismo, sean internados en centros especializados.

2\. Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 1.400 euros anuales.

La convivencia del art. 59.1 se concreta en el art. 61.5.ª: al menos la mitad del período impositivo o, si el ascendiente fallece antes, la mitad del período transcurrido hasta el fallecimiento. Por eso la estructura `Ascendant` aporta el período de convivencia y la fecha de fallecimiento, y la condición se calcula aquí.

```catala-metadata
declaration scope AllowanceGeneratingAscendants2024:
  input period_start content date
  input accrual_date content date
  input ascendants content list of Ascendant2024
  internal ascendants_meeting_art_59_1 content list of Ascendant2024
  internal ascendants_with_declaration_over_threshold content list of Ascendant2024
  internal has_declaration_over_threshold content boolean
  output allowance_generating_ascendants content list of Ascendant2024
```

```catala
scope AllowanceGeneratingAscendants2024:
  definition ascendants_meeting_art_59_1 equals
    list of a among ascendants such that
      (a.disability_level != None
        # Art. 61.3.ª y 61.4.ª: la edad se computa a la fecha de devengo y, si el
        # ascendiente ha fallecido, a la fecha de fallecimiento (nota 4): quien
        # muere a los 64 años no cumple los 65 el 31 de diciembre.
        or (let age_reference equals
              match a.death_date with pattern
              -- Absent: accrual_date
              -- Present content death_day: death_day
            in
            (output of Fiscal_types.CompletedAge with {
              -- birth_date: a.ascendant_birth_date
              -- reference_date: age_reference
            }).completed_age >= 65))
      and a.non_exempt_annual_income <= $8,000
      and (let reference_end equals
             match a.death_date with pattern
             -- Absent: accrual_date
             -- Present content death_day: death_day
           in
           let reference_period equals
             Period { -- begin: period_start -- end: reference_end } in
           let cohabitation_days equals
             let overlap equals
               Period.intersection of reference_period, a.cohabitation_period in
             match overlap with pattern
             -- Absent: 0 day
             -- Present content span: Period.duration of span
           in
           cohabitation_days + cohabitation_days
             >= Period.duration of reference_period)

  definition ascendants_with_declaration_over_threshold equals
    list of a among ascendants_meeting_art_59_1 such that
      a.files_declaration and a.declaration_income > $1,800

  definition has_declaration_over_threshold equals
    number of ascendants_with_declaration_over_threshold > 0

  label ascendants_generating_allowance_art_59_1
  definition allowance_generating_ascendants equals ascendants_meeting_art_59_1

  # Art. 61.2.ª: no procede el mínimo por ascendientes cuando el ascendiente
  # presenta declaración con rentas superiores a 1.800 euros.
  label declaration_over_1800_exclusion_art_61_2
  exception ascendants_generating_allowance_art_59_1
  definition allowance_generating_ascendants
  under condition has_declaration_over_threshold
  consequence equals
    list of a among ascendants_meeting_art_59_1 such that
      not (a.files_declaration and a.declaration_income > $1,800)
```

### Importe del mínimo por ascendientes

```catala-metadata
declaration scope AscendantsAllowance2024:
  input period_start content date
  input accrual_date content date
  input ascendants content list of Ascendant2024
  internal allowance_generating_ascendants content list of Ascendant2024
  internal ascendants_prorated_allowances content list of decimal
  output ascendants_allowance content money
```

```catala
scope AscendantsAllowance2024:
  definition allowance_generating_ascendants equals
    (output of AllowanceGeneratingAscendants2024 with {
      -- period_start: period_start
      -- accrual_date: accrual_date
      -- ascendants: ascendants
    }).allowance_generating_ascendants

  # Art. 61.1.ª: el prorrateo es por persona (`Ascendant2024.taxpayers_sharing_minimum`,
  # nota 3) y se lleva en `decimal` hasta la conversión final a `money`
  # (ADR 003 §3.c.1); el número se acota a 1 para no dividir por cero.
  label ascendants_allowance_art_59_1
  definition ascendants_prorated_allowances equals
    map each a among allowance_generating_ascendants to
      (let age_reference equals
         match a.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (decimal of ($1,150 + (if (output of Fiscal_types.CompletedAge with {
                                   -- birth_date: a.ascendant_birth_date
                                   -- reference_date: age_reference
                                 }).completed_age >= 75
                               then $1,400 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  # Art. 61.4.ª: por el ascendiente fallecido la cuantía es de 1.150 euros.
  label deceased_ascendant_allowance_art_61_4
  exception ascendants_allowance_art_59_1
  definition ascendants_prorated_allowances
  under condition
    exists a among allowance_generating_ascendants such that a.death_date != Absent
  consequence equals
    map each a among allowance_generating_ascendants to
      (let age_reference equals
         match a.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (decimal of (if a.death_date != Absent then $1,150
                    else
                      $1,150 + (if (output of Fiscal_types.CompletedAge with {
                                      -- birth_date: a.ascendant_birth_date
                                      -- reference_date: age_reference
                                    }).completed_age >= 75
                                  then $1,400 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  definition ascendants_allowance equals
    $1.00 * (Decimal.sum of ascendants_prorated_allowances)
```

## Artículo 60. Mínimo por discapacidad.

El mínimo por discapacidad será la suma del mínimo por discapacidad del contribuyente y del mínimo por discapacidad de ascendientes y descendientes.

1\. El mínimo por discapacidad del contribuyente será de 3.000 euros anuales cuando sea una persona con discapacidad y 9.000 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

2\. El mínimo por discapacidad de ascendientes o descendientes será de 3.000 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de esta Ley, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.000 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

3\. A los efectos de este Impuesto, tendrán la consideración de personas con discapacidad los contribuyentes que acrediten, en las condiciones que reglamentariamente se establezcan, un grado de discapacidad igual o superior al 33 por ciento.

En particular, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por ciento, cuando se trate de personas cuya incapacidad sea declarada judicialmente, aunque no alcance dicho grado.

El apartado 2 remite a los ascendientes y descendientes «que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59», así que este `scope` reutiliza los mismos `scope` de generación que el mínimo por descendientes y ascendientes. El aumento por gastos de asistencia del apartado 2 es por cada ascendiente o descendiente, no por el contribuyente, y por eso se calcula dentro del importe de cada persona.

```catala-metadata
declaration scope DisabilityAllowance2024:
  input period_start content date
  input accrual_date content date
  input contributor_disability_level content Fiscal_types.DisabilityLevel
  input contributor_requires_assistance_or_reduced_mobility content boolean
  input descendants content list of Descendant2024
  input ascendants content list of Ascendant2024
  internal contributor_disability_minimum content money
  internal contributor_assistance_expenses content money
  internal allowance_generating_descendants content list of Descendant2024
  internal allowance_generating_ascendants content list of Ascendant2024
  internal disability_descendants content list of Descendant2024
  internal disability_ascendants content list of Ascendant2024
  internal descendants_prorated_disability_amounts content list of decimal
  internal ascendants_prorated_disability_amounts content list of decimal
  output contributor_disability_allowance content money
  output descendants_disability_allowance content money
  output ascendants_disability_allowance content money
  output disability_allowance content money
```

```catala
scope DisabilityAllowance2024:
  label contributor_disability_minimum_base_art_60_1
  definition contributor_disability_minimum equals $0

  label contributor_disability_minimum_art_60_1
  exception contributor_disability_minimum_base_art_60_1
  definition contributor_disability_minimum
  under condition contributor_disability_level != None
  consequence equals $3,000

  label contributor_severe_disability_minimum_art_60_1
  exception contributor_disability_minimum_art_60_1
  definition contributor_disability_minimum
  under condition contributor_disability_level = AtLeast65
  consequence equals $9,000

  label contributor_assistance_expenses_base_art_60_1
  definition contributor_assistance_expenses equals $0

  # El aumento por gastos de asistencia presupone el mínimo por discapacidad
  # del art. 60.3: sin grado acreditado no hay persona con discapacidad.
  label contributor_assistance_expenses_art_60_1
  exception contributor_assistance_expenses_base_art_60_1
  definition contributor_assistance_expenses
  under condition
    contributor_disability_level != None
    and contributor_requires_assistance_or_reduced_mobility
  consequence equals $3,000

  label contributor_severe_disability_assistance_art_60_1
  exception contributor_assistance_expenses_art_60_1
  definition contributor_assistance_expenses
  under condition contributor_disability_level = AtLeast65
  consequence equals $3,000

  definition contributor_disability_allowance equals
    contributor_disability_minimum + contributor_assistance_expenses

  definition allowance_generating_descendants equals
    (output of AllowanceGeneratingDescendants2024 with {
      -- accrual_date: accrual_date
      -- descendants: descendants
    }).allowance_generating_descendants

  definition allowance_generating_ascendants equals
    (output of AllowanceGeneratingAscendants2024 with {
      -- period_start: period_start
      -- accrual_date: accrual_date
      -- ascendants: ascendants
    }).allowance_generating_ascendants

  definition disability_descendants equals
    list of d among allowance_generating_descendants such that
      d.disability_level != None

  definition disability_ascendants equals
    list of a among allowance_generating_ascendants such that
      a.disability_level != None

  definition descendants_prorated_disability_amounts equals
    map each d among disability_descendants to
      (decimal of ((if d.disability_level = AtLeast65 then $9,000 else $3,000)
                   + (if d.disability_level = AtLeast65
                         or d.requires_assistance_or_reduced_mobility
                      then $3,000 else $0)))
      / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))

  definition ascendants_prorated_disability_amounts equals
    map each a among disability_ascendants to
      (decimal of ((if a.disability_level = AtLeast65 then $9,000 else $3,000)
                   + (if a.disability_level = AtLeast65
                         or a.requires_assistance_or_reduced_mobility
                      then $3,000 else $0)))
      / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))

  # Art. 61.1.ª: el mínimo por discapacidad de los ascendientes y descendientes
  # se prorratea entre los contribuyentes con derecho a cada persona (nota 3) y
  # en `decimal` hasta la conversión final a `money` (ADR 003 §3.c.1); el del
  # contribuyente sobre sí mismo no se prorratea.
  definition descendants_disability_allowance equals
    $1.00 * (Decimal.sum of descendants_prorated_disability_amounts)

  definition ascendants_disability_allowance equals
    $1.00 * (Decimal.sum of ascendants_prorated_disability_amounts)

  definition disability_allowance equals
    contributor_disability_allowance
    + descendants_disability_allowance
    + ascendants_disability_allowance
```

## Artículo 61. Normas comunes para la aplicación del mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Para la determinación del importe de los mínimos a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, se tendrán en cuenta las siguientes normas:

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación del mínimo corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.

Las cinco normas se aplican así: la 1.ª, con el `taxpayers_sharing_minimum` de cada `Descendant` y de cada `Ascendant` (primer párrafo, prorrateo por persona) y fuera del alcance en el segundo párrafo; la 2.ª, con la exclusión del `scope` de generación de cada mínimo; la 3.ª, con `accrual_date` como fecha de referencia de `Fiscal_types.CompletedAge`, salvo para la persona fallecida, cuya edad se computa a la fecha de fallecimiento (nota 4); la 4.ª, con `death_date` y las excepciones de importe; la 5.ª, con el período de convivencia del `Ascendant`.
