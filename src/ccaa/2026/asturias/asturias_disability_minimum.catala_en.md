> Module Asturias_disability_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-AS-04 — Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quinquies)

Mínimo por discapacidad del gravamen autonómico del Principado de Asturias: el del contribuyente
(art. 2 quinquies.2), el de cada ascendiente y descendiente que genere derecho al mínimo de los
arts. 2 ter y 2 quater (art. 2 quinquies.3) y la suma de todos ellos (art. 2 quinquies.1).

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`: Decreto Legislativo 2/2014, de 22 de octubre, por el
que se aprueba el texto refundido de las disposiciones legales del Principado de Asturias en materia
de tributos cedidos por el Estado; commit `f5bc52e42410dd553485148208fe2b952c8d15cc`), con el texto
estatal de los arts. 59 y 60 de la Ley 35/2006 en que se apoya: el apartado 3 remite a los mínimos
de los arts. 58 y 59 y el apartado 4 reproduce la definición del art. 60.3. Se transcribe la
redacción vigente en 2026 —el art. 2 quinquies se añadió por el art. único.2 de la Ley 3/2025, de
19 de noviembre— y se omiten las notas `<small>` de consolidación, que no forman parte del texto
articulado, igual que en el resto de la Oleada 2. Del bloque del art. 2 quinquies se omite además el
encabezado de la sección 3.ª con sus dos notas, que introducen el artículo siguiente y no pertenecen
al artículo transcrito.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Quién es «persona con discapacidad» (art. 2 quinquies.4).** Es quien acredita un grado igual o
   superior al 33 por ciento, exactamente `Fiscal_types.DisabilityLevel` distinto de `None`: `None`
   no genera mínimo, `Between33And65` son 3.300 euros y `AtLeast65` son 9.900 euros. El módulo no
   declara un grado propio ni convierte porcentajes; el umbral del 65 por ciento es el constructor
   `AtLeast65`. El párrafo segundo del apartado 4 (pensionistas de incapacidad permanente y
   discapacidad declarada judicialmente) acredita el grado que corresponda y lo aporta el llamador
   ya resuelto en el `DisabilityLevel` de cada persona.
2. **Las cuantías se copian del texto fijado, no se derivan.** 3.300 y 9.900 euros son el literal
   del BOE. Aunque en Asturias 9.900 sea exactamente el triple de 3.300, el módulo no multiplica
   ninguna cuantía: la segunda se lee como cifra publicada, de modo que un cambio de redacción que
   rompiera esa proporción no pasaría inadvertido.
3. **El aumento por gastos de asistencia presupone el mínimo por discapacidad.** «Dicho mínimo se
   aumentará» (apartados 2 y 3, párrafos segundos) se refiere al mínimo de los párrafos primeros,
   que solo existe para quien acredita la discapacidad del apartado 4: sin grado acreditado no hay
   persona con discapacidad a la que la ley conceda el aumento. Es la misma lectura de
   `Minimo_personal.DisabilityAllowance` y de `Madrid_disability_minimum`, así que la ayuda de
   terceras personas se escribe junto a «tiene discapacidad» y no sola.
4. **Concurrencia de los dos supuestos del aumento.** «Necesitar ayuda de terceras personas o
   movilidad reducida» y «un grado igual o superior al 65 por ciento» pueden concurrir sobre el
   mismo mínimo y la consecuencia es la misma cuantía. Se modelan como excepciones **encadenadas**
   sobre la regla general que las concede (AGENTS.md §1.2 y ADR 003 §4.3), en el orden del texto,
   nunca como hermanas y nunca con un `not` que silencie el conflicto.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** La cuantía del contribuyente, la del aumento y la
   de cada ascendiente o descendiente se componen en `decimal`, el prorrateo del art. 61.1.ª LIRPF
   se hace también en `decimal` y la conversión a `money` es una sola, al final, con `$1.00 * …`. Un
   redondeo por persona se apartaría del céntimo cuando la cuantía no es divisible por el número de
   contribuyentes con derecho.
6. **Prorrateo del art. 61.1.ª LIRPF.** La norma autonómica fija la cuantía, no la regla de
   concurrencia: cuando dos o más contribuyentes tienen derecho al mínimo por el mismo ascendiente o
   descendiente, su importe se prorratea entre ellos por partes iguales. Cada
   `Minimo_personal.Ascendant` y cada `Minimo_personal.Descendant` llevan su propio
   `taxpayers_sharing_minimum` (entero ≥ 1, precondición del `scope`) y la división se protege con
   `Integer.max of 1, …`, de modo que un valor fuera de contrato no divide por cero. El mínimo del
   contribuyente sobre sí mismo no se prorratea.
7. **Sin nuevo filtrado de los requisitos de derecho (arts. 2 ter, 2 quater, 58.1, 59.1, 61.2.ª y
   61.5.ª LIRPF).** Las listas `allowance_generating_descendants` y `allowance_generating_ascendants`
   llegan ya depuradas por los arts. 2 ter y 2 quater (es la precondición que declara la
   `catala-metadata`), así que este módulo no vuelve a aplicar la edad, la convivencia, el umbral de
   rentas ni la exclusión por declaración. Sí aplica el requisito propio del art. 2 quinquies.3:
   solo la persona **con discapacidad** genera el mínimo («que sean personas con discapacidad,
   cualquiera que sea su edad»), porque el mínimo por descendientes y por ascendientes no exige
   discapacidad y la lista de entrada no viene filtrada por ese hecho.
8. **El art. 61.4.ª LIRPF no se aplica a este mínimo (ADR 004 §4).** El art. 61.4.ª sustituye «la
   cuantía» del mínimo **por descendientes o ascendientes** de los arts. 58 y 59 por 2.400 o 1.150
   euros anuales cuando la persona ha fallecido; el mínimo por discapacidad de ascendientes y
   descendientes es otro de los cuatro mínimos que suma el art. 56.3 LIRPF y el art. 61.4.ª no lo
   nombra. Un ascendiente o descendiente con discapacidad fallecido dentro del período impositivo
   computa aquí por las cuantías del art. 2 quinquies.3, con el grado acreditado a la fecha de su
   fallecimiento, que aporta el llamador. Por eso el `scope` no necesita `accrual_date` ni
   `death_date`: el art. 2 quinquies no condiciona el mínimo a la edad («cualquiera que sea su
   edad») ni al momento del fallecimiento.
9. **Alcance del `scope`.** Publica solo la suma autonómica del art. 2 quinquies.1. El incremento o
   disminución del art. 56.3 LIRPF y la suma de los cuatro mínimos autonómicos se cierran en
   `Asturias_scale.AsturiasGrossTax` (W2-AS-01); el mínimo estatal sigue en `Minimo_personal`. Las
   cuantías coinciden con las del art. 60 LIRPF, pero se transcriben de la norma autonómica y no por
   remisión a la estatal, así que el módulo no llama a `Minimo_personal.DisabilityAllowance`.

## Artículo 2 quinquies. Mínimo por discapacidad.

1\. El mínimo por discapacidad será la suma del mínimo por discapacidad del contribuyente y del mínimo por discapacidad de ascendientes y descendientes.

2\. El mínimo por discapacidad del contribuyente será de 3.300 euros anuales cuando sea una persona con discapacidad y 9.900 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.300 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

3\. El mínimo por discapacidad de ascendientes o descendientes será de 3.300 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de la "Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio", que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.900 euros anuales, por cada uno de ellos que acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.300 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

4\. A los efectos de este impuesto, tendrán la consideración de personas con discapacidad los contribuyentes que acrediten, en las condiciones que reglamentariamente se establezcan, un grado de discapacidad igual o superior al 33 por ciento.

En particular, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez, y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por ciento cuando se trate de personas cuya incapacidad sea declarada judicialmente, aunque no alcance dicho grado.

Los apartados 2 y 3 forman el mínimo del contribuyente y el de cada ascendiente o descendiente con
discapacidad: la regla general de cada cuantía es la del párrafo primero de su apartado y cada
aumento es excepción de ella (decisión 4). El importe del contribuyente no se prorratea y el de cada
persona se divide entre los contribuyentes con derecho (decisión 6). El apartado 1 no añade ninguna
cuantía: es la suma que publica la salida del `scope`.

## Texto estatal fijado: artículos 59 y 60 de la Ley 35/2006

El apartado 3 remite a los ascendientes y descendientes «que generen derecho a la aplicación del
mínimo a que se refieren los artículos 58 y 59» de la Ley del Impuesto, y el apartado 4 reproduce la
definición de persona con discapacidad del art. 60.3. Se transcriben los dos artículos del texto
fijado de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma `LIRPF_35_2006`, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`).

