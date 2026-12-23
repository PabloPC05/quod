> Module Galicia_minimum_2022
> Using Fiscal_types
> Using Minimo_personal

# Galicia 2022 — mínimos personales y familiares autonómicos

Texto legal literal copiado de `sources/ccaa/2022/galicia/BOE-A-2011-18161.md`. La redacción incorporada por la reforma indicada en la fuente tiene efectos desde el 1 de enero de 2022.

## Artículo 4 bis. Mínimo personal y familiar.

Las cuantías correspondientes a los mínimos del contribuyente, por descendientes, por ascendientes y por discapacidad establecidos en los artículos 57, 58, 59 y 60 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas, y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, quedan fijadas en los siguientes importes:

1\. El mínimo del contribuyente regulado por el artículo 57 de la Ley 35/2006, de 28 de noviembre, será:

a) Con carácter general, 5.789 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.199 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

2\. El mínimo por descendientes regulado por el artículo 58 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

1.º 2.503 euros anuales por el primer descendiente.

2.º 2.816 euros anuales por el segundo descendiente.

3.º 4.172 euros anuales por el tercer descendiente.

4.º 4.694 euros anuales por el cuarto descendiente y siguientes.

b) Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.

3\. El mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre, será:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.199 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.460 euros anuales.

4\. El mínimo por discapacidad regulado en el artículo 60 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

1.º 3.129 euros anuales cuando el contribuyente sea una persona con discapacidad y 9.387 euros anuales cuando el contribuyente acredite un grado de discapacidad igual o superior al 65 %.

2.º En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.129 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

1.º 3.129 euros anuales por cada uno de los ascendientes o descendientes con discapacidad.

2.º 9.387 euros anuales por cada uno de los ascendientes o descendientes cuando acrediten un grado de discapacidad igual o superior al 65 %.

3.º En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.129 euros anuales.

```catala-metadata
declaration scope GaliciaTaxpayerAllowance2022:
  # Art. 4 bis.Uno del Decreto Legislativo 1/2011 y art. 61.3.ª LIRPF: la edad se
  # determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope GaliciaDescendantsAllowance2022:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos de derecho al mínimo,
  # así que este módulo solo sustituye las cuantías del art. 4 bis.Dos.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Aumento del art. 4 bis.Dos.b): 2.920 euros cuando el descendiente es menor de tres
  # años o cuando se está en la ventana de adopción o acogimiento del art. 58.2, párrafo
  # segundo (el art. 4 bis sustituye cuantías, no supuestos).
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope GaliciaAscendantsAllowance2022:
  # Arts. 59 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingAscendants, W1-11); las cuantías son las del art. 4 bis.Tres.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope GaliciaDisabilityAllowance2022:
  # Art. 4 bis.Cuatro del Decreto Legislativo 1/2011 y art. 60 LIRPF.
  input contributor_disability_level content Fiscal_types.DisabilityLevel
  input contributor_requires_assistance_or_reduced_mobility content boolean
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal contributor_disability_minimum content money
  internal contributor_assistance_expenses content money
  internal disability_descendants content list of Minimo_personal.Descendant
  internal disability_ascendants content list of Minimo_personal.Ascendant
  internal descendants_prorated_disability_amounts content list of decimal
  internal ascendants_prorated_disability_amounts content list of decimal
  output regional_contributor_disability_allowance content money
  output regional_descendants_disability_allowance content money
  output regional_ascendants_disability_allowance content money
  output regional_disability_allowance content money

declaration scope GaliciaPersonalAndFamilyAllowance2022:
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

## Artículo 4 bis.Uno. Mínimo del contribuyente

```catala
scope GaliciaTaxpayerAllowance2022:
  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 4 bis.Uno.a): 5.789 euros anuales con carácter general.
  label general_allowance_art_4_bis_uno_a
  definition regional_taxpayer_personal_allowance equals $5,789

  # Art. 4 bis.Uno.b): «edad superior a 65 años» son 65 años cumplidos o más
  # (ADR 002 y ADR 003 §1.3): el mínimo se aumenta en 1.199 euros anuales.
  label over_65_increase_art_4_bis_uno_b
  exception general_allowance_art_4_bis_uno_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,789 + $1,199

  # Art. 4 bis.Uno.b), segundo inciso: si la edad es superior a 75 años, el mínimo
  # se aumenta «adicionalmente» en 1.460 euros anuales. El aumento no sustituye al
  # de los 65 años: se acumula sobre él.
  label over_75_additional_increase_art_4_bis_uno_b
  exception over_65_increase_art_4_bis_uno_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,789 + $1,199 + $1,460
