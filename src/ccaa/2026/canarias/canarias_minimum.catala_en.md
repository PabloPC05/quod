> Module Canarias_minimum
> Using Fiscal_types
> Using Minimo_personal

# Decreto Legislativo 1/2009 (Canarias) — Artículo 18 quater. Mínimo del contribuyente y por descendientes, ascendientes y discapacidad

Mínimo personal y familiar del gravamen autonómico canario: mínimo del contribuyente, por
descendientes, por ascendientes y por discapacidad, con las cuantías que el art. 18 quater del Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos (Decreto Legislativo 1/2009, de 21 de abril) aplica «en sustitución de»
las de los arts. 57, 58, 59 y 60 de la Ley 35/2006 (LIRPF), cuyos requisitos y normas comunes —art.
61— sigue rigiendo este módulo.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma
`CCAA_CANARIAS` del `sources/MANIFEST.json`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`),
líneas 831 a 877, y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma `LIRPF_35_2006`,
commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`), líneas 2116 a 2131 —art. 57— y 2204 a 2229
—art. 61—, que son los preceptos estatales a los que el artículo autonómico remite. Se transcriben
también las dos notas de consolidación `<small>` que cierran el art. 18 quater, para dejar fijado que
la redacción es la vigente durante 2026; no forman parte del texto articulado y no se modelan.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** El art. 18 quater «aplicará» sus importes «en
   sustitución de los establecidos» en los arts. 57 a 60 LIRPF: los requisitos de derecho al mínimo
   —convivencia, rentas del descendiente, ventana de adopción o acogimiento del art. 58.2, ayuda de
   terceras personas de los arts. 60.1 y 60.2, y el prorrateo y las exclusiones del art. 61— siguen
   rigiendo sin cambios. Por eso este módulo no reclasifica a nadie: recibe de
   `Minimo_personal.AllowanceGeneratingDescendants` y `AllowanceGeneratingAscendants` (W1-11) las
   listas ya depuradas y solo cambia los importes.
2. **Edad.** Se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo del Impuesto
   (art. 61.3.ª LIRPF), y «edad superior a 65 años», «superior a 75 años» del apartado Uno.b) y
   «mayor de 75 años» del apartado Tres.b) se aplican con 65 y 75 años cumplidos o más (ADR 002 y
   ADR 003 §1.3). El llamador aporta fechas, no edades.
3. **Ordinal de los descendientes.** El art. 18 quater.Dos numera primero, segundo, tercero y
   «cuarto y siguientes», pero no dice cómo se ordenan los descendientes: el orden es el de la lista
   que aporta el llamador, criterio ya fijado en la nota 2 de `Minimo_personal` para el art. 58.1,
   que tampoco lo establece.
4. **Descendiente o ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce
   el mínimo de los arts. 58 y 59: lo sustituye por una cuantía propia, 2.400 euros por el
   descendiente y 1.150 euros por el ascendiente. El art. 18 quater no fija cuantía canaria propia
   para el fallecimiento, así que en el mínimo autonómico esas personas computan por la del
   art. 61.4.ª y no por el importe autonómico. Como lo que se sustituye es el importe de cada persona
   y no el de la lista, la sustitución se aplica con la condición explícita `death_date != Absent` de
   cada elemento (nota 8 de `Minimo_personal`), sin silenciar ningún conflicto con una condición
   negativa. El art. 61.4.ª no alcanza al mínimo por discapacidad del art. 60, que la ley separa de
   los mínimos por descendientes y por ascendientes.
5. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** El importe de cada descendiente y de cada
   ascendiente se divide entre los contribuyentes con derecho a esa persona concreta
   (`taxpayers_sharing_minimum`, nota 3 de `Minimo_personal`), la división y la suma se llevan en
   `decimal` y la conversión a `money` es única, con `$1.00 * …` (AGENTS.md §5.4 y ADR 003 §3.c.1 y
   §3.d). El mínimo del contribuyente y el de su propia discapacidad no se prorratean.
6. **Discapacidad (art. 18 quater.Cuatro y art. 60 LIRPF).** Ser persona con discapacidad es
   acreditar un grado igual o superior al 33 por ciento, que es exactamente
   `Fiscal_types.DisabilityLevel` distinto de `None` (art. 60.3); el umbral del 65 por ciento es el
   constructor `AtLeast65`. El aumento de 3.030 euros del apartado Cuatro.b) y d) reproduce la doble
   condición del párrafo segundo de los arts. 60.1 y 60.2 —acreditar el 65 por ciento o, con un grado
   igual o superior al 33 por ciento, necesitar ayuda de terceras personas o movilidad reducida— y es
   por persona, no por el contribuyente.
