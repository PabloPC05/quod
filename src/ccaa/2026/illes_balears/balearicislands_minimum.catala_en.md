> Module BalearicIslands_minimum
> Using Fiscal_types
> Using Minimo_personal

# Decreto Legislativo 1/2014 (Illes Balears) — Artículo 2. Incremento del mínimo personal y familiar

Mínimo personal y familiar del gravamen autonómico de las Illes Balears: mínimo del contribuyente,
por descendientes, por ascendientes y por discapacidad, con las cuantías que el art. 2 del texto
refundido de la Comunidad Autónoma de las Illes Balears incrementa en un 10 % sobre las de los
arts. 57 a 60 de la Ley 35/2006 (LIRPF), que este módulo deja en manos de `Minimo_personal`.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`
(`BOE-A-2014-6925`, commit `7662a9e5c3e3b2220359bd58185c68a1ce678915`, fijado en el
`sources/MANIFEST.json`), líneas 222 a 241. Se transcribe la redacción vigente en 2026 y el cuerpo
del artículo se copia íntegro; se omiten las tres notas `<small>` de consolidación del bloque
—historial de las reformas que lo introdujeron y modificaron—, igual que en los módulos de Galicia y
de Madrid, porque no forman parte del texto articulado y porque el prefijo `>` con que el BOE las
marca lo interpreta el léxico de Catala como una línea de código y rompe el análisis del módulo.

El artículo no fija cuantías: ordena incrementar en un 10 % un elenco cerrado de mínimos estatales.
Los importes autonómicos se obtienen de las cuantías de la LIRPF y el incremento solo alcanza a los
cuatro supuestos enumerados. Decisiones de modelado que la letra del artículo no cierra y que se
aplican aquí:

1. **Se incrementan cuantías, no supuestos.** El art. 2 actúa sobre «los importes correspondientes a
   los mínimos», así que los requisitos de derecho al mínimo —convivencia, rentas del descendiente y
   del ascendiente, ventana de adopción o acogimiento del art. 58.2, ayuda de terceras personas de
   los arts. 60.1 y 60.2— siguen rigiendo sin cambios. Por eso este módulo no reclasifica a nadie:
   recibe de `Minimo_personal.AllowanceGeneratingDescendants` y `AllowanceGeneratingAscendants`
   (W1-11) las listas ya depuradas y solo cambia los importes.
2. **El mínimo general del contribuyente no se incrementa.** La enumeración del art. 2 es cerrada
   («siguientes:») y su letra a) nombra solo «el mínimo del contribuyente mayor de sesenta y cinco
   años y mayor de setenta y cinco años»; el mínimo general del art. 57.1 LIRPF se queda en 5.550
   euros y el 10 % alcanza únicamente a los aumentos de 65 y 75 años. La página del Manual de la
   AEAT dedicada a Illes Balears dice 6.105 euros «por importe del mínimo por contribuyente
   general» y el cuadro comparativo del mismo Manual dice 5.550 «en general»: la contradicción la
   resuelve el texto fijado y la resuelve en el sentido de 5.550 euros
   (`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4, que además documenta que 6.105 euros es
   el mínimo general de Asturias y el resultado de 5.550 × 1,1).
3. **Edad.** Se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo del Impuesto
   (art. 61.3.ª LIRPF) y «mayor de sesenta y cinco años» y «mayor de setenta y cinco años» se aplican
   con 65 y 75 años cumplidos o más (ADR 002 y ADR 003 §1.3). El llamador aporta fechas, no edades.
4. **Ordinal de los descendientes.** El art. 2.b) numera segundo, tercero y «cuarto y siguientes»,
   pero no dice cómo se ordenan los descendientes: el orden es el de la lista que aporta el
   llamador, criterio ya fijado en la nota 2 de `Minimo_personal` para el art. 58.1, que tampoco lo
   establece. El primer descendiente y el aumento por menor de tres años no están en la enumeración
   del art. 2 y conservan la cuantía estatal de 2.400 y 2.800 euros.