```

## Artículo 4 bis.Dos. Mínimo por descendientes

El ordinal del art. 4 bis.Dos.a) se materializa recorriendo las posiciones 1 a *n* de la lista de
descendientes con derecho (nota 3 de la cabecera). `List.sequence of 1, (n + 1)` enumera los enteros
desde 1 hasta *n* —el extremo superior queda excluido—, de modo que una lista vacía da una lista
vacía y un único descendiente da la posición 1; los tests de la lista vacía, de uno, dos, tres,
cuatro y cinco descendientes fijan esa numeración.

```catala
scope GaliciaDescendantsAllowance2022:
  definition regional_descendant_amounts equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_descendants, position in
       match slot with pattern
       # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y
       # solo cierra el tipo del `optional`.
       -- Absent: $0
       -- Present content d:
         (if d.death_date != Absent then $2,400
          else
            ((if position = 1 then $2,503
              else if position = 2 then $2,816
              else if position = 3 then $4,172
              else $4,694)
             # Art. 4 bis.Dos.b): 2.920 euros si el descendiente es menor de tres años
             # o si está en la ventana de adopción o acogimiento del art. 58.2, párrafo
             # segundo. En esta rama no hay fallecimiento, así que la fecha de
             # referencia de la edad es, por construcción, la de devengo.
             + (if d.adoption_or_foster_care_increase_period
                   or (output of Fiscal_types.CompletedAge with {
                         -- birth_date: d.descendant_birth_date
                         -- reference_date: accrual_date
                       }).completed_age < 3
                then $2,920 else $0))))

  # Art. 61.1.ª: el prorrateo se hace por persona, con el número de contribuyentes
  # con derecho a esa persona concreta (nota 3 de Minimo_personal), y se acota a 1
  # para que una entrada fuera de contrato no divida por cero. La división y la suma
  # se arrastran en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1).
  definition regional_descendants_prorated_amounts equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_descendants, position in
       let amount_slot equals List.nth_element of regional_descendant_amounts, position in
       match slot with pattern
       -- Absent: 0.0
       -- Present content d:
         (match amount_slot with pattern
          -- Absent: 0.0
          -- Present content amount:
            (decimal of amount)
            / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))))

  definition regional_descendants_allowance equals
    $1.00 * (Decimal.sum of regional_descendants_prorated_amounts)
```

## Artículo 4 bis.Tres. Mínimo por ascendientes

```catala
scope GaliciaAscendantsAllowance2022:
  definition regional_ascendant_amounts equals
    map each a among allowance_generating_ascendants to
      # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
      # 1.150 euros anuales del art. 61.4.ª, que sustituye a la del art. 4 bis.Tres
      # porque la ley gallega no fija cuantía propia para el fallecimiento.
      (if a.death_date != Absent then $1,150
       else
         # Art. 4 bis.Tres.a) y b): 1.199 euros anuales y, cuando el ascendiente es
         # mayor de 75 años —75 cumplidos o más, ADR 003 §1.3—, 1.460 euros
         # adicionales. En esta rama no hay fallecimiento, así que la edad se computa
         # a la fecha de devengo (art. 61.3.ª).
         $1,199 + (if (output of Fiscal_types.CompletedAge with {
                          -- birth_date: a.ascendant_birth_date
                          -- reference_date: accrual_date
                        }).completed_age >= 75
                     then $1,460 else $0))

  # Art. 61.1.ª: prorrateo por persona en `decimal`, con un único redondeo final
  # (ADR 003 §3.c.1) y el divisor acotado a 1. El importe de cada persona se lee de
  # la lista anterior por su posición, igual que en el mínimo por descendientes.
  definition regional_ascendants_prorated_amounts equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_ascendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_ascendants, position in
       let amount_slot equals List.nth_element of regional_ascendant_amounts, position in
       match slot with pattern
       -- Absent: 0.0
       -- Present content a:
         (match amount_slot with pattern
          -- Absent: 0.0
          -- Present content amount:
            (decimal of amount)
            / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))))

  definition regional_ascendants_allowance equals
    $1.00 * (Decimal.sum of regional_ascendants_prorated_amounts)