7. **Listas vacías.** Sin descendientes ni ascendientes con derecho no hay mínimo que sumar: las dos
   listas de entrada pueden venir vacías y su mínimo es `$0`.
8. **Etiquetas y excepciones.** Las reglas que sustituyen un importe escalar del `scope` —los dos
   aumentos por edad del contribuyente y los dos tramos de su mínimo por discapacidad— se modelan con
   `label` y `exception` encadenadas en el orden del texto; los aumentos son adiciones, no
   alternativas, y por eso el importe del contribuyente se compone sumando los dos incrementos.

El mínimo personal y familiar autonómico es la suma de los cuatro mínimos, y la cierra la última
sección del módulo. Su diferencia con
`Minimo_personal.TotalPersonalAndFamilyAllowance.state_personal_and_family_allowance` es el incremento
o disminución del art. 56.3 LIRPF que aprueba la Comunidad Autónoma, y lo publica el ticket de cierre
`W2-CA-17` (`Canarias_tax_liability`).

## Contrato de las entradas

- `CanariasTaxpayerAllowance.taxpayer_birth_date` (`date`): fecha de nacimiento del contribuyente,
  que el llamador toma de sus datos personales. De ella y de la fecha de devengo sale la edad del
  art. 61.3.ª LIRPF.
- `CanariasTaxpayerAllowance.accrual_date` (`date`): fecha de devengo del Impuesto, 31 de diciembre
  del ejercicio (`TaxPeriod.accrual_date`); es la fecha de referencia de la edad (art. 61.3.ª).
- `CanariasDescendantsAllowance.accrual_date` (`date`): la misma fecha de devengo, que fija la edad
  del descendiente y por tanto el aumento por menor de tres años del art. 18 quater.Dos.
- `CanariasDescendantsAllowance.allowance_generating_descendants`
  (`list of Minimo_personal.Descendant`): descendientes que generan derecho al mínimo, ya depurados
  por `Minimo_personal.AllowanceGeneratingDescendants` con los requisitos de los arts. 58.1, 58.2 y
  61.2.ª LIRPF. Cada elemento lleva su `taxpayers_sharing_minimum` (art. 61.1.ª, entero ≥ 1) y su
  `death_date` (art. 61.4.ª).
- `CanariasAscendantsAllowance.accrual_date` (`date`): fecha de devengo, referencia de la edad del
  ascendiente (art. 61.3.ª).
- `CanariasAscendantsAllowance.allowance_generating_ascendants`
  (`list of Minimo_personal.Ascendant`): ascendientes con derecho al mínimo, ya depurados por
  `Minimo_personal.AllowanceGeneratingAscendants` con los arts. 59.1, 61.2.ª y 61.5.ª LIRPF.
- `CanariasDisabilityAllowance.accrual_date` (`date`): fecha de devengo; se recibe por contrato con
  el resto del bloque aunque el mínimo por discapacidad no dependa de la edad (art. 60.2 concede el
  mínimo «cualquiera que sea su edad»).
- `CanariasDisabilityAllowance.taxpayer_disability_level` (`Fiscal_types.DisabilityLevel`): grado
  acreditado del contribuyente (art. 60.3 LIRPF): `None`, `Between33And65` o `AtLeast65`.
- `CanariasDisabilityAllowance.taxpayer_requires_assistance_or_reduced_mobility` (`boolean`): hecho
  de necesitar ayuda de terceras personas o tener movilidad reducida (art. 18 quater.Cuatro.b) y
  art. 60.1, párrafo segundo).
- `CanariasDisabilityAllowance.allowance_generating_descendants` /
  `allowance_generating_ascendants`: las mismas listas depuradas del mínimo por descendientes y por
  ascendientes, de las que el art. 18 quater.Cuatro.c) y d) toma las personas con discapacidad.

## Artículo 18 quater. Mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Uno. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.606 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.162 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.414 euros anuales.

Dos. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.424 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.727 euros anuales por el segundo.

c) 4.040 euros anuales por el tercero.

d) 4.545 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de 3 años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 2.828 euros anuales.

