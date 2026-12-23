> Module Andalucia_minimum_2024
> Using Fiscal_types
> Using Minimo_personal

# Ley 5/2021 (Andalucía) — Artículo 23 bis. Mínimo personal y familiar

Mínimo personal y familiar del gravamen autonómico andaluz: mínimo del contribuyente, por
descendientes, por ascendientes y por discapacidad, con las cuantías que el art. 23 bis de la Ley
5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma de Andalucía fija en lugar de
las de los arts. 57, 58, 59 y 60 de la Ley 35/2006 (LIRPF), que este módulo deja en manos de
`Minimo_personal`.

Texto literal copiado sin modificar de `sources/ccaa/2024/andalucia/BOE-A-2021-17915.md` (commit de legalize-es `5f44a09e7619ccf493e778542581978b8c21f0ca`, corte 31-12-2024).
Se omiten las notas de consolidación `<small>` que cierran el artículo —historial de la reforma que lo
introdujo—, igual que en los módulos de la Oleada 1: no forman parte del texto articulado.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** El art. 23 bis declara «incrementados» los mínimos de
   los arts. 57 a 60 LIRPF «que quedan fijados en los siguientes importes», y su apartado 1 remite a
   la regulación estatal del mínimo: los requisitos de derecho al mínimo —convivencia, rentas del
   descendiente, ventana de adopción o acogimiento del art. 58.2, ayuda de terceras personas de los
   arts. 60.1 y 60.2— siguen rigiendo sin cambios. Por eso este módulo no reclasifica a nadie: recibe
   de `Minimo_personal.AllowanceGeneratingDescendants` y `AllowanceGeneratingAscendants` (W1-11) las
   listas ya depuradas y solo cambia los importes.
2. **Edad.** Se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo del Impuesto
   (art. 61.3.ª LIRPF), y «edad superior a 65 años» y «superior a 75 años» del apartado 1.b) y «mayor
   de 75 años» del apartado 3.b) se aplican con 65 y 75 años cumplidos o más (ADR 002 y ADR 003
   §1.3). El llamador aporta fechas, no edades.
3. **Ordinal de los descendientes.** El art. 23 bis.Dos.a) numera primero, segundo, tercero y
   «cuarto y siguientes», pero no dice cómo se ordenan los descendientes: el orden es el de la lista
   que aporta el llamador, criterio ya fijado en la nota 2 de `Minimo_personal` para el art. 58.1,
   que tampoco lo establece.
4. **Descendiente o ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce
   el mínimo de los arts. 58 y 59: lo sustituye por una cuantía propia, 2.400 euros por el
   descendiente y 1.150 euros por el ascendiente. La Ley 5/2021 no fija cuantía andaluza propia para
   el fallecimiento, así que en el mínimo autonómico esas personas computan por la del art. 61.4.ª y
   no por el importe del art. 23 bis. Como lo que se sustituye es el importe de cada persona y no el
   de la lista, la sustitución se aplica con la condición explícita `death_date != Absent` de cada
   elemento (nota 8 de `Minimo_personal`), sin silenciar ningún conflicto con una condición negativa.
   El art. 61.4.ª no alcanza al mínimo por discapacidad del art. 60, que la ley separa de los mínimos
   por descendientes y por ascendientes.
5. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** El importe de cada descendiente y de cada
   ascendiente se divide entre los contribuyentes con derecho a esa persona concreta
   (`taxpayers_sharing_minimum`, nota 3 de `Minimo_personal`), la división y la suma se llevan en
   `decimal` y la conversión a `money` es única, con `$1.00 * …` (AGENTS.md §5.4 y ADR 003 §3.c.1 y
   §3.d.1). El mínimo del contribuyente y el de su propia discapacidad no se prorratean.
6. **Discapacidad (art. 60 LIRPF).** Ser persona con discapacidad es acreditar un grado igual o
   superior al 33 por ciento, que es exactamente `Fiscal_types.DisabilityLevel` distinto de `None`
   (art. 60.3); el umbral del 65 por ciento es el constructor `AtLeast65`. El aumento del art.
   23 bis.Cuatro.a).2.º y b).3.º reproduce la doble condición del párrafo segundo de los arts. 60.1 y
   60.2 —acreditar el 65 por ciento o, con un grado igual o superior al 33 por ciento, necesitar
   ayuda de terceras personas o movilidad reducida— y es por persona, no por el contribuyente.
7. **Listas vacías.** Sin descendientes ni ascendientes con derecho no hay mínimo que sumar: las dos
   listas de entrada pueden venir vacías y su mínimo es `$0`.
8. **Etiquetas y excepciones.** Las reglas que sustituyen un importe escalar del `scope` (el del
   contribuyente por edad y los dos de su discapacidad) se modelan con `label` y `exception`
   encadenadas en el orden del texto.