### Artículo 59. Mínimo por ascendientes.

1\. El mínimo por ascendientes será de 1.150 euros anuales, por cada uno de ellos mayor de 65 años o con discapacidad cualquiera que sea su edad que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros.

Entre otros casos, se considerará que conviven con el contribuyente los ascendientes con discapacidad que, dependiendo del mismo, sean internados en centros especializados.

2\. Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 1.400 euros anuales.

### Artículo 60. Mínimo por discapacidad.

El mínimo por discapacidad será la suma del mínimo por discapacidad del contribuyente y del mínimo por discapacidad de ascendientes y descendientes.

1\. El mínimo por discapacidad del contribuyente será de 3.000 euros anuales cuando sea una persona con discapacidad y 9.000 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

2\. El mínimo por discapacidad de ascendientes o descendientes será de 3.000 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de esta Ley, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.000 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

3\. A los efectos de este Impuesto, tendrán la consideración de personas con discapacidad los contribuyentes que acrediten, en las condiciones que reglamentariamente se establezcan, un grado de discapacidad igual o superior al 33 por ciento.

En particular, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por ciento, cuando se trate de personas cuya incapacidad sea declarada judicialmente, aunque no alcance dicho grado.

Las cuantías estatales (3.000 y 9.000 euros) son las que el art. 2 quinquies eleva a 3.300 y 9.900
en el gravamen autonómico; la estructura de apartados es la misma y por eso la lectura de las
decisiones 3, 4 y 8 vale para los dos textos.

