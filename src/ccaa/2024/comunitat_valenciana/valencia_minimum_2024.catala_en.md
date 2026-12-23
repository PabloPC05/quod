> Module Valencia_minimum_2024
> Using Fiscal_types
> Using Minimo_personal

# Ley 13/1997 (Comunitat Valenciana) — Artículo 2 bis. Mínimo personal y familiar

Mínimo personal y familiar del gravamen autonómico valenciano: mínimo del contribuyente, por
descendientes, por ascendientes y por discapacidad, con las cuantías que el art. 2 bis de la Ley
13/1997, de 23 de diciembre, por la que se regula el tramo autonómico del Impuesto sobre la Renta de
las Personas Físicas y restantes tributos cedidos, fija en lugar de las de los arts. 57, 58, 59 y 60
de la Ley 35/2006 (LIRPF), que este módulo deja en manos de `Minimo_personal`.

Texto literal copiado sin modificar de `sources/ccaa/2024/comunitat_valenciana/BOE-A-1998-8202.md` (commit de legalize-es `9438da57ca48edc887121c317529749c2e39eeae`, corte 31-12-2024).
`fe91e63d31181f172770bac1a8323c7060837d8b`). Se omite la nota de consolidación `<small>` que cierra
el artículo —el historial de la reforma del Decreto-ley 14/2022 que lo añadió—, igual que en los
módulos de la Oleada 1: no forma parte del texto articulado. El art. 2 bis no tiene redacción con
efectos 1 de enero de 2027: la nota «Téngase en cuenta» que este fichero publica afecta al art. 2
(la escala y su cuota íntegra), que no es de este ticket (`AGENTS.md` §5.10).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** El art. 2 bis «establece los importes» de los mínimos
   regulados en los arts. 57, 58, 59 y 60 LIRPF: los requisitos de derecho al mínimo —convivencia,
   rentas del descendiente y del ascendiente de los arts. 58.1 y 59.1, exclusión del art. 61.2.ª,
   ventana de adopción o acogimiento del art. 58.2, ayuda de terceras personas o movilidad reducida
   de los arts. 60.1 y 60.2— siguen rigiendo sin cambios. Por eso este módulo no reclasifica a
   nadie: recibe las listas ya depuradas de `Minimo_personal.AllowanceGeneratingDescendants` y
   `AllowanceGeneratingAscendants` (W1-11) y solo cambia los importes.
2. **Edad (art. 2 bis.1.b) y 2 bis.3.b)).** Se calcula con `Fiscal_types.CompletedAge` a la fecha de
   devengo del Impuesto (art. 61.3.ª LIRPF), y «edad superior a 65 años», «superior a 75 años» y
   «mayor de 75 años» se aplican con 65 y 75 años cumplidos o más (ADR 002, integrado en el ADR 003
   §1.3). El llamador aporta fechas de nacimiento, no edades.
3. **Ordinal de los descendientes (art. 2 bis.2.a)).** El artículo numera primero, segundo, tercero y
   «cuarto y siguientes», pero no dice cómo se ordenan los descendientes: el orden es el de la lista
   que aporta el llamador, criterio fijado en la nota 2 de `Minimo_personal` para el art. 58.1, que
   tampoco lo establece. Los tramos «cuarto y siguientes» comparten la misma cuantía, así que el
   reparto solo distingue las tres primeras posiciones.
4. **Aumento del art. 2 bis.2.b).** El aumento de 3.080 euros se aplica en los dos supuestos del
   art. 58.2 LIRPF: descendiente menor de tres años y ventana de adopción o acogimiento, sea cual
   sea la edad del menor (ADR 004 §5). «Menor de tres años» es `completed_age < 3` (ADR 003 §1.3).