Tres. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.162 euros anuales por cada ascendiente que genere derecho a la aplicación del mínimo por ascendientes.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.414 euros anuales.

Cuatro. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.030 euros anuales cuando sea una persona que acredite un grado de discapacidad igual o superior al 33 % y 9.090 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %.

b) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

c) El mínimo por discapacidad de ascendientes o descendientes será de 3.030 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo al que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.090 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 %.

d) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

Notas del texto consolidado que cierran el artículo (se reproducen literalmente y no se modelan):

- <small>Se añade, con efectos desde el 1 de enero de 2024, por la disposición final 10.24 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>
- <small>Redactado conforme al apartado tercero de la corrección de errores publicada en el BOC núm. 38, de 24 de febrero de 2025. [Ref. BOE-A-2025-5521](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5521)</small>

## Artículos 57 y 61 LIRPF. Cuantías estatales que se sustituyen y normas comunes

#### Artículo 57. Mínimo del contribuyente.

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

#### Artículo 61. Normas comunes para la aplicación del mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Para la determinación del importe de los mínimos a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, se tendrán en cuenta las siguientes normas:

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación del mínimo corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.

Las normas 1.ª, 2.ª y 5.ª las aplica `Minimo_personal` al depurar las listas que entran aquí; este módulo aplica la 1.ª al prorrateo del importe autonómico de cada persona, la 3.ª a la fecha de referencia de la edad y la 4.ª a la cuantía del descendiente o ascendiente fallecido. El segundo párrafo de la 1.ª (grado de parentesco más cercano) queda fuera del alcance del ticket, como en `Minimo_personal`.

## Los cinco `scope` del ticket

```catala-metadata
declaration scope CanariasTaxpayerAllowance:
  # Arts. 57 y 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 18 quater.Uno: 5.606 euros; 1.162 euros más si la edad es superior a 65 años y
  # 1.414 euros adicionales si es superior a 75 años.
  internal taxpayer_age content integer
  internal over_65_increase content money
  internal over_75_increase content money
  output regional_taxpayer_personal_allowance content money

declaration scope CanariasDescendantsAllowance:
  # Arts. 58 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos del derecho al mínimo, así
  # que este módulo solo sustituye las cuantías del art. 18 quater.Dos.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 18 quater.Dos, párrafo último: 2.828 euros de aumento cuando el descendiente es
  # menor de tres años o está en la ventana de adopción o acogimiento del art. 58.2,
  # párrafo segundo, de la LIRPF (el art. 18 quater sustituye cuantías, no supuestos).
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope CanariasAscendantsAllowance:
  # Art. 18 quater.Tres: 1.162 euros por ascendiente y 1.414 euros más si es mayor de 75
  # años; arts. 59 y 61 LIRPF para el resto de requisitos.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  output regional_ascendants_allowance content money

declaration scope CanariasDisabilityAllowance:
  # Art. 18 quater.Cuatro: 3.030 euros con discapacidad igual o superior al 33 %, 9.090 con
  # discapacidad igual o superior al 65 %, y 3.030 más en concepto de gastos de asistencia.
  input accrual_date content date
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_requires_assistance_or_reduced_mobility content boolean
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal taxpayer_disability_allowance content money
  internal descendants_disability_allowance content money
  internal ascendants_disability_allowance content money
  output regional_disability_allowance content money

declaration scope CanariasPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar autonómico es la suma de los cuatro.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

## Artículo 18 quater.Uno. Mínimo del contribuyente

```catala
scope CanariasTaxpayerAllowance:
  # Art. 61.3.ª LIRPF: las circunstancias personales se determinan a la fecha de
  # devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 18 quater.Uno.b): el aumento de 1.162 euros solo existe desde los 65 años. La
  # regla base de $0 es la que hace que la suma del importe general funcione también por
  # debajo del umbral, sin condición negativa en la regla legal.
  label over_65_increase_base_art_18_quater_uno_b
  definition over_65_increase equals $0

  # «Cuando el contribuyente tenga una edad superior a 65 años» son 65 años cumplidos o
  # más (ADR 002 y ADR 003 §1.3).
  label over_65_increase_art_18_quater_uno_b
  exception over_65_increase_base_art_18_quater_uno_b
  definition over_65_increase
  under condition taxpayer_age >= 65
  consequence equals $1,162

  label over_75_increase_base_art_18_quater_uno_b
  definition over_75_increase equals $0

  # Art. 18 quater.Uno.b), segundo inciso: si la edad es superior a 75 años, el mínimo se
  # aumenta «adicionalmente» en 1.414 euros; el aumento no sustituye al de los 65 años.
  # «Superior a 75 años» son 75 cumplidos o más (ADR 003 §1.3).
  label over_75_increase_art_18_quater_uno_b
  exception over_75_increase_base_art_18_quater_uno_b
  definition over_75_increase
  under condition taxpayer_age >= 75
  consequence equals $1,414

  # Art. 18 quater.Uno.a) y b): 5.606 euros anuales con carácter general, más los dos
  # aumentos por edad, que son adiciones y no alternativas.
  label regional_taxpayer_personal_allowance_art_18_quater_uno
  definition regional_taxpayer_personal_allowance equals
    $5,606 + over_65_increase + over_75_increase