5. **Descendiente o ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce
   el mínimo de los arts. 58 y 59: lo sustituye por una cuantía propia, 2.400 euros por el
   descendiente y 1.150 euros por el ascendiente. La ley balear no fija cuantía autonómica para el
   fallecimiento y el art. 2 no la enumera, así que en el mínimo autonómico esas personas computan
   por la del art. 61.4.ª y no por el importe incrementado. Como lo que se sustituye es el importe de
   cada persona y no el de la lista, la sustitución se aplica con la condición explícita
   `death_date != Absent` de cada elemento (nota 8 de `Minimo_personal`), sin silenciar ningún
   conflicto con una condición negativa.
6. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** El importe de cada descendiente y de cada
   ascendiente se divide entre los contribuyentes con derecho a esa persona concreta
   (`taxpayers_sharing_minimum`, nota 3 de `Minimo_personal`); la división y la suma se llevan en
   `decimal` y la conversión a `money` es única, con `$1.00 * …` (AGENTS.md §5.4 y ADR 003 §3.c.1 y
   §3.d.1). El mínimo del contribuyente y el de su propia discapacidad no se prorratean, y el
   divisor se acota a 1 con `Integer.max` para que una entrada fuera de contrato no divida por cero.
7. **Discapacidad (art. 60 LIRPF).** Ser persona con discapacidad es acreditar un grado igual o
   superior al 33 por ciento, que es exactamente `Fiscal_types.DisabilityLevel` distinto de `None`
   (art. 60.3); el umbral del 65 por ciento es el constructor `AtLeast65`. El aumento por gastos de
   asistencia lo concede la doble condición del art. 60.1 y 60.2 —necesitar ayuda de terceras
   personas o movilidad reducida, o acreditar el grado del 65 por ciento— y por eso no se duplica
   cuando concurren las dos circunstancias.

## Artículo 2. Incremento del mínimo personal y familiar

#### Sección 2.ª Mínimo personal y familiar

###### Artículo 2. Incremento del mínimo personal y familiar.

Se incrementan en un 10 % los importes correspondientes a los mínimos del contribuyente, por descendientes y por discapacidad, que forman parte del mínimo personal y familiar, siguientes:

a) El mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años.

b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes.

c) El mínimo por ascendientes.

d) El mínimo por discapacidad.

## Los cinco `scope` del ticket

```catala-metadata
declaration scope BalearicIslandsTaxpayerAllowance:
  # Arts. 57 y 61.3.ª LIRPF: la edad se determina a la fecha de devengo (ADR 001 y 002).
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 2.a) del Decreto Legislativo 1/2014: «Se incrementan en un 10 % los importes
  # correspondientes a los mínimos del contribuyente ... a) El mínimo del contribuyente mayor
  # de sesenta y cinco años y mayor de setenta y cinco años». El mínimo general del
  # contribuyente (5.550 euros) no está en la enumeración y no se incrementa.
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope BalearicIslandsDescendantsAllowance:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos del derecho al mínimo, así que
  # este módulo solo sustituye las cuantías que el art. 2.b) incrementa en un 10 %.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 2.b): «El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y
  # siguientes descendientes»: 2.970, 4.400 y 4.950 euros. El mínimo por el primer
  # descendiente (2.400) y el aumento por menor de tres años (2.800) no se incrementan.
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope BalearicIslandsAscendantsAllowance:
  # Arts. 59 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingAscendants, W1-11); las cuantías son las del art. 2.c) incrementadas
  # en un 10 %: 1.265 euros, más 1.540 si el ascendiente es mayor de 75 años.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope BalearicIslandsDisabilityAllowance:
  # Art. 2.d) del Decreto Legislativo 1/2014 y art. 60 LIRPF: «El mínimo por discapacidad»,
  # incrementado en un 10 %: 3.300 euros por grado igual o superior al 33 % e inferior al
  # 65 %, 9.900 por grado igual o superior al 65 % y 3.300 más por ayuda de terceras personas
  # o movilidad reducida.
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

declaration scope BalearicIslandsPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo autonómico es la suma
  # de los cuatro componentes anteriores.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

## Artículo 2.a). Mínimo del contribuyente

```catala
scope BalearicIslandsTaxpayerAllowance:
  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 57.1 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo general es de
  # 5.550 euros anuales y no se incrementa, porque la enumeración del art. 2 es
  # cerrada y no lo incluye (ADR 007 §4).
  label general_minimum_art_57_1
  definition regional_taxpayer_personal_allowance equals $5,550

  # Art. 2.a): «el mínimo del contribuyente mayor de sesenta y cinco años» es
  # 1.150 × 1,10 = 1.265 euros, que se suman al mínimo general. «Mayor de sesenta y
  # cinco años» son 65 años cumplidos o más (ADR 002 y ADR 003 §1.3).
  label over_65_increase_art_2_a
  exception general_minimum_art_57_1
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,550 + $1,265

  # Art. 2.a): «el mínimo del contribuyente ... mayor de setenta y cinco años» es
  # 1.400 × 1,10 = 1.540 euros, que se acumulan al aumento anterior: el mínimo
  # estatal del art. 57.2 LIRPF también es adicional.
  label over_75_additional_increase_art_2_a
  exception over_65_increase_art_2_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,550 + $1,265 + $1,540