5. **Descendiente o ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce
   el mínimo de los arts. 58 y 59: lo sustituye por una cuantía propia, 2.400 euros por el
   descendiente y 1.150 euros por el ascendiente. La Ley 13/1997 no fija cuantía valenciana propia
   para el fallecimiento, así que en el mínimo autonómico esas personas computan por la del
   art. 61.4.ª y no por el importe del art. 2 bis; la sustitución alcanza también al aumento del
   art. 2 bis.2.b) y al del art. 2 bis.3.b), porque el art. 61.4.ª fija «la cuantía» del mínimo de
   esa persona. Como lo que se sustituye es el importe de cada persona y no el de la lista, la
   sustitución se aplica con la condición explícita `death_date != Absent` de cada elemento (nota 8
   de `Minimo_personal`), sin condición negativa ni conflicto silenciado. El art. 61.4.ª no alcanza
   al mínimo por discapacidad del art. 60, que la ley separa de los mínimos por descendientes y por
   ascendientes: el familiar discapacitado fallecido computa su mínimo por discapacidad con el grado
   que tuviera a la fecha de fallecimiento.
6. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** El importe de cada descendiente y de cada
   ascendiente se divide entre los contribuyentes con derecho a esa persona concreta
   (`taxpayers_sharing_minimum`, nota 3 de `Minimo_personal`); la división y la suma se arrastran en
   `decimal` y la conversión a `money` es única, con `$1.00 * …` (`AGENTS.md` §5.4 y ADR 003 §3.c.1
   y §3.d.1). El divisor se acota con `Integer.max` a 1, que es la precondición del contrato y evita
   una división por cero. El mínimo del contribuyente y el de su propia discapacidad no se
   prorratean.
7. **Discapacidad (art. 2 bis.4 y art. 60 LIRPF).** Ser persona con discapacidad es acreditar un
   grado igual o superior al 33 por ciento, que es exactamente `Fiscal_types.DisabilityLevel`
   distinto de `None`, y el grado igual o superior al 65 por ciento es `AtLeast65`. Las tres
   cuantías del contribuyente y las tres de ascendientes y descendientes se transcriben tal cual:
   3.300 euros por persona, 9.900 euros con el grado del 65 por ciento —que **sustituye** a los
   3.300, porque su supuesto es el mismo contribuyente o familiar «con discapacidad» y además con
   ese grado— y 3.300 euros más «en concepto de gastos de asistencia» por el párrafo segundo de los
   arts. 60.1 y 60.2, aumento que el grado del 65 por ciento concede por sí solo y que, con un grado
   del 33 por ciento, exige acreditar ayuda de terceras personas o movilidad reducida. El aumento es
   uno solo: no se duplica cuando concurren el grado y la ayuda. El apartado 4 no rotula con letra el
   bloque del contribuyente —sus tres guiones carecen de letra— y reserva la «b)» para ascendientes y
   descendientes.
8. **Suma del art. 56.3 LIRPF.** El mínimo personal y familiar autonómico es la suma de los cuatro
   mínimos del art. 2 bis. Son cuatro importes legales ya redondeados por su `scope`, de modo que la
   suma no arrastra ninguna cadena que redondear y se publica como
   `regional_personal_and_family_allowance`.


###### Artículo 2 bis. Mínimo personal y familiar.

1\. Se establecen los siguientes importes para el mínimo del contribuyente regulado en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros anuales; si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.540 euros anuales.

2\. Se establecen los siguientes importes para el mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

– 2.640 euros anuales por el primer descendiente.

– 2.970 euros anuales por el segundo.

– 4.400 euros anuales por el tercero.

– 4.950 euros anuales por el cuarto y siguientes.

b) En el supuesto contemplado en el apartado 2 del artículo 58 de la Ley 35/2006, de 28 de noviembre, el mínimo a que se refiere el apartado a anterior se aumentará en 3.080 euros anuales.

3\. Se establecen los siguientes importes para el mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.265 euros anuales.

b) En el supuesto previsto en el apartado 2 del artículo 59 de la Ley 35/2006, de 28 de noviembre, el mínimo a que se refiere el apartado a anterior se aumentará en 1.540 euros anuales.