El mínimo personal y familiar autonómico es la suma de los cuatro mínimos, y la cierra la última
sección del módulo. Su diferencia con
`Minimo_personal.TotalPersonalAndFamilyAllowance.state_personal_and_family_allowance` es el incremento
o disminución del art. 56.3 LIRPF que aprueba la Comunidad Autónoma, y lo publica el ticket de cierre
`W2-AN-12` (`Andalucia_tax_liability`).


###### Artículo 23 bis. Mínimo personal y familiar.

De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementan los mínimos del contribuyente, por descendientes, por ascendientes y por discapacidad establecidos en los artículos 57, 58, 59 y 60 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, que quedan fijados en los siguientes importes:

1\. El mínimo del contribuyente regulado por el artículo 57 de la Ley 35/2006, de 28 de noviembre, será:

a) Con carácter general, 5.790 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.200 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

2\. El mínimo por descendientes regulado por el artículo 58 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

1.º 2.510 euros anuales por el primer descendiente.

2.º 2.820 euros anuales por el segundo descendiente.

3.º 4.170 euros anuales por el tercer descendiente.

4.º 4.700 euros anuales por el cuarto descendiente y siguientes.

b) Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.

3\. El mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre, será:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.200 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.460 euros anuales.

4\. El mínimo por discapacidad regulado en el artículo 60 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

1.º 3.130 euros anuales cuando el contribuyente sea una persona con discapacidad y de 9.390 euros anuales cuando el contribuyente acredite un grado de discapacidad igual o superior al 65 por ciento.

2.º En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.130 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

1.º 3.130 euros anuales por cada uno de los ascendientes o descendientes con discapacidad.

2.º 9.390 euros anuales por cada uno de los ascendientes o descendientes cuando acrediten un grado de discapacidad igual o superior al 65 por ciento.

3.º En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.130 euros anuales.

## Los cinco `scope` del ticket

```catala-metadata
declaration scope AndaluciaTaxpayerAllowance2024:
  # Arts. 57 y 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope AndaluciaDescendantsAllowance2024:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos de derecho al mínimo,
  # así que este módulo solo sustituye las cuantías del art. 23 bis.Dos.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Aumento del art. 23 bis.Dos.b): 2.920 euros cuando el descendiente es menor de tres
  # años o cuando se está en la ventana de adopción o acogimiento del art. 58.2, párrafo
  # segundo, de la LIRPF (el art. 23 bis sustituye cuantías, no supuestos).
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope AndaluciaAscendantsAllowance2024:
  # Arts. 59 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingAscendants, W1-11); las cuantías son las del art. 23 bis.Tres.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope AndaluciaDisabilityAllowance2024:
  # Art. 23 bis.Cuatro de la Ley 5/2021 y art. 60 LIRPF.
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

declaration scope AndaluciaPersonalAndFamilyAllowance2024:
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

## Artículo 23 bis.Uno. Mínimo del contribuyente

```catala
scope AndaluciaTaxpayerAllowance2024:
  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 23 bis.Uno.a): 5.790 euros anuales con carácter general.
  label general_allowance_art_23_bis_uno_a
  definition regional_taxpayer_personal_allowance equals $5,790

  # Art. 23 bis.Uno.b): «edad superior a 65 años» son 65 años cumplidos o más
  # (ADR 002 y ADR 003 §1.3): el mínimo se aumenta en 1.200 euros anuales.
  label over_65_increase_art_23_bis_uno_b
  exception general_allowance_art_23_bis_uno_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,790 + $1,200

  # Art. 23 bis.Uno.b), segundo inciso: si la edad es superior a 75 años, el mínimo
  # se aumenta «adicionalmente» en 1.460 euros anuales. El aumento no sustituye al
  # de los 65 años: se acumula sobre él.
  label over_75_additional_increase_art_23_bis_uno_b
  exception over_65_increase_art_23_bis_uno_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,790 + $1,200 + $1,460