```

## Artículo 18 quater.Dos. Mínimo por descendientes

El ordinal del art. 18 quater.Dos se materializa recorriendo las posiciones 1 a *n* de la lista de
descendientes con derecho (nota 3 de la cabecera). `List.sequence of 1, (n + 1)` enumera los enteros
desde 1 hasta *n* —el extremo superior queda excluido—, de modo que una lista vacía da una lista
vacía y un único descendiente da la posición 1; los tests de la lista vacía, de uno, dos, tres,
cuatro y cinco descendientes fijan esa numeración.

```catala
scope CanariasDescendantsAllowance:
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
            ((if position = 1 then $2,424
              else if position = 2 then $2,727
              else if position = 3 then $4,040
              else $4,545)
             # Art. 18 quater.Dos, párrafo último: 2.828 euros si el descendiente es menor
             # de tres años o si está en la ventana de adopción o acogimiento del art. 58.2,
             # párrafo segundo (ADR 004 §5). En esta rama no hay fallecimiento, así que la
             # fecha de referencia de la edad es, por construcción, la de devengo.
             + (if d.adoption_or_foster_care_increase_period
                   or (output of Fiscal_types.CompletedAge with {
                         -- birth_date: d.descendant_birth_date
                         -- reference_date: accrual_date
                       }).completed_age < 3
                then $2,828 else $0))))

  # Art. 61.1.ª: el prorrateo se hace por persona, con el número de contribuyentes con
  # derecho a esa persona concreta (nota 3 de Minimo_personal), y se acota a 1 para que una
  # entrada fuera de contrato no divida por cero. La división y la suma se arrastran en
  # `decimal` y la conversión a `money` es única (ADR 003 §3.c.1).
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

## Artículo 18 quater.Tres. Mínimo por ascendientes

```catala
scope CanariasAscendantsAllowance:
  definition regional_ascendant_amounts equals
    map each a among allowance_generating_ascendants to
      # Art. 61.4.ª y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
      # 1.150 euros anuales del art. 61.4.ª, que sustituye a la del art. 18 quater.Tres
      # porque la norma canaria no fija cuantía propia para el fallecimiento.
      (if a.death_date != Absent then $1,150
       else
         # Art. 18 quater.Tres.a) y b): 1.162 euros anuales y, cuando el ascendiente es
         # mayor de 75 años —75 cumplidos o más, ADR 003 §1.3—, 1.414 euros adicionales. En
         # esta rama no hay fallecimiento, así que la edad se computa a la fecha de devengo
         # (art. 61.3.ª).
         $1,162 + (if (output of Fiscal_types.CompletedAge with {
                          -- birth_date: a.ascendant_birth_date
                          -- reference_date: accrual_date
                        }).completed_age >= 75
                     then $1,414 else $0))

  # Art. 61.1.ª: prorrateo por persona en `decimal`, con un único redondeo final
  # (ADR 003 §3.c.1) y el divisor acotado a 1. El importe de cada persona se lee de la
  # lista anterior por su posición, igual que en el mínimo por descendientes.
  definition regional_ascendants_allowance equals
    let prorated_amounts equals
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
    in $1.00 * (Decimal.sum of prorated_amounts)
```

## Artículo 18 quater.Cuatro. Mínimo por discapacidad