4\. Se establecen los siguientes importes para el mínimo por discapacidad regulado en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

– 3.300 euros anuales cuando el contribuyente sea una persona con discapacidad.

– 9.900 euros anuales cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %.

– En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.300 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

– 3.300 euros anuales por ascendientes o descendientes con discapacidad.

– 9.900 euros anuales cuando los ascendientes o descendientes sean personas con discapacidad y acrediten un grado de discapacidad igual o superior al 65 %.

– En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.300 euros anuales.

## Los cinco `scope` del ticket

```catala-metadata
declaration scope ValenciaTaxpayerAllowance2024:
  # Art. 2 bis.1.a): «El mínimo del contribuyente será, con carácter general, de 6.105 euros
  # anuales». Art. 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  # Art. 2 bis.1.b): «Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se
  # aumentará en 1.265 euros anuales; si la edad es superior a 75 años, el mínimo se aumentará
  # adicionalmente en 1.540 euros anuales».
  output regional_taxpayer_personal_allowance content money

declaration scope ValenciaDescendantsAllowance2024:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal (AllowanceGenerating
  # Descendants, W1-11) con los requisitos de derecho al mínimo; este módulo solo sustituye las
  # cuantías del art. 2 bis.2: «2.640 euros anuales por el primer descendiente», «2.970 euros
  # anuales por el segundo», «4.400 euros anuales por el tercero», «4.950 euros anuales por el
  # cuarto y siguientes», y el aumento de 3.080 euros del art. 58.2.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope ValenciaAscendantsAllowance2024:
  # Art. 2 bis.3: 1.265 euros anuales y aumento de 1.540 euros del art. 59.2 LIRPF. La lista
  # llega depurada por Minimo_personal (AllowanceGeneratingAscendants, W1-11).
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope ValenciaDisabilityAllowance2024:
  # Art. 2 bis.4: «3.300 euros anuales cuando el contribuyente sea una persona con discapacidad»,
  # «9.900 euros anuales cuando ... acredite un grado de discapacidad igual o superior al 65 %»,
  # el aumento de 3.300 euros del párrafo segundo del art. 60.1 LIRPF y las mismas cuantías para
  # ascendientes y descendientes del art. 60.2.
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

declaration scope ValenciaPersonalAndFamilyAllowance2024:
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico = contribuyente + descendientes +
  # ascendientes + discapacidad, con los importes del art. 2 bis.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

## Artículo 2 bis.1. Mínimo del contribuyente

```catala
scope ValenciaTaxpayerAllowance2024:
  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 2 bis.1.a): 6.105 euros anuales con carácter general.
  label general_allowance_art_2_bis_uno_a
  definition regional_taxpayer_personal_allowance equals $6,105

  # Art. 2 bis.1.b): «edad superior a 65 años» son 65 años cumplidos o más
  # (ADR 002 y ADR 003 §1.3): el mínimo se aumenta en 1.265 euros anuales.
  label over_65_increase_art_2_bis_uno_b
  exception general_allowance_art_2_bis_uno_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $6,105 + $1,265

  # Art. 2 bis.1.b), segundo inciso: si la edad es superior a 75 años, el mínimo
  # se aumenta «adicionalmente» en 1.540 euros anuales. El aumento no sustituye al
  # de los 65 años: se acumula sobre él. 6.105 + 1.265 + 1.540 = 8.910.
  label over_75_additional_increase_art_2_bis_uno_b
  exception over_65_increase_art_2_bis_uno_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $6,105 + $1,265 + $1,540
