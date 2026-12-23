> Module Madrid_minimum_2022
> Using Fiscal_types
> Using Minimo_personal

# Madrid 2022 — mínimos personales y familiares autonómicos

###### Artículo 2. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.777,55 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.197,15 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.457,40 euros anuales.




###### Artículo 2 bis. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.498,40 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.810,70 euros anuales por el segundo.

c) 4.400 euros anuales por el tercero.

d) 4.950 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de tres años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 2.914,80 euros anuales.



###### Artículo 2 ter. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.197,15 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.457,40 euros anuales.



###### Artículo 2 quater. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.123 euros anuales cuando sea una persona con discapacidad y 9.369 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.123 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

b) El mínimo por discapacidad de ascendientes o descendientes será de 3.123 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.369 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.123 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

```catala-metadata
declaration scope MadridTaxpayerPersonalAllowance2022:
  # Art. 2 a) y b): 5.956,65 euros anuales y los aumentos de 1.234,26 euros
  # (más de 65 años) y 1.502,58 euros (más de 75 años).
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope MadridTaxpayerPersonalAllowance2022:
  # Art. 61.3.ª LIRPF: las circunstancias personales y familiares se determinan a
  # la fecha de devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  label general_minimum_art_2_a
  definition regional_taxpayer_personal_allowance equals $5,777.55

  # Art. 2 b): «edad superior a 65 años» se aplica con 65 años cumplidos (ADR 002 y
  # ADR 003 §1.3).
  label over_65_increase_art_2_b
  exception general_minimum_art_2_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,777.55 + $1,197.15

  # Art. 2 b), segundo inciso: el aumento por más de 75 años es adicional al de 65.
  label over_75_additional_increase_art_2_b
  exception over_65_increase_art_2_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,777.55 + $1,197.15 + $1,457.40
```

```catala-metadata
declaration scope MadridAscendantsAllowance2022:
  # Art. 2 ter: 1.234,26 euros anuales por ascendiente, con un aumento de
  # 1.502,58 euros cuando es mayor de 75 años.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal amount_per_ascendant content list of decimal
  output regional_ascendants_allowance content money
```

```catala
scope MadridAscendantsAllowance2022:
  # Art. 2 ter a) y b): 1.234,26 euros anuales por ascendiente, más 1.502,58 euros
  # cuando es mayor de 75 años (ADR 002). El aumento de la letra b) modifica el
  # importe de cada elemento de la lista y Catala 1.3.2 no admite una etiqueta por
  # elemento, así que se aplica con una condición explícita dentro del recorrido y
  # nunca con un `not` para silenciar conflictos (`Minimo_personal`, nota 8). El
  # prorrateo del art. 61.1.ª LIRPF se lleva en `decimal` hasta la conversión final
  # a `money` (ADR 003 §3.c.1) y el número de contribuyentes se acota a 1 para no
  # dividir por cero (decisión 2).
  label ascendant_amount_art_2_ter_a
  definition amount_per_ascendant equals
    map each a among allowance_generating_ascendants to
      (let age_reference equals
         match a.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (decimal of
          ($1,197.15
            + (if (output of Fiscal_types.CompletedAge with {
                    -- birth_date: a.ascendant_birth_date
                    -- reference_date: age_reference
                  }).completed_age >= 75
                then $1,457.40 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido la cuantía es de
  # 1.150 euros anuales; Madrid no fija una cuantía propia para ese supuesto.
  label deceased_ascendant_amount_art_61_4
  exception ascendant_amount_art_2_ter_a
  definition amount_per_ascendant
  under condition
    exists a among allowance_generating_ascendants such that a.death_date != Absent
  consequence equals
    map each a among allowance_generating_ascendants to
      (let age_reference equals
         match a.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (decimal of
          (if a.death_date != Absent then $1,150
           else
             $1,197.15
               + (if (output of Fiscal_types.CompletedAge with {
                       -- birth_date: a.ascendant_birth_date
                       -- reference_date: age_reference
                     }).completed_age >= 75
                   then $1,457.40 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  definition regional_ascendants_allowance equals
    $1.00 * (Decimal.sum of amount_per_ascendant)
```