```catala
scope CanariasDisabilityAllowance:
  # Art. 18 quater.Cuatro.a) y arts. 60.1 y 60.3 LIRPF: 3.030 euros anuales cuando el
  # contribuyente es persona con discapacidad, que es acreditar un grado igual o superior
  # al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label taxpayer_disability_allowance_base_art_18_quater_cuatro_a
  definition taxpayer_disability_allowance equals $0

  # Art. 18 quater.Cuatro.b) y art. 60.1, párrafo segundo LIRPF: el mínimo se aumenta en
  # 3.030 euros en concepto de gastos de asistencia. El aumento presupone el mínimo por
  # discapacidad: sin grado acreditado no hay persona con discapacidad a la que la ley se
  # lo conceda (art. 60.3). La doble condición del párrafo segundo —ayuda de terceras
  # personas o movilidad reducida, o el 65 por ciento— se escribe aquí entera; cuando el
  # grado es el del 65 por ciento la regla siguiente manda y el aumento no se duplica.
  label taxpayer_disability_allowance_33_art_18_quater_cuatro_a
  exception taxpayer_disability_allowance_base_art_18_quater_cuatro_a
  definition taxpayer_disability_allowance
  under condition taxpayer_disability_level != None
  consequence equals
    $3,030 + (if taxpayer_disability_level = AtLeast65
                 or taxpayer_requires_assistance_or_reduced_mobility
              then $3,030 else $0)

  # Art. 18 quater.Cuatro.a), segunda cuantía: 9.090 euros anuales con un grado igual o
  # superior al 65 por ciento, más los 3.030 euros del aumento del apartado b), que el
  # art. 60.1, párrafo segundo, concede por el propio grado.
  label taxpayer_disability_allowance_65_art_18_quater_cuatro_a
  exception taxpayer_disability_allowance_33_art_18_quater_cuatro_a
  definition taxpayer_disability_allowance
  under condition taxpayer_disability_level = AtLeast65
  consequence equals $9,090 + $3,030

  # Art. 18 quater.Cuatro.c) y d) y art. 60.2 LIRPF: solo generan el mínimo los
  # ascendientes y descendientes que sean personas con discapacidad (art. 60.3). El filtro y
  # la lista prorrateada van en `let` dentro de cada importe porque la `catala-metadata`
  # congelada del ticket declara solo los tres importes como internos.
  #
  # Cuantías: 3.030 euros por persona, 9.090 euros si acredita el 65 por ciento y 3.030
  # euros más en concepto de gastos de asistencia, con la doble condición del párrafo
  # segundo de los arts. 60.1 y 60.2. El prorrateo del art. 61.1.ª se lleva en `decimal`
  # hasta el único redondeo final (ADR 003 §3.c.1).
  definition descendants_disability_allowance equals
    let disability_descendants equals
      list of d among allowance_generating_descendants such that
        d.disability_level != None
    in
    let prorated_amounts equals
      map each d among disability_descendants to
        (decimal of
          ((if d.disability_level = AtLeast65 then $9,090 else $3,030)
           + (if d.disability_level = AtLeast65
                 or d.requires_assistance_or_reduced_mobility
              then $3,030 else $0)))
        / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))
    in
    $1.00 * (Decimal.sum of prorated_amounts)

  definition ascendants_disability_allowance equals
    let disability_ascendants equals
      list of a among allowance_generating_ascendants such that
        a.disability_level != None
    in
    let prorated_amounts equals
      map each a among disability_ascendants to
        (decimal of
          ((if a.disability_level = AtLeast65 then $9,090 else $3,030)
           + (if a.disability_level = AtLeast65
                 or a.requires_assistance_or_reduced_mobility
              then $3,030 else $0)))
        / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))
    in
    $1.00 * (Decimal.sum of prorated_amounts)

  # El mínimo por discapacidad es la suma del del contribuyente y de los de sus
  # ascendientes y descendientes (art. 60, párrafo primero, LIRPF); el del contribuyente no
  # se prorratea (art. 61.1.ª).
  definition regional_disability_allowance equals
    taxpayer_disability_allowance
    + descendants_disability_allowance
    + ascendants_disability_allowance
```

## Artículo 56.3 LIRPF. Mínimo personal y familiar autonómico

```catala
scope CanariasPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es la suma del mínimo del contribuyente y
  # de los mínimos por descendientes, ascendientes y discapacidad, aquí con las cuantías del
  # art. 18 quater. Son cuatro importes legales ya redondeados: la suma no arrastra ninguna
  # cadena que redondear.
  label regional_personal_and_family_allowance_art_56_3
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + regional_descendants_allowance
    + regional_ascendants_allowance
    + regional_disability_allowance
```
