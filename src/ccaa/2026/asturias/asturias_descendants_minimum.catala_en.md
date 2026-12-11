> Module Asturias_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-AS-03 — Mínimo por descendientes y aumento por menor de tres años (art. 2 ter)

Mínimo por descendientes del gravamen autonómico del Principado de Asturias: las cuantías que el
art. 2 ter del Decreto Legislativo 2/2014, de 22 de octubre, por el que se aprueba el texto refundido
de las disposiciones legales del Principado de Asturias en materia de tributos cedidos por el Estado,
fija en lugar de las del art. 58 de la Ley 35/2006 (LIRPF), y el aumento por descendiente menor de
tres años del apartado 2, que la Ley 3/2025 eleva a 3.080 euros.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`),
líneas 203 a 221, y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 2200 a 2228, para las
normas comunes del art. 61 LIRPF que este mínimo hereda. Se omiten las notas de consolidación
`<small>` del art. 61, que son historial de reformas y no texto articulado, igual que en
`Minimo_personal`; del bloque fijado de la LIRPF no se transcriben los arts. 61 bis, 62 y 63 porque
no rigen este mínimo (el art. 61 bis está suprimido y los arts. 62 y 63 son la cuota íntegra estatal).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** El art. 2 ter.1 describe el mismo hecho generador que el
   art. 58.1 LIRPF —menor de 25 años o con discapacidad, convivencia y rentas no superiores a 8.000
   euros— y solo cambia los importes, así que este módulo no reclasifica a nadie: recibe de
   `Minimo_personal.AllowanceGeneratingDescendants` (W1-11) la lista ya depurada y se limita a
   reemplazar sus cuantías. El orden de la lista fija quién es «el primero», «el segundo»…, criterio
   que ya fijó la nota 2 de `Minimo_personal` para el art. 58.1, que tampoco lo establece.
2. **Edad.** Se calcula con `Fiscal_types.CompletedAge` y «menor de 3 años» del art. 2 ter.2 es
   `completed_age < 3` (ADR 003 §1.1), con la fecha de devengo como referencia de las circunstancias
   personales (art. 61.3.ª LIRPF). El llamador aporta fechas, no edades.
3. **Aumento por adopción o acogimiento (art. 2 ter.2, párrafo segundo).** El aumento se practica
   también, con independencia de la edad del menor, en el período impositivo de la inscripción en el
   Registro Civil o de la resolución judicial o administrativa y en los dos siguientes. Es el hecho
   `Minimo_personal.Descendant.adoption_or_foster_care_increase_period`, la ventana que fijó el
   ADR 004 §5, y es una regla estatal de aplicación del mínimo que la comunidad no deroga.
4. **Descendiente fallecido (art. 61.4.ª LIRPF y ADR 004 §4).** El art. 61.4.ª no aumenta ni reduce la
   cuantía del mínimo por descendientes: la **sustituye** por 2.400 euros anuales, y la Ley 3/2025 no
   fija cuantía asturiana propia para el fallecimiento. Por eso, en el mínimo autonómico, el
   descendiente fallecido computa por 2.400 euros y sin el aumento del art. 2 ter.2 —el art. 61.4.ª
   fija «la cuantía» de esa persona, que es la que el art. 2 ter.2 aumentaría—, igual que en
   `Minimo_personal` (nota 4) y en `Andalucia_minimum` y `Madrid_descendants_minimum`. La condición se
   escribe en positivo, `death_date != Absent`, y no como condición negativa de una regla general
   (`AGENTS.md` §1.2). Como esa rama no lee la edad, la edad del fallecido se computa a la fecha de
   fallecimiento (nota 4 de `Minimo_personal`) y no a la de devengo, para no inventar un aniversario
   posterior a la muerte.
5. **Prorrateo y redondeo único (art. 61.1.ª LIRPF).** La cuantía de cada descendiente se divide entre
   los contribuyentes con derecho a esa persona concreta (`taxpayers_sharing_minimum`, nota 3 de
   `Minimo_personal`), la división y la suma se arrastran en `decimal` y la conversión a `money` es
   única, con `$1.00 * …` al final (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1). El divisor se acota con
   `Integer.max` para que una entrada fuera de contrato (0 o negativa) no divida por cero, que es la
   precondición que el ADR 003 §4.4 deja al llamador.
6. **Lista vacía.** Sin descendientes con derecho no hay mínimo autonómico que sumar: la entrada puede
   venir vacía y su mínimo es `$0`.

Este módulo publica solo el mínimo por descendientes. La suma de los cuatro mínimos autonómicos
(el del contribuyente y por ascendientes de `W2-AS-02`, este y el de discapacidad de `W2-AS-04`) y
su modulación del art. 56.3 LIRPF entran como `regional_personal_and_family_allowance` en
`Asturias_scale` (`W2-AS-01`) y en `Asturias_tax_liability` (`W2-AS-20`).

## Artículo 2 ter. Mínimo por descendientes.

1\. El mínimo por descendientes será, por cada uno de ellos menor de 25 años o con discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros, de:

2.640 euros anuales por el primero.

2.970 euros anuales por el segundo.

4.400 euros anuales por el tercero.

4.950 euros anuales por el cuarto y siguientes.

A estos efectos, se asimilarán a los descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación civil aplicable. Asimismo, se asimilará a la convivencia con el contribuyente la dependencia respecto de este último, salvo cuando resulte de aplicación lo dispuesto en los artículos 64 y 75 de la “Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio”.

2\. Cuando el descendiente sea menor de 3 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 3.080 euros anuales.

En los supuestos de adopción o acogimiento, tanto preadoptivo como permanente, dicho aumento se producirá, con independencia de la edad del menor, en el período impositivo en que se inscriba en el Registro Civil y en los dos siguientes. Cuando la inscripción no sea necesaria, el aumento se podrá practicar en el período impositivo en que se produzca la resolución judicial o administrativa correspondiente y en los dos siguientes.

- <small>Se añade por el art. único.2 de la Ley 3/2025, de 19 de noviembre. [Ref. BOE-A-2025-25707](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-25707)</small>

## Artículo 61. Normas comunes para la aplicación del mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Para la determinación del importe de los mínimos a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, se tendrán en cuenta las siguientes normas:

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación del mínimo corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.

De las cinco normas, este mínimo aplica la 1.ª con el `taxpayers_sharing_minimum` de cada descendiente (primer párrafo, prorrateo por persona; el segundo, que atiende al grado de parentesco, queda fuera del alcance de este ticket), la 2.ª en `Minimo_personal.AllowanceGeneratingDescendants` (de donde llega la lista ya depurada), la 3.ª con `accrual_date` como fecha de referencia, la 4.ª con `death_date` y la cuantía de 2.400 euros, y la 5.ª no le alcanza, porque regula el mínimo por ascendientes.

## El `scope` del ticket

```catala-metadata
declaration scope AsturiasDescendantsMinimum:
  # Art. 2 ter.1: 2.640 euros anuales por el primero, 2.970 por el segundo, 4.400 por el
  # tercero y 4.950 por el cuarto y siguientes. Art. 2 ter.2: 3.080 euros anuales más si el
  # descendiente es menor de 3 años, y el mismo aumento, con independencia de la edad, en
  # el período impositivo en que se inscriba la adopción o el acogimiento y en los dos
  # siguientes.
  # El orden de la lista fija quién es «el primero», «el segundo»…: ni el art. 2 ter ni el
  # art. 61 LIRPF dan otro criterio (nota 2 de `Minimo_personal`). Precondición del
  # llamador: la lista llega ya filtrada por el art. 2 ter.1 (edad, discapacidad,
  # convivencia y rentas no superiores a 8.000 euros).
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal descendant_ages content list of integer
  internal amount_per_descendant content list of decimal
  internal increase_per_descendant content list of decimal
  output regional_descendants_allowance content money
