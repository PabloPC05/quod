> Module CastileAndLeon_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-CL-02 — Mínimo personal y familiar autonómico: contribuyente, descendientes, ascendientes y discapacidad

Mínimo personal y familiar del gravamen autonómico de Castilla y León: mínimo del contribuyente, por
descendientes, por ascendientes y por discapacidad, con las cuantías que el art. 1 bis del Decreto
Legislativo 1/2013, de 21 de noviembre, por el que se aprueba el Texto Refundido de las Disposiciones
Legales de la Comunidad de Castilla y León en materia de tributos propios y cedidos, fija en lugar de
las de los arts. 57, 58, 59 y 60 de la Ley 35/2006 (LIRPF), que este módulo deja en manos de
`Minimo_personal`.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma fijada en `sources/MANIFEST.json`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`). Se
transcriben los apartados 1 a 4 completos del art. 1 bis —líneas 130 a 174 del fichero fijado— y se
omite la nota `<small>` de consolidación que cierra el artículo —historial de la reforma que lo
introdujo—, igual que en los módulos de la Oleada 1: no forma parte del texto articulado.

Los cinco `scope` del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-02`, huella
`74b758fc613db0dca80627620719936406d9478b6953c8c39fcc2c58d3aeaf6e`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope CastileAndLeonTaxpayerAllowance:
  # Arts. 57 y 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope CastileAndLeonDescendantsAllowance:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos de derecho al mínimo, así
  # que este módulo solo sustituye las cuantías del art. 1 bis.Dos.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 1 bis.Dos.b): 2.800 euros cuando el descendiente es menor de tres años o cuando se
  # está en la ventana de adopción o acogimiento del art. 58.2 LIRPF, párrafo segundo; el
  # art. 1 bis sustituye cuantías, no supuestos.
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope CastileAndLeonAscendantsAllowance:
  # Arts. 59 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingAscendants, W1-11); las cuantías son las del art. 1 bis.Tres.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope CastileAndLeonDisabilityAllowance:
  # Art. 1 bis.Cuatro y art. 60 LIRPF.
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

declaration scope CastileAndLeonPersonalAndFamilyAllowance:
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** El art. 1 bis «establece los importes» de los mínimos
   de los arts. 57 a 60 LIRPF y en cada letra remite a los supuestos de esos artículos; los
   requisitos de derecho al mínimo —convivencia, rentas del descendiente, edad del ascendiente,
   ventana de adopción o acogimiento del art. 58.2, ayuda de terceras personas de los arts. 60.1 y
   60.2— siguen rigiendo sin cambios. Por eso este módulo no reclasifica a nadie: recibe de
   `Minimo_personal.AllowanceGeneratingDescendants` y `AllowanceGeneratingAscendants` (W1-11) las
   listas ya depuradas y solo cambia los importes.
2. **Edad.** Se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo del Impuesto
   (art. 61.3.ª LIRPF), y «edad superior a 65 años» y «superior a 75 años» del apartado 1.b) y «el
   supuesto previsto en el apartado 2 del artículo 59» del apartado 3.b) se aplican con 65 y 75 años
   cumplidos o más (ADR 002 y ADR 003 §1.3). El llamador aporta fechas, no edades.
3. **Ordinal de los descendientes.** El art. 1 bis.Dos.a) numera primero, segundo, tercero y «cuarto
   y siguientes», pero no dice cómo se ordenan los descendientes: el orden es el de la lista que
   aporta el llamador, criterio ya fijado en la nota 2 de `Minimo_personal` para el art. 58.1, que
   tampoco lo establece.
4. **Descendiente o ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce
   el mínimo de los arts. 58 y 59: lo sustituye por una cuantía propia, 2.400 euros por el
   descendiente y 1.150 euros por el ascendiente. El art. 1 bis no fija cuantía autonómica propia
   para el fallecimiento, así que en el mínimo autonómico esas personas computan por la del
   art. 61.4.ª y no por el importe del art. 1 bis, tampoco en los tramos tercero y «cuarto y
   siguientes». Como lo que se sustituye es el importe de cada persona y no el de la lista, la
   sustitución se aplica con la condición explícita `death_date != Absent` de cada elemento (nota 8
   de `Minimo_personal`), sin silenciar ningún conflicto con una condición negativa. El art. 61.4.ª
   no alcanza al mínimo por discapacidad del art. 60, que la ley separa de los mínimos por
   descendientes y por ascendientes.
5. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** El importe de cada descendiente y de cada
   ascendiente se divide entre los contribuyentes con derecho a esa persona concreta
   (`taxpayers_sharing_minimum`, nota 3 de `Minimo_personal`), la división y la suma se llevan en
   `decimal` y la conversión a `money` es única, con `$1.00 * …` (AGENTS.md §5.4 y ADR 003 §3.c.1 y
   §3.d.1). El mínimo del contribuyente y el de su propia discapacidad no se prorratean.
6. **Discapacidad (art. 60 LIRPF).** Ser persona con discapacidad es acreditar un grado igual o
   superior al 33 por ciento, que es exactamente `Fiscal_types.DisabilityLevel` distinto de `None`
   (art. 60.3); el umbral del 65 por ciento es el constructor `AtLeast65`. El aumento del
   art. 1 bis.Cuatro.a) y b) reproduce la doble condición del párrafo segundo de los arts. 60.1 y
   60.2 —acreditar el 65 por ciento o, con un grado igual o superior al 33 por ciento, necesitar
   ayuda de terceras personas o movilidad reducida— y es por persona, no por el contribuyente.
7. **El aumento del art. 1 bis.Dos.b) sigue al supuesto entero del art. 58.2 LIRPF.** La letra no
   repite el requisito de edad: dice «en el supuesto contemplado en el apartado 2 del artículo 58»,
   de modo que el aumento de 2.800 euros se practica tanto por el menor de tres años como en el
   período impositivo de la inscripción de la adopción o del acogimiento y los dos siguientes, con
   independencia de la edad (segundo párrafo del art. 58.2). El dato llega resuelto por el llamador
   en `Descendant.adoption_or_foster_care_increase_period`.
8. **El aumento del art. 1 bis.Tres.b) alcanza al ascendiente mayor de 75 años.** La letra remite al
   «supuesto previsto en el apartado 2 del artículo 59» y el apartado 2 del art. 59 LIRPF es
   exactamente el ascendiente mayor de 75 años, de modo que la cuantía del apartado 3.a) pasa a
   1.150 + 1.400 euros. El bloque de `source_lines` del ticket cortaba el apartado en la letra a) y
   el párrafo de la letra b) se transcribe de `sources/ccaa/2026/castilla_y_leon/
   BOCL-h-2013-90254.md:154`, sin el cual el artículo queda incompleto y el ascendiente de 76 años
   perdería un aumento que la ley le concede; lo mismo ocurre con el encabezamiento del apartado 2
   (línea 136).
9. **Listas vacías.** Sin descendientes ni ascendientes con derecho no hay mínimo que sumar: las dos
   listas de entrada pueden venir vacías y su mínimo es `$0`.
10. **Etiquetas y excepciones.** Las reglas que sustituyen un importe escalar del `scope` (el del
    contribuyente por edad y los dos de su discapacidad) se modelan con `label` y `exception`
    encadenadas en el orden del texto. El aumento por edad es acumulativo («se aumentará
    adicionalmente»), así que la regla de los 75 años es excepción de la de los 65 y no una hermana.

El mínimo personal y familiar autonómico es la suma de los cuatro mínimos y lo cierra la última
sección del módulo. Su diferencia con
`Minimo_personal.TotalPersonalAndFamilyAllowance.state_personal_and_family_allowance` es el incremento
o disminución del art. 56.3 LIRPF que aprueba la Comunidad Autónoma, y lo publica el ticket de cierre
`W2-CL-15` (`CastileAndLeon_tax_liability`).

## Artículo 1 bis. Mínimo personal y familiar.

### Artículo 1 bis.Uno. Mínimo del contribuyente.

1\. Se establecen los siguientes importes para el mínimo del contribuyente regulado en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

### Artículo 1 bis.Dos. Mínimo por descendientes.

2\. Se establecen los siguientes importes para el mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

– 2.400 euros anuales por el primer descendiente.

– 2.700 euros anuales por el segundo.

– 4.000 euros anuales por el tercero.

– 4.500 euros anuales por el cuarto y siguientes.

b) En el supuesto contemplado en el apartado 2 del artículo 58 de la Ley 35/2006, de 28 de noviembre, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.800 euros anuales.