```

## Artículo 23 bis.Dos. Mínimo por descendientes

El ordinal del art. 23 bis.Dos.a) se materializa recorriendo las posiciones 1 a *n* de la lista de
descendientes con derecho (nota 3 de la cabecera). `List.sequence of 1, (n + 1)` enumera los enteros
desde 1 hasta *n* —el extremo superior queda excluido—, de modo que una lista vacía da una lista
vacía y un único descendiente da la posición 1; los tests de la lista vacía, de uno, dos, tres,
cuatro y cinco descendientes fijan esa numeración.

```catala
scope AndaluciaDescendantsAllowance2024:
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
            ((if position = 1 then $2,510
              else if position = 2 then $2,820
              else if position = 3 then $4,170
              else $4,700)
             # Art. 23 bis.Dos.b): 2.920 euros si el descendiente es menor de tres años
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

## Artículo 23 bis.Tres. Mínimo por ascendientes

```catala
scope AndaluciaAscendantsAllowance2024:
  definition regional_ascendant_amounts equals
    map each a among allowance_generating_ascendants to
      # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
      # 1.150 euros anuales del art. 61.4.ª, que sustituye a la del art. 23 bis.Tres
      # porque la Ley 5/2021 no fija cuantía propia para el fallecimiento.
      (if a.death_date != Absent then $1,150
       else
         # Art. 23 bis.Tres.a) y b): 1.200 euros anuales y, cuando el ascendiente es
         # mayor de 75 años —75 cumplidos o más, ADR 003 §1.3—, 1.460 euros
         # adicionales. En esta rama no hay fallecimiento, así que la edad se computa
         # a la fecha de devengo (art. 61.3.ª).
         $1,200 + (if (output of Fiscal_types.CompletedAge with {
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

## Artículo 23 bis.Cuatro. Mínimo por discapacidad

```catala
scope AndaluciaDisabilityAllowance2024:
  # Art. 23 bis.Cuatro.a).1.º y arts. 60.1 y 60.3 LIRPF: 3.130 euros anuales cuando
  # el contribuyente es persona con discapacidad, que es acreditar un grado igual o
  # superior al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label contributor_disability_minimum_base_art_23_bis_cuatro
  definition contributor_disability_minimum equals $0

  label contributor_disability_minimum_art_23_bis_cuatro
  exception contributor_disability_minimum_base_art_23_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level != None
  consequence equals $3,130

  # Art. 23 bis.Cuatro.a).1.º, segunda cuantía: 9.390 euros cuando se acredita un
  # grado igual o superior al 65 por ciento.
  label contributor_severe_disability_minimum_art_23_bis_cuatro
  exception contributor_disability_minimum_art_23_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level = AtLeast65
  consequence equals $9,390

  # Art. 23 bis.Cuatro.a).2.º y art. 60.1, párrafo segundo LIRPF: el mínimo se
  # aumenta en 3.130 euros en concepto de gastos de asistencia. El aumento
  # presupone el mínimo por discapacidad: sin grado acreditado no hay persona con
  # discapacidad a la que la ley se lo conceda (art. 60.3).
  label contributor_assistance_expenses_base_art_23_bis_cuatro
  definition contributor_assistance_expenses equals $0

  label contributor_assistance_expenses_art_23_bis_cuatro
  exception contributor_assistance_expenses_base_art_23_bis_cuatro
  definition contributor_assistance_expenses
  under condition
    contributor_disability_level != None
    and contributor_requires_assistance_or_reduced_mobility
  consequence equals $3,130

  # Art. 60.1, párrafo segundo: el grado igual o superior al 65 por ciento concede
  # el aumento por sí solo. Es excepción de la regla anterior y no una segunda
  # etiqueta hermana, porque los dos supuestos pueden concurrir y el aumento es uno.
  label contributor_severe_disability_assistance_art_23_bis_cuatro
  exception contributor_assistance_expenses_art_23_bis_cuatro
  definition contributor_assistance_expenses
  under condition contributor_disability_level = AtLeast65
  consequence equals $3,130

  definition regional_contributor_disability_allowance equals
    contributor_disability_minimum + contributor_assistance_expenses

  # Art. 23 bis.Cuatro.b) y art. 60.2: solo generan el mínimo los ascendientes y
  # descendientes que sean personas con discapacidad (art. 60.3).
  definition disability_descendants equals
    list of d among allowance_generating_descendants such that
      d.disability_level != None

  definition disability_ascendants equals
    list of a among allowance_generating_ascendants such that
      a.disability_level != None

  # Art. 23 bis.Cuatro.b).1.º a 3.º: 3.130 euros por persona, 9.390 euros si acredita
  # el 65 por ciento y 3.130 euros más en concepto de gastos de asistencia, con la
  # doble condición del párrafo segundo de los arts. 60.1 y 60.2. El prorrateo del
  # art. 61.1.ª se lleva en `decimal` hasta el único redondeo final (ADR 003 §3.c.1).
  definition descendants_prorated_disability_amounts equals
    map each d among disability_descendants to
      (decimal of
        ((if d.disability_level = AtLeast65 then $9,390 else $3,130)
         + (if d.disability_level = AtLeast65
               or d.requires_assistance_or_reduced_mobility
            then $3,130 else $0)))
      / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))

  definition ascendants_prorated_disability_amounts equals
    map each a among disability_ascendants to
      (decimal of
        ((if a.disability_level = AtLeast65 then $9,390 else $3,130)
         + (if a.disability_level = AtLeast65
               or a.requires_assistance_or_reduced_mobility
            then $3,130 else $0)))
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
scope AndaluciaPersonalAndFamilyAllowance2024:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma del mínimo del
  # contribuyente y de los mínimos por descendientes, ascendientes y discapacidad,
  # aquí con las cuantías del art. 23 bis. Son cuatro importes legales ya redondeados:
  # la suma no arrastra ninguna cadena que redondear.
  label regional_personal_and_family_allowance_art_56_3
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance
```