```catala-metadata
declaration scope AsturiasDisabilityMinimum:
  # Art. 2 quinquies.1: el mínimo por discapacidad es la suma del mínimo por discapacidad
  # del contribuyente y del de ascendientes y descendientes. Art. 2 quinquies.2: 3.300 euros
  # anuales, 9.900 desde el 65 por ciento, y 3.300 euros más en concepto de gastos de
  # asistencia. Art. 2 quinquies.3: las mismas cuantías por cada ascendiente o descendiente
  # con discapacidad que genere derecho al mínimo de los arts. 58 y 59 LIRPF. Art. 2
  # quinquies.4: es persona con discapacidad quien acredita un grado igual o superior al
  # 33 por ciento, que es `Fiscal_types.DisabilityLevel` distinto de `None`.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_requires_assistance_or_reduced_mobility content boolean
  # Precondición del llamador: las listas llegan ya filtradas por los arts. 2 ter y 2
  # quater —solo quienes generan derecho al mínimo por descendientes o ascendientes—, que
  # es lo que exige el art. 2 quinquies.3.
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal taxpayer_amount content decimal
  internal taxpayer_assistance_increase content decimal
  internal relative_amounts content list of decimal
  output regional_disability_allowance content money
```

```catala
scope AsturiasDisabilityMinimum:
  # Art. 2 quinquies.2 y art. 60.1 y 60.3 LIRPF: 3.300 euros anuales cuando el
  # contribuyente es persona con discapacidad, que es acreditar un grado igual o
  # superior al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label taxpayer_amount_art_2_quinquies_2_base
  definition taxpayer_amount equals 0.0

  label taxpayer_amount_art_2_quinquies_2
  exception taxpayer_amount_art_2_quinquies_2_base
  definition taxpayer_amount
  under condition taxpayer_disability_level != None
  consequence equals decimal of $3,300

  # Art. 2 quinquies.2, segunda cuantía: 9.900 euros cuando se acredita un grado
  # igual o superior al 65 por ciento. Es la cifra del BOE, que se copia (decisión
  # 2); el módulo no la deriva del triple de 3.300.
  label taxpayer_amount_art_2_quinquies_2_severe
  exception taxpayer_amount_art_2_quinquies_2
  definition taxpayer_amount
  under condition taxpayer_disability_level = AtLeast65
  consequence equals decimal of $9,900

  # Art. 2 quinquies.2, párrafo segundo, y art. 60.1, párrafo segundo, LIRPF: el
  # mínimo se aumenta en 3.300 euros en concepto de gastos de asistencia. El
  # aumento presupone el mínimo del párrafo primero (decisión 3): sin grado
  # acreditado no hay persona con discapacidad a la que la ley se lo conceda
  # (apartado 4).
  label taxpayer_assistance_increase_art_2_quinquies_2_base
  definition taxpayer_assistance_increase equals 0.0

  label taxpayer_assistance_increase_art_2_quinquies_2
  exception taxpayer_assistance_increase_art_2_quinquies_2_base
  definition taxpayer_assistance_increase
  under condition
    taxpayer_disability_level != None
    and taxpayer_requires_assistance_or_reduced_mobility
  consequence equals decimal of $3,300

  # Art. 2 quinquies.2, párrafo segundo, segunda causa del aumento: el grado igual
  # o superior al 65 por ciento se concede aunque no acredite ayuda de terceras
  # personas (decisión 4). Es excepción de la anterior y no su hermana, porque las
  # dos causas pueden concurrir sobre el mismo mínimo.
  label taxpayer_assistance_increase_art_2_quinquies_2_severe
  exception taxpayer_assistance_increase_art_2_quinquies_2
  definition taxpayer_assistance_increase
  under condition taxpayer_disability_level = AtLeast65
  consequence equals decimal of $3,300

  # Art. 2 quinquies.3 y art. 60.2 y 60.3 LIRPF: 3.300 euros por cada ascendiente
  # o descendiente con discapacidad, 9.900 euros si acredita el 65 por ciento y
  # 3.300 euros más en concepto de gastos de asistencia por cada uno (decisión 3).
  # Solo generan el mínimo las personas con discapacidad (decisión 7) y su importe
  # se prorratea entre los contribuyentes con derecho (art. 61.1.ª LIRPF, decisión
  # 6) en `decimal`, sin redondear por persona.
  definition relative_amounts equals
    (map each d among (list of d among allowance_generating_descendants such that
                         d.disability_level != None)
       to
       (decimal of
          ((if d.disability_level = AtLeast65 then $9,900 else $3,300)
           + (if d.disability_level = AtLeast65
                 or d.requires_assistance_or_reduced_mobility
                then $3,300 else $0)))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))
    ++
    (map each a among (list of a among allowance_generating_ascendants such that
                         a.disability_level != None)
       to
       (decimal of
          ((if a.disability_level = AtLeast65 then $9,900 else $3,300)
           + (if a.disability_level = AtLeast65
                 or a.requires_assistance_or_reduced_mobility
                then $3,300 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  # Art. 2 quinquies.1 y art. 60, párrafo primero, LIRPF: el mínimo por
  # discapacidad es la suma del del contribuyente y de los de sus ascendientes y
  # descendientes. La cadena se compone en `decimal` y se convierte a `money` una
  # sola vez (ADR 003 §3.c.1 y §3.d.1).
  definition regional_disability_allowance equals
    $1.00 * ((taxpayer_amount + taxpayer_assistance_increase)
             + (Decimal.sum of relative_amounts))
```