```

## Artículo 2 bis.2. Mínimo por descendientes

El ordinal del art. 2 bis.2.a) se materializa recorriendo las posiciones 1 a *n* de la lista de
descendientes con derecho (nota 3 de la cabecera). `List.sequence of 1, (n + 1)` enumera los enteros
desde 1 hasta *n* —el extremo superior queda excluido en Catala 1.3.2, de modo que una lista vacía da
una lista vacía y un único descendiente da la posición 1—; los tests de la lista vacía y de uno a
cinco descendientes fijan esa numeración.

```catala
scope ValenciaDescendantsAllowance2024:
  definition regional_descendant_amounts equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_descendants, position in
       match slot with pattern
       # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y
       # solo cierra el tipo del `optional`.
       -- Absent: $0
       -- Present content d:
         # Art. 61.4.ª y ADR 004 §4: por el descendiente fallecido la cuantía es la
         # de 2.400 euros anuales, que sustituye a la del art. 2 bis.2 y a su
         # aumento, porque la Ley 13/1997 no fija cuantía propia para el
         # fallecimiento.
         (if d.death_date != Absent then $2,400
          else
            ((if position = 1 then $2,640
              else if position = 2 then $2,970
              else if position = 3 then $4,400
              else $4,950)
             # Art. 2 bis.2.b) y art. 58.2 LIRPF: 3.080 euros si el descendiente
             # es menor de tres años o si está en la ventana de adopción o
             # acogimiento (ADR 004 §5). En esta rama no hay fallecimiento, así
             # que la fecha de referencia de la edad es la de devengo (art. 61.3.ª).
             + (if d.adoption_or_foster_care_increase_period
                   or (output of Fiscal_types.CompletedAge with {
                         -- birth_date: d.descendant_birth_date
                         -- reference_date: accrual_date
                       }).completed_age < 3
                then $3,080 else $0))))

  # Art. 61.1.ª: el prorrateo es por persona, con el número de contribuyentes con
  # derecho a esa persona concreta (nota 3 de Minimo_personal), acotado a 1 para
  # que una entrada fuera de contrato no divida por cero. La división y la suma se
  # arrastran en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1).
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

## Artículo 2 bis.3. Mínimo por ascendientes