```

## Artículo 2.b). Mínimo por descendientes

El ordinal del art. 2.b) se materializa recorriendo las posiciones 1 a *n* de la lista de
descendientes con derecho (decisión 4). `List.sequence of 1, (n + 1)` enumera los enteros desde 1
hasta *n* —el extremo superior queda excluido—, de modo que una lista vacía da una lista vacía y un
único descendiente da la posición 1.

```catala
scope BalearicIslandsDescendantsAllowance:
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
            ((if position = 1 then $2,400
              else if position = 2 then $2,970
              else if position = 3 then $4,400
              else $4,950)
             # Art. 58.2 LIRPF: 2.800 euros si el descendiente es menor de tres años
             # o si está en la ventana de adopción o acogimiento. El art. 2.b) no
             # enumera ese aumento y por eso conserva la cuantía estatal. En esta rama
             # no hay fallecimiento, así que la fecha de referencia de la edad es, por
             # construcción, la de devengo.
             + (if d.adoption_or_foster_care_increase_period
                   or (output of Fiscal_types.CompletedAge with {
                         -- birth_date: d.descendant_birth_date
                         -- reference_date: accrual_date
                       }).completed_age < 3
                then $2,800 else $0))))

  # Art. 61.1.ª: el prorrateo se hace por persona, con el número de contribuyentes con
  # derecho a esa persona concreta (nota 3 de Minimo_personal), y se acota a 1 para que
  # una entrada fuera de contrato no divida por cero. La división y la suma se arrastran
  # en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1).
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

## Artículo 2.c). Mínimo por ascendientes