### Artículo 1 bis.Tres. Mínimo por ascendientes.

3\. Se establecen los siguientes importes para el mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.150 euros anuales.

b) En el supuesto previsto en el apartado 2 del artículo 59 de la Ley 35/2006, de 28 de noviembre, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.400 euros anuales.

### Artículo 1 bis.Cuatro. Mínimo por discapacidad.

4\. Se establecen los siguientes importes para el mínimo por discapacidad regulado en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) En los supuestos previstos en el apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

– 3.000 euros anuales cuando el contribuyente sea una persona con discapacidad.

– 9.000 euros anuales cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

– En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.000 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

– 3.000 euros anuales por ascendientes o descendientes con discapacidad.

– 9.000 euros anuales cuando los ascendientes o descendientes sean personas con discapacidad y acrediten un grado de discapacidad igual o superior al 65 por ciento.

– En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.000 euros anuales.

## Artículo 1 bis.Uno. Mínimo del contribuyente

```catala
scope CastileAndLeonTaxpayerAllowance:
  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 1 bis.Uno.a): 5.550 euros anuales con carácter general.
  label general_allowance_art_1_bis_uno_a
  definition regional_taxpayer_personal_allowance equals $5,550

  # Art. 1 bis.Uno.b): «edad superior a 65 años» son 65 años cumplidos o más
  # (ADR 002 y ADR 003 §1.3): el mínimo se aumenta en 1.150 euros anuales.
  label over_65_increase_art_1_bis_uno_b
  exception general_allowance_art_1_bis_uno_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,550 + $1,150

  # Art. 1 bis.Uno.b), segundo inciso: si la edad es superior a 75 años, el
  # mínimo se aumenta «adicionalmente» en 1.400 euros anuales. El aumento no
  # sustituye al de los 65 años: se acumula sobre él.
  label over_75_additional_increase_art_1_bis_uno_b
  exception over_65_increase_art_1_bis_uno_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,550 + $1,150 + $1,400
```

## Artículo 1 bis.Dos. Mínimo por descendientes

El ordinal del art. 1 bis.Dos.a) se materializa recorriendo las posiciones 1 a *n* de la lista de
descendientes con derecho (nota 3 de la cabecera). `List.sequence of 1, (n + 1)` enumera los enteros
desde 1 hasta *n* —el extremo superior queda excluido—, de modo que una lista vacía da una lista
vacía y un único descendiente da la posición 1; los tests de la lista vacía, de uno, dos, tres,
cuatro y cinco descendientes fijan esa numeración.

```catala
scope CastileAndLeonDescendantsAllowance:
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
              else if position = 2 then $2,700
              else if position = 3 then $4,000
              else $4,500)
             # Art. 1 bis.Dos.b): 2.800 euros en el supuesto del art. 58.2, que es el
             # menor de tres años y también la ventana de adopción o acogimiento con
             # independencia de la edad (nota 7). En esta rama no hay fallecimiento,
             # así que la fecha de referencia de la edad es la de devengo.
             + (if d.adoption_or_foster_care_increase_period
                   or (output of Fiscal_types.CompletedAge with {
                         -- birth_date: d.descendant_birth_date
                         -- reference_date: accrual_date
                       }).completed_age < 3
                then $2,800 else $0))))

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

## Artículo 1 bis.Tres. Mínimo por ascendientes

```catala
scope CastileAndLeonAscendantsAllowance:
  definition regional_ascendant_amounts equals
    map each a among allowance_generating_ascendants to
      # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
      # 1.150 euros anuales del art. 61.4.ª, que sustituye a la del art. 1 bis.Tres
      # porque el artículo no fija cuantía propia para el fallecimiento.
      (if a.death_date != Absent then $1,150
       else
         # Art. 1 bis.Tres.a) y b): 1.150 euros anuales y, en el supuesto del
         # art. 59.2 LIRPF —ascendiente mayor de 75 años, 75 cumplidos o más según
         # el ADR 003 §1.3—, 1.400 euros adicionales. En esta rama no hay
         # fallecimiento, así que la edad se computa a la fecha de devengo
         # (art. 61.3.ª).
         $1,150 + (if (output of Fiscal_types.CompletedAge with {
                          -- birth_date: a.ascendant_birth_date
                          -- reference_date: accrual_date
                        }).completed_age >= 75
                     then $1,400 else $0))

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