```catala
scope ValenciaAscendantsAllowance2024:
  definition regional_ascendant_amounts equals
    map each a among allowance_generating_ascendants to
      # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
      # 1.150 euros anuales del art. 61.4.ª, que sustituye a la del art. 2 bis.3 y a
      # su aumento, porque la Ley 13/1997 no fija cuantía propia para el
      # fallecimiento.
      (if a.death_date != Absent then $1,150
       else
         # Art. 2 bis.3.a) y b): 1.265 euros anuales y, cuando el ascendiente es
         # mayor de 75 años —75 cumplidos o más, ADR 003 §1.3—, 1.540 euros
         # adicionales. En esta rama no hay fallecimiento, así que la edad se
         # computa a la fecha de devengo (art. 61.3.ª).
         $1,265 + (if (output of Fiscal_types.CompletedAge with {
                          -- birth_date: a.ascendant_birth_date
                          -- reference_date: accrual_date
                        }).completed_age >= 75
                     then $1,540 else $0))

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

## Artículo 2 bis.4. Mínimo por discapacidad

```catala
scope ValenciaDisabilityAllowance2024:
  # Art. 2 bis.4, primer guion, y art. 60.1 LIRPF: 3.300 euros anuales cuando el
  # contribuyente sea una persona con discapacidad. Ser persona con discapacidad es
  # acreditar un grado igual o superior al 33 por ciento (art. 60.3), que es
  # `DisabilityLevel` distinto de `None`.
  label contributor_disability_minimum_base_art_2_bis_cuatro
  definition contributor_disability_minimum equals $0

  label contributor_disability_minimum_art_2_bis_cuatro
  exception contributor_disability_minimum_base_art_2_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level != None
  consequence equals $3,300

  # Art. 2 bis.4, segundo guion: 9.900 euros anuales cuando acredite un grado igual
  # o superior al 65 por ciento. Es excepción del anterior y no un importe que se
  # sume: la ley describe un solo mínimo por discapacidad del contribuyente con dos
  # cuantías alternativas.
  label contributor_severe_disability_minimum_art_2_bis_cuatro
  exception contributor_disability_minimum_art_2_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level = AtLeast65
  consequence equals $9,900

  label contributor_assistance_expenses_base_art_2_bis_cuatro
  definition contributor_assistance_expenses equals $0

  # Art. 2 bis.4, tercer guion, y art. 60.1, párrafo segundo, LIRPF: el aumento «en
  # concepto de gastos de asistencia» de 3.300 euros presupone el mínimo por
  # discapacidad del art. 60.3 (sin grado acreditado no hay persona con
  # discapacidad) y exige acreditar ayuda de terceras personas o movilidad
  # reducida.
  label contributor_assistance_expenses_art_2_bis_cuatro
  exception contributor_assistance_expenses_base_art_2_bis_cuatro
  definition contributor_assistance_expenses
  under condition
    contributor_disability_level != None
    and contributor_requires_assistance_or_reduced_mobility
  consequence equals $3,300

  # Art. 60.1, párrafo segundo: el grado igual o superior al 65 por ciento concede
  # el aumento por sí solo. Es excepción de la regla anterior y no una segunda
  # etiqueta hermana, porque los dos supuestos pueden concurrir y el aumento es uno
  # solo: no se duplica cuando el contribuyente acredita además la ayuda.
  label contributor_severe_disability_assistance_art_2_bis_cuatro
  exception contributor_assistance_expenses_art_2_bis_cuatro
  definition contributor_assistance_expenses
  under condition contributor_disability_level = AtLeast65
  consequence equals $3,300

  definition regional_contributor_disability_allowance equals
    contributor_disability_minimum + contributor_assistance_expenses

  # Art. 2 bis.4.b) y art. 60.2: solo generan el mínimo los ascendientes y
  # descendientes que sean personas con discapacidad (art. 60.3). La lista llega ya
  # depurada por Minimo_personal, de modo que aquí solo se filtra el grado.
  definition disability_descendants equals
    list of d among allowance_generating_descendants such that
      d.disability_level != None

  definition disability_ascendants equals
    list of a among allowance_generating_ascendants such that
      a.disability_level != None

  # Art. 2 bis.4.b), guiones primero a tercero, y art. 60.2 LIRPF: 3.300 euros por
  # persona, 9.900 euros cuando acredite el grado igual o superior al 65 por ciento
  # —cuantía que sustituye a la anterior— y 3.300 euros más en concepto de gastos de
  # asistencia, con la doble condición del párrafo segundo del art. 60.2 (el grado
  # del 65 por ciento la concede por sí solo; con el 33 por ciento hace falta
  # acreditar la ayuda). El prorrateo del art. 61.1.ª se lleva en `decimal` hasta el
  # único redondeo final (ADR 003 §3.c.1), con el divisor acotado a 1.
  definition descendants_prorated_disability_amounts equals
    map each d among disability_descendants to
      (decimal of
        ((if d.disability_level = AtLeast65 then $9,900 else $3,300)
         + (if d.disability_level = AtLeast65
               or d.requires_assistance_or_reduced_mobility
            then $3,300 else $0)))
      / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))

  definition ascendants_prorated_disability_amounts equals
    map each a among disability_ascendants to
      (decimal of
        ((if a.disability_level = AtLeast65 then $9,900 else $3,300)
         + (if a.disability_level = AtLeast65
               or a.requires_assistance_or_reduced_mobility
            then $3,300 else $0)))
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
scope ValenciaPersonalAndFamilyAllowance2024:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma del mínimo del
  # contribuyente y de los mínimos por descendientes, ascendientes y discapacidad,
  # aquí con las cuantías del art. 2 bis. Son cuatro importes legales ya redondeados:
  # la suma no arrastra ninguna cadena que redondear.
  label regional_personal_and_family_allowance_art_56_3
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance
```