```catala
scope BalearicIslandsAscendantsAllowance:
  definition regional_ascendant_amounts equals
    map each a among allowance_generating_ascendants to
      # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
      # 1.150 euros anuales del art. 61.4.ª, que sustituye a la autonómica porque la ley
      # balear no fija cuantía propia para el fallecimiento y el art. 2 no la enumera.
      (if a.death_date != Absent then $1,150
       else
         # Art. 2.c): el mínimo por ascendientes del art. 59.1 LIRPF, 1.150 × 1,10 =
         # 1.265 euros anuales, más 1.400 × 1,10 = 1.540 euros adicionales cuando el
         # ascendiente es mayor de 75 años —75 cumplidos o más, ADR 003 §1.3—. En esta
         # rama no hay fallecimiento, así que la edad se computa a la fecha de devengo
         # (art. 61.3.ª).
         $1,265 + (if (output of Fiscal_types.CompletedAge with {
                          -- birth_date: a.ascendant_birth_date
                          -- reference_date: accrual_date
                        }).completed_age >= 75
                     then $1,540 else $0))

  # Art. 61.1.ª: prorrateo por persona en `decimal`, con un único redondeo final
  # (ADR 003 §3.c.1) y el divisor acotado a 1. El importe de cada persona se lee de la
  # lista anterior por su posición, igual que en el mínimo por descendientes.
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

## Artículo 2.d). Mínimo por discapacidad

```catala
scope BalearicIslandsDisabilityAllowance:
  # Art. 2.d) y art. 60.1 LIRPF: 3.000 × 1,10 = 3.300 euros anuales para el
  # contribuyente con un grado igual o superior al 33 por ciento e inferior al 65 por
  # ciento, y 9.000 × 1,10 = 9.900 euros cuando acredita el 65 por ciento.
  label contributor_disability_minimum_base_art_2_d
  definition contributor_disability_minimum equals $0

  label contributor_disability_minimum_art_2_d
  exception contributor_disability_minimum_base_art_2_d
  definition contributor_disability_minimum
  under condition contributor_disability_level != None
  consequence equals $3,300

  label contributor_severe_disability_minimum_art_2_d
  exception contributor_disability_minimum_art_2_d
  definition contributor_disability_minimum
  under condition contributor_disability_level = AtLeast65
  consequence equals $9,900

  label contributor_assistance_expenses_base_art_2_d
  definition contributor_assistance_expenses equals $0

  # Art. 60.1, párrafo segundo, LIRPF: el aumento por gastos de asistencia presupone el
  # mínimo por discapacidad del art. 60.3, es decir un grado acreditado; se concede por
  # necesitar ayuda de terceras personas o movilidad reducida o por el grado del 65 por
  # ciento, y las dos circunstancias no lo duplican.
  label contributor_assistance_expenses_art_2_d
  exception contributor_assistance_expenses_base_art_2_d
  definition contributor_assistance_expenses
  under condition
    contributor_disability_level != None
    and contributor_requires_assistance_or_reduced_mobility
  consequence equals $3,300

  label contributor_severe_disability_assistance_art_2_d
  exception contributor_assistance_expenses_art_2_d
  definition contributor_assistance_expenses
  under condition contributor_disability_level = AtLeast65
  consequence equals $3,300

  definition regional_contributor_disability_allowance equals
    contributor_disability_minimum + contributor_assistance_expenses

  # Art. 2.d) y art. 60.2: solo generan el mínimo los ascendientes y descendientes que
  # sean personas con discapacidad (art. 60.3).
  definition disability_descendants equals
    list of d among allowance_generating_descendants such that
      d.disability_level != None

  definition disability_ascendants equals
    list of a among allowance_generating_ascendants such that
      a.disability_level != None

  # Art. 2.d) y art. 60.2: 3.300 euros por persona, 9.900 si acredita el 65 por ciento y
  # 3.300 euros más en concepto de gastos de asistencia, con la doble condición del
  # párrafo segundo del art. 60.2. El prorrateo del art. 61.1.ª se lleva en `decimal`
  # hasta el único redondeo final (ADR 003 §3.c.1).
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

  # Art. 60, párrafo primero, LIRPF: el mínimo por discapacidad es la suma del del
  # contribuyente y de los de sus ascendientes y descendientes; el del contribuyente no
  # se prorratea (art. 61.1.ª).
  definition regional_disability_allowance equals
    regional_contributor_disability_allowance
    + regional_descendants_disability_allowance
    + regional_ascendants_disability_allowance
```

## Artículo 56.3 LIRPF. Mínimo personal y familiar autonómico

```catala
scope BalearicIslandsPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma del mínimo del
  # contribuyente y de los mínimos por descendientes, ascendientes y discapacidad, aquí
  # con las cuantías del art. 2. Son cuatro importes legales ya redondeados: la suma no
  # arrastra ninguna cadena que redondear.
  label regional_personal_and_family_allowance_art_56_3
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance
```