```

## Cuantía del mínimo por descendientes

```catala
scope AsturiasDescendantsMinimum:
  # Decisiones 1, 2 y 4: la edad de cada descendiente a la fecha que fija el art. 61.3.ª
  # LIRPF, es decir la de devengo, salvo para el descendiente fallecido, cuya edad se
  # computa a la fecha de fallecimiento (nota 4 de `Minimo_personal`) porque un fallecido
  # no cumple años después de morir. En esa rama la edad no se lee igualmente: el art.
  # 61.4.ª fija la cuantía de esa persona.
  definition descendant_ages equals
    map each d among allowance_generating_descendants to
      (match d.death_date with pattern
       -- Absent:
         (output of Fiscal_types.CompletedAge with {
           -- birth_date: d.descendant_birth_date
           -- reference_date: accrual_date
         }).completed_age
       -- Present content death:
         (output of Fiscal_types.CompletedAge with {
           -- birth_date: d.descendant_birth_date
           -- reference_date: death
         }).completed_age)

  # Art. 2 ter.1: cuantía del ordinal que ocupa cada descendiente en la lista (decisión 1)
  # y sustitución por los 2.400 euros del art. 61.4.ª LIRPF si ha fallecido (decisión 4).
  # Art. 61.1.ª: prorrateo por persona entre los contribuyentes con derecho a esa persona,
  # con el divisor acotado a 1 para que una entrada fuera de contrato no divida por cero
  # (ADR 003 §4.4). La cadena se lleva en `decimal` (ADR 003 §3.c.1).
  definition amount_per_descendant equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_descendants, position in
       match slot with pattern
       # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y solo
       # cierra el tipo del `optional`.
       -- Absent: 0.0
       -- Present content d:
         (decimal of
           (if d.death_date != Absent then $2,400
            else if position = 1 then $2,640
            else if position = 2 then $2,970
            else if position = 3 then $4,400
            else $4,950))
         / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))

  # Art. 2 ter.2: 3.080 euros anuales cuando el descendiente es menor de tres años —3 años
  # cumplidos o más ya no son «menor de 3 años», ADR 003 §1.1— o cuando está en la ventana
  # de adopción o acogimiento del párrafo segundo, con independencia de la edad (decisión 3,
  # ADR 004 §5). El descendiente fallecido no lo percibe: el art. 61.4.ª fija su cuantía
  # entera (decisión 4). Prorrateo por persona del art. 61.1.ª en `decimal`, como el importe.
  definition increase_per_descendant equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_descendants, position in
       let age_slot equals List.nth_element of descendant_ages, position in
       match slot with pattern
       -- Absent: 0.0
       -- Present content d:
         (match age_slot with pattern
          # Tampoco se alcanza: las dos listas tienen la misma longitud.
          -- Absent: 0.0
          -- Present content age:
            (decimal of
              (if d.death_date != Absent then $0
               else if age < 3 or d.adoption_or_foster_care_increase_period
               then $3,080 else $0))
            / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))))

  # Art. 61.1.ª y ADR 003 §3.d.1: la suma de los dos tramos de la cadena se hace en
  # `decimal` y se convierte a `money` una sola vez. Sin descendientes con derecho la lista
  # está vacía y el mínimo es `$0` (decisión 6).
  definition regional_descendants_allowance equals
    $1.00 * ((Decimal.sum of amount_per_descendant)
             + (Decimal.sum of increase_per_descendant))
```