```catala-metadata
declaration scope MadridDescendantsAllowance2022:
  # Art. 2 bis: 2.575,85 euros por el primero, 2.897,83 por el segundo, 4.400
  # por el tercero y 4.950 por el cuarto y siguientes, con un aumento de
  # 3.005,16 euros cuando el descendiente es menor de tres años.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal entitled_descendants content list of Minimo_personal.Descendant
  internal amount_per_descendant content list of decimal
  output regional_descendants_allowance content money
```

```catala
scope MadridDescendantsAllowance2022:
  # Decisiones 1 y 8: la lista de entrada llega ya depurada por
  # `Minimo_personal.AllowanceGeneratingDescendants`, así que se lee tal cual —el
  # módulo no la vuelve a recorrer— y este módulo solo sustituye sus importes. No
  # hay sub-scope: la entrada repite su resultado (simétrico a `Galicia_minimum`).
  definition entitled_descendants equals allowance_generating_descendants

  # Art. 2 bis: cuantía del ordinal de cada descendiente (decisiones 2 y 3), el
  # aumento de 3.005,16 euros si es menor de tres años y la cuantía de 2.400
  # euros del art. 61.4.ª LIRPF si ha fallecido (ADR 004 §4), prorrateada entre
  # los contribuyentes con derecho (art. 61.1.ª, decisión 4). La cadena se lleva
  # en `decimal` y el redondeo a `money` es único, al final (ADR 003 §3.c.1).
  definition amount_per_descendant equals
    map each position among
      (List.sequence of 1, ((number of entitled_descendants) + 1)) to
      (let slot equals List.nth_element of entitled_descendants, position in
       match slot with pattern
       # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y
       # solo cierra el tipo del `optional`.
       -- Absent: 0.0
       -- Present content d:
         (decimal of
            (if d.death_date != Absent then $2,400
             else
               ((if position = 1 then $2,498.40
                 else if position = 2 then $2,810.70
                 else if position = 3 then $4,400
                 else $4,950)
                # En esta rama no hay fallecimiento, así que la fecha de
                # referencia de la edad es, por construcción, la de devengo
                # (art. 61.3.ª LIRPF). El aumento alcanza también la ventana de
                # adopción o acogimiento del art. 58.2 LIRPF, párrafo segundo: es una
                # regla estatal de aplicación del mínimo que la comunidad no sustituye
                # (ADR 004 §5; mismo criterio que Galicia, W2-GA-02).
                + (if d.adoption_or_foster_care_increase_period
                    or (output of Fiscal_types.CompletedAge with {
                      -- birth_date: d.descendant_birth_date
                      -- reference_date: accrual_date
                    }).completed_age < 3
                   then $2,914.80 else $0))))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))

  definition regional_descendants_allowance equals
    $1.00 * (Decimal.sum of amount_per_descendant)
```

```catala-metadata
declaration scope MadridDisabilityAllowance2022:
  # Art. 2 quater a) y b): 3.219,81 euros anuales, 9.659,44 euros desde el 65 %
  # y un aumento de 3.219,81 euros por gastos de asistencia.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_requires_assistance_or_reduced_mobility content boolean
  # Art. 2 quater c) y d): por cada ascendiente o descendiente con discapacidad.
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal taxpayer_amount content decimal
  internal taxpayer_assistance_increase content decimal
  internal relative_amounts content list of decimal
  output regional_disability_allowance content money
```