```

## Artículo 4 bis.Cuatro. Mínimo por discapacidad

```catala
scope GaliciaDisabilityAllowance2022:
  # Art. 4 bis.Cuatro.a).1.º y art. 60.1 y 60.3 LIRPF: 3.129 euros anuales cuando el
  # contribuyente es persona con discapacidad, que es acreditar un grado igual o
  # superior al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label contributor_disability_minimum_base_art_4_bis_cuatro
  definition contributor_disability_minimum equals $0

  label contributor_disability_minimum_art_4_bis_cuatro
  exception contributor_disability_minimum_base_art_4_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level != None
  consequence equals $3,129

  # Art. 4 bis.Cuatro.a).1.º, segunda cuantía: 9.387 euros cuando se acredita un
  # grado igual o superior al 65 por ciento.
  label contributor_severe_disability_minimum_art_4_bis_cuatro
  exception contributor_disability_minimum_art_4_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level = AtLeast65
  consequence equals $9,387

  # Art. 4 bis.Cuatro.a).2.º y art. 60.1, párrafo segundo LIRPF: el mínimo se
  # aumenta en 3.129 euros en concepto de gastos de asistencia. El aumento
  # presupone el mínimo por discapacidad: sin grado acreditado no hay persona con
  # discapacidad a la que la ley se lo conceda (art. 60.3).
  label contributor_assistance_expenses_base_art_4_bis_cuatro
  definition contributor_assistance_expenses equals $0

  label contributor_assistance_expenses_art_4_bis_cuatro
  exception contributor_assistance_expenses_base_art_4_bis_cuatro
  definition contributor_assistance_expenses
  under condition
    contributor_disability_level != None
    and contributor_requires_assistance_or_reduced_mobility
  consequence equals $3,129

  label contributor_severe_disability_assistance_art_4_bis_cuatro
  exception contributor_assistance_expenses_art_4_bis_cuatro
  definition contributor_assistance_expenses
  under condition contributor_disability_level = AtLeast65
  consequence equals $3,129

  definition regional_contributor_disability_allowance equals
    contributor_disability_minimum + contributor_assistance_expenses

  # Art. 4 bis.Cuatro.b) y art. 60.2: solo generan el mínimo los ascendientes y
  # descendientes que sean personas con discapacidad (art. 60.3).
  definition disability_descendants equals
    list of d among allowance_generating_descendants such that
      d.disability_level != None

  definition disability_ascendants equals
    list of a among allowance_generating_ascendants such that
      a.disability_level != None

  # Art. 4 bis.Cuatro.b).1.º a 3.º: 3.129 euros por persona, 9.387 euros si acredita
  # el 65 por ciento y 3.129 euros más en concepto de gastos de asistencia, con la
  # doble condición del art. 60.2, párrafo segundo. El prorrateo del art. 61.1.ª se
  # lleva en `decimal` hasta el único redondeo final (ADR 003 §3.c.1).
  definition descendants_prorated_disability_amounts equals
    map each d among disability_descendants to
      (decimal of
        ((if d.disability_level = AtLeast65 then $9,387 else $3,129)
         + (if d.disability_level = AtLeast65
               or d.requires_assistance_or_reduced_mobility
            then $3,129 else $0)))
      / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))

  definition ascendants_prorated_disability_amounts equals
    map each a among disability_ascendants to
      (decimal of
        ((if a.disability_level = AtLeast65 then $9,387 else $3,129)
         + (if a.disability_level = AtLeast65
               or a.requires_assistance_or_reduced_mobility
            then $3,129 else $0)))
      / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))

  definition regional_descendants_disability_allowance equals
    $1.00 * (Decimal.sum of descendants_prorated_disability_amounts)

  definition regional_ascendants_disability_allowance equals
    $1.00 * (Decimal.sum of ascendants_prorated_disability_amounts)

  # El mínimo por discapacidad es la suma del del contribuyente y de los de sus
  # ascendientes y descendientes (art. 60, párrafo primero, LIRPF); el del
  # contribuyente no se prorratea (art. 61.1.ª).
  definition regional_disability_allowance equals
    regional_contributor_disability_allowance
    + regional_descendants_disability_allowance
    + regional_ascendants_disability_allowance
```

## Artículo 56.3 LIRPF. Mínimo personal y familiar autonómico

```catala
scope GaliciaPersonalAndFamilyAllowance2022:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma del mínimo del
  # contribuyente y de los mínimos por descendientes, ascendientes y discapacidad,
  # aquí con las cuantías del art. 4 bis. Son cuatro importes legales ya redondeados:
  # la suma no arrastra ninguna cadena que redondear.
  label regional_personal_and_family_allowance_art_56_3
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance
```