## Artículo 1 bis.Cuatro. Mínimo por discapacidad

```catala
scope CastileAndLeonDisabilityAllowance:
  # Art. 1 bis.Cuatro.a), primera cuantía, y arts. 60.1 y 60.3 LIRPF: 3.000 euros
  # anuales cuando el contribuyente es persona con discapacidad, que es acreditar
  # un grado igual o superior al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label contributor_disability_minimum_base_art_1_bis_cuatro
  definition contributor_disability_minimum equals $0

  label contributor_disability_minimum_art_1_bis_cuatro
  exception contributor_disability_minimum_base_art_1_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level != None
  consequence equals $3,000

  # Art. 1 bis.Cuatro.a), segunda cuantía: 9.000 euros cuando se acredita un grado
  # igual o superior al 65 por ciento.
  label contributor_severe_disability_minimum_art_1_bis_cuatro
  exception contributor_disability_minimum_art_1_bis_cuatro
  definition contributor_disability_minimum
  under condition contributor_disability_level = AtLeast65
  consequence equals $9,000

  # Art. 1 bis.Cuatro.a), tercer guion, y art. 60.1, párrafo segundo LIRPF: el
  # mínimo se aumenta en 3.000 euros en concepto de gastos de asistencia. El
  # aumento presupone el mínimo por discapacidad: sin grado acreditado no hay
  # persona con discapacidad a la que la ley se lo conceda (art. 60.3).
  label contributor_assistance_expenses_base_art_1_bis_cuatro
  definition contributor_assistance_expenses equals $0

  label contributor_assistance_expenses_art_1_bis_cuatro
  exception contributor_assistance_expenses_base_art_1_bis_cuatro
  definition contributor_assistance_expenses
  under condition
    contributor_disability_level != None
    and contributor_requires_assistance_or_reduced_mobility
  consequence equals $3,000

  # Art. 60.1, párrafo segundo: el grado igual o superior al 65 por ciento concede
  # el aumento por sí solo. Es excepción de la regla anterior y no una segunda
  # etiqueta hermana, porque los dos supuestos pueden concurrir y el aumento es uno.
  label contributor_severe_disability_assistance_art_1_bis_cuatro
  exception contributor_assistance_expenses_art_1_bis_cuatro
  definition contributor_assistance_expenses
  under condition contributor_disability_level = AtLeast65
  consequence equals $3,000

  definition regional_contributor_disability_allowance equals
    contributor_disability_minimum + contributor_assistance_expenses

  # Art. 1 bis.Cuatro.b) y art. 60.2: solo generan el mínimo los ascendientes y
  # descendientes que sean personas con discapacidad (art. 60.3).
  definition disability_descendants equals
    list of d among allowance_generating_descendants such that
      d.disability_level != None

  definition disability_ascendants equals
    list of a among allowance_generating_ascendants such that
      a.disability_level != None

  # Art. 1 bis.Cuatro.b), guiones primero a tercero: 3.000 euros por persona, 9.000
  # euros si acredita el 65 por ciento y 3.000 euros más en concepto de gastos de
  # asistencia, con la doble condición del párrafo segundo de los arts. 60.1 y 60.2.
  # El prorrateo del art. 61.1.ª se lleva en `decimal` hasta el único redondeo final
  # (ADR 003 §3.c.1).
  definition descendants_prorated_disability_amounts equals
    map each d among disability_descendants to
      (decimal of
        ((if d.disability_level = AtLeast65 then $9,000 else $3,000)
         + (if d.disability_level = AtLeast65
               or d.requires_assistance_or_reduced_mobility
            then $3,000 else $0)))
      / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))

  definition ascendants_prorated_disability_amounts equals
    map each a among disability_ascendants to
      (decimal of
        ((if a.disability_level = AtLeast65 then $9,000 else $3,000)
         + (if a.disability_level = AtLeast65
               or a.requires_assistance_or_reduced_mobility
            then $3,000 else $0)))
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
scope CastileAndLeonPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma del mínimo del
  # contribuyente y de los mínimos por descendientes, ascendientes y discapacidad,
  # aquí con las cuantías del art. 1 bis. Son cuatro importes legales ya redondeados:
  # la suma no arrastra ninguna cadena que redondear.
  label regional_personal_and_family_allowance_art_56_3
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance
```