```catala
scope MadridDisabilityAllowance2022:
  # Art. 2 quater a) y art. 60.1 y 60.3 LIRPF: 3.219,81 euros anuales cuando el
  # contribuyente es persona con discapacidad, que es acreditar un grado igual o
  # superior al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label taxpayer_amount_art_2_quater_a_base
  definition taxpayer_amount equals 0.0

  label taxpayer_amount_art_2_quater_a
  exception taxpayer_amount_art_2_quater_a_base
  definition taxpayer_amount
  under condition taxpayer_disability_level != None
  consequence equals decimal of $3,123

  # Art. 2 quater a), segunda cuantía: 9.659,44 euros cuando se acredita un grado
  # igual o superior al 65 por ciento. Es la cifra del BOE, no el triple de
  # 3.219,81 (decisión 2).
  label taxpayer_amount_art_2_quater_a_severe
  exception taxpayer_amount_art_2_quater_a
  definition taxpayer_amount
  under condition taxpayer_disability_level = AtLeast65
  consequence equals decimal of $9,369

  # Art. 2 quater b) y art. 60.1, párrafo segundo LIRPF: el mínimo se aumenta en
  # 3.219,81 euros en concepto de gastos de asistencia. El aumento presupone el
  # mínimo de la letra a) (decisión 3): sin grado acreditado no hay persona con
  # discapacidad a la que la ley se lo conceda (art. 60.3).
  label taxpayer_assistance_increase_art_2_quater_b_base
  definition taxpayer_assistance_increase equals 0.0

  label taxpayer_assistance_increase_art_2_quater_b
  exception taxpayer_assistance_increase_art_2_quater_b_base
  definition taxpayer_assistance_increase
  under condition
    taxpayer_disability_level != None
    and taxpayer_requires_assistance_or_reduced_mobility
  consequence equals decimal of $3,123

  # Art. 2 quater b), segunda causa del aumento: el grado igual o superior al 65
  # por ciento se concede aunque no acredite ayuda de terceras personas (decisión
  # 4). Es excepción de la anterior y no su hermana, porque las dos causas pueden
  # concurrir sobre el mismo mínimo.
  label taxpayer_assistance_increase_art_2_quater_b_severe
  exception taxpayer_assistance_increase_art_2_quater_b
  definition taxpayer_assistance_increase
  under condition taxpayer_disability_level = AtLeast65
  consequence equals decimal of $3,123

  # Art. 2 quater c) y d) y art. 60.2 y 60.3 LIRPF: 3.219,81 euros por cada
  # ascendiente o descendiente con discapacidad, 9.659,44 euros si acredita el 65
  # por ciento y 3.219,81 euros más en concepto de gastos de asistencia por cada
  # uno (decisión 3). Solo generan el mínimo las personas con discapacidad
  # (decisión 7) y su importe se prorratea entre los contribuyentes con derecho
  # (art. 61.1.ª LIRPF, decisión 6) en `decimal`, sin redondear por persona.
  definition relative_amounts equals
    (map each d among (list of d among allowance_generating_descendants such that
                         d.disability_level != None)
       to
       (decimal of
          ((if d.disability_level = AtLeast65 then $9,369 else $3,123)
           + (if d.disability_level = AtLeast65
                 or d.requires_assistance_or_reduced_mobility
                then $3,123 else $0)))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))
    ++
    (map each a among (list of a among allowance_generating_ascendants such that
                         a.disability_level != None)
       to
       (decimal of
          ((if a.disability_level = AtLeast65 then $9,369 else $3,123)
           + (if a.disability_level = AtLeast65
                 or a.requires_assistance_or_reduced_mobility
                then $3,123 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  # Art. 60, párrafo primero, LIRPF (cuya cuantía sustituye el art. 2 quater): el
  # mínimo por discapacidad es la suma del del contribuyente y de los de sus
  # ascendientes y descendientes. La cadena se compone en `decimal` y se convierte
  # a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1).
  definition regional_disability_allowance equals
    $1.00 * ((taxpayer_amount + taxpayer_assistance_increase)
             + (Decimal.sum of relative_amounts))
```
