> Module LaRioja_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-LR-02 — Mínimo personal y familiar autonómico: el incremento del 10 % del mínimo por discapacidad de descendientes (art. 31 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`): Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones
legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y tributos cedidos. De
la Ley 35/2006 (LIRPF) se copian de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(`BOE-A-2006-20764`) los arts. 60 y 61, que el art. 31 bis no modifica. Las notas `<small>` de
consolidación del BOE se copian como citas sangradas, sin el `>` inicial: no son texto articulado y
Catala lee cualquier `>` inicial como directiva de módulo.

El art. 31 bis **sustituye cuantías**, no supuestos: «se incrementa en un 10 % el mínimo por
discapacidad de descendientes establecido en el artículo 60.2 de la Ley 35/2006» y a continuación
publica las dos cifras resultantes, 3.300 y 9.900 euros anuales. El aumento de 3.000 euros «en
concepto de gastos de asistencia» del párrafo segundo del art. 60.2 no se modifica y sigue siendo el
estatal; el grado del 33 % del art. 60.3, el derecho al mínimo de los arts. 58 y 59, el prorrateo del
art. 61.1.ª y la exclusión del art. 61.2.ª llegan ya depurados de `Minimo_personal` (W1-11). Este
módulo, por tanto, no reclasifica a nadie: recibe la lista de descendientes con derecho y sustituye
la cuantía de cada uno de los que son personas con discapacidad.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Las cuantías se copian, no se derivan.** El art. 31 bis publica 3.300 y 9.900 euros anuales;
   el módulo no multiplica 3.000 ni 9.000 por 1,10. La cifra del 10 % es la justificación del
   incremento, no una operación que el contribuyente deba reproducir, y escribirla como producto
   añadiría un redondeo que la ley no manda (ADR 003 §3.d.1).
2. **Solo el descendiente con discapacidad aporta cuantía.** El art. 60.2 LIRPF, cuya letra no
   cambia, concede el mínimo «por cada uno de los descendientes o ascendientes que generen derecho a
   la aplicación del mínimo a que se refieren los artículos 58 y 59 de esta Ley, que sean personas
   con discapacidad»; ser persona con discapacidad es acreditar un grado igual o superior al 33 por
   ciento (art. 60.3), que es `Fiscal_types.DisabilityLevel` distinto de `None`. Un descendiente con
   derecho al mínimo del art. 58 y sin grado acreditado aporta $0 y su posición de la lista se
   conserva, para que el prorrateo del art. 61.1.ª cruce las dos listas por posición.
3. **El aumento por gastos de asistencia sigue la regla estatal.** El art. 31 bis no toca el párrafo
   segundo del art. 60.2: 3.000 euros anuales por cada descendiente que acredite necesitar ayuda de
   terceras personas o movilidad reducida, o un grado igual o superior al 65 por ciento. Es la misma
   lectura que aplica `Minimo_personal.DisabilityAllowance`, y el grado del 65 % lo concede por sí
   solo, de modo que los dos supuestos del aumento concurren sobre la misma cuantía y se resuelven
   con una disyunción, sin duplicar el importe.
4. **Un solo redondeo (ADR 003 §3.d.1).** La cuantía de cada descendiente (art. 31 bis más el aumento
   del art. 60.2) se compone en `money` con importes legales exactos y se prorratea entre los
   contribuyentes con derecho en `decimal`; la suma de las partes se convierte a `money` una sola vez
   al final. Redondear cada parte por separado se apartaría del céntimo: 3.300 / 7 + 9.900 / 7 son
   1.885,71 euros con un único redondeo y 1.885,72 con dos.
5. **Prorrateo del art. 61.1.ª LIRPF.** Cuando dos o más contribuyentes tienen derecho al mínimo por
   el mismo descendiente, su importe se prorratea entre ellos por partes iguales. Cada
   `Minimo_personal.Descendant` lleva su propio `taxpayers_sharing_minimum` (entero ≥ 1,
   precondición del `scope`) y la división se protege con `Integer.max of (n, 1)`, de modo que un
   valor fuera de contrato no divide por cero. La fracción que prorratea es 1 / n y por eso nunca sale
   del intervalo `[0, 1]` (ADR 003 §3.e.2).
6. **Art. 61.3.ª LIRPF: la fecha de devengo.** El `scope` recibe `accrual_date` porque el art. 61.3.ª
   determina las circunstancias personales y familiares «en la fecha de devengo del Impuesto» y el
   art. 31 bis remite a los requisitos de los arts. 60 y 61. Quien llama tiene que haber depurado la
   lista con esa misma fecha, pasándola a `Minimo_personal.AllowanceGeneratingDescendants`; por eso
   el módulo no vuelve a comparar edades ni fechas de fallecimiento y declara la entrada como
   contrato, no como cálculo.
7. **Art. 61.4.ª LIRPF: el descendiente fallecido.** Ningún precepto de La Rioja sustituye la cuantía
   del art. 61.4.ª (ADR 004 §4), que además grava el mínimo por descendientes del art. 58 y no el
   mínimo por discapacidad de los arts. 60.2 y 60.3. La cuantía de 2.400 euros del fallecido la
   aplica `Minimo_personal` en su propio mínimo, y este módulo no la recibe ni la recalcula.
8. **Cierre del mínimo personal y familiar autonómico (art. 56.3 LIRPF).** El mínimo del
   contribuyente (art. 57), el de descendientes (art. 58), el de ascendientes (art. 59) y el de
   discapacidad del contribuyente y de ascendientes (arts. 60.1 y 60.2, párrafo segundo) son los
   estatales: ninguna norma riojana aprueba cuantías propias para 2026 (el art. 31 ter no ha
   deflactado nada). El `scope` de cierre **resta** el mínimo estatal por discapacidad de
   descendientes y **suma** el riojano en lugar de recalcular los cuatro mínimos, para no duplicar
   cuantías estatales ni reescribir el art. 60.1 (AGENTS.md §1.3). El suelo en `$0` de ADR 003 §4.1
   no se aplica aquí: no es una deducción en cuota, sino un mínimo personal y familiar cuyos sumandos
   son cuantías legales positivas.

## Artículo 31 bis. Modificación del mínimo por descendientes discapacitados.

De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementa en un 10 % el mínimo por discapacidad de descendientes establecido en el artículo 60.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

Así, el mínimo por discapacidad de descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros anuales cuando se acredite un grado de discapacidad igual o superior al 65 %.

No se modifica la cuantía del concepto ‘gastos de asistencia’ regulado en el párrafo segundo del mencionado artículo 60.2 de la Ley del Impuesto sobre la Renta de las Personas Físicas.

Para tener derecho a este incremento deberán cumplirse los requisitos establecidos en los artículos 60 y 61 de la Ley del Impuesto sobre la Renta, y acreditarse el grado de discapacidad.

  <small>Se añade por el art. 1.2 de la Ley 2/2018, de 30 de enero de 2018. [Ref. BOE-A-2018-1917](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1917)</small>

  <small>Téngase en cuenta que esta modificación entra en vigor desde el 1 de enero de 2018, según establece la disposición final única de la citada Ley.</small>

## Artículos 60 y 61 de la Ley 35/2006. Cuantías estatales que el art. 31 bis no cambia.

El art. 31 bis remite a los arts. 60 y 61 de la LIRPF para los supuestos, el aumento por gastos de
asistencia y el prorrateo. Se copian a continuación los dos preceptos fijados.

###### Artículo 60. Mínimo por discapacidad.

El mínimo por discapacidad será la suma del mínimo por discapacidad del contribuyente y del mínimo por discapacidad de ascendientes y descendientes.

1\. El mínimo por discapacidad del contribuyente será de 3.000 euros anuales cuando sea una persona con discapacidad y 9.000 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

2\. El mínimo por discapacidad de ascendientes o descendientes será de 3.000 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de esta Ley, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.000 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.000 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

3\. A los efectos de este Impuesto, tendrán la consideración de personas con discapacidad los contribuyentes que acrediten, en las condiciones que reglamentariamente se establezcan, un grado de discapacidad igual o superior al 33 por ciento.

En particular, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por ciento, cuando se trate de personas cuya incapacidad sea declarada judicialmente, aunque no alcance dicho grado.

###### Artículo 61. Normas comunes para la aplicación del mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Para la determinación del importe de los mínimos a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, se tendrán en cuenta las siguientes normas:

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación del mínimo corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.

La norma 1.ª se aplica con el `taxpayers_sharing_minimum` de cada descendiente (primer párrafo y
decisión 5; el segundo párrafo, del grado de parentesco, es de `Minimo_personal`); la norma 2.ª ya
viene aplicada en la lista que recibe el `scope` (`AllowanceGeneratingDescendants`, W1-11); la 3.ª es
el contrato de `accrual_date` (decisión 6); la 4.ª no alcanza al mínimo por discapacidad (decisión
7); y la 5.ª es del mínimo por ascendientes, que este ticket no modela.

## Los dos `scope` del ticket

La `catala-metadata` está congelada por el Planner (`docs/wave2_backlog/la_rioja.json`, ticket
`W2-LR-02`, huella `18a7fc51e88b8511f13c645642920dc7a315fe1d1b8ba0b56c4fcc243faa7169`) y se copia
completa y sin cambios.

```catala-metadata
declaration scope LaRiojaDescendantsDisabilityAllowance:
  # Art. 31 bis de la Ley 10/2017: «se incrementa en un 10 % el mínimo por discapacidad de
  # descendientes establecido en el artículo 60.2 de la Ley 35/2006»; «el mínimo por
  # discapacidad de descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros
  # anuales cuando se acredite un grado de discapacidad igual o superior al 65 %». El aumento de
  # 3.000 euros «en concepto de gastos de asistencia» no se modifica.
  # Arts. 60.2, 60.3 y 61 LIRPF: los supuestos y el prorrateo siguen siendo estatales.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal descendants_disability_amounts content list of money
  internal descendants_prorated_disability_amounts content list of decimal
  output regional_descendants_disability_allowance content money

declaration scope LaRiojaPersonalAndFamilyAllowance:
  # Arts. 56.3, 57, 58, 59 y 60 LIRPF: el mínimo del contribuyente, el de descendientes, el de
  # ascendientes y el de discapacidad del contribuyente y de ascendientes son los estatales; el
  # art. 31 bis solo cambia el de discapacidad de descendientes. La Ley 10/2017 no aprueba
  # cuantías propias para 2026 (el art. 31 ter no ha deflactado nada) ni una cuantía propia para
  # el fallecido del art. 61.4.ª (ADR 004 §4).
  input state_personal_and_family_allowance content money
  input state_descendants_disability_allowance content money
  input regional_descendants_disability_allowance content money
  output regional_personal_and_family_allowance content money
```

Contrato de las entradas del primer `scope`: `accrual_date` es la fecha de devengo del Impuesto
(art. 61.3.ª) con la que el llamador ha depurado la lista; `allowance_generating_descendants` es la
salida `allowance_generating_descendants` de `Minimo_personal.AllowanceGeneratingDescendants`
(W1-11), ya filtrada por convivencia, umbral de rentas del art. 58.1 y exclusión del art. 61.2.ª, y
con un `taxpayers_sharing_minimum` ≥ 1 por persona.

### Cuantía por descendiente con discapacidad (art. 31 bis)

`descendants_disability_amounts` publica la cuantía legal de cada posición de la lista: tiene la misma
longitud y el mismo orden que `allowance_generating_descendants`, con $0 en los descendientes que no
tienen grado acreditado (decisión 2). Así el prorrateo del art. 61.1.ª cruza las dos listas por
posición con `List.sequence` y `List.nth_element`, que es el recurso de `Valencia_minimum` para un
`ordinal` que Catala 1.3.2 no permite recorrer de otra forma.

```catala
scope LaRiojaDescendantsDisabilityAllowance:
  # Art. 31 bis: 3.300 euros anuales por el descendiente con discapacidad y 9.900 euros cuando
  # acredite un grado igual o superior al 65 por ciento (la segunda cuantía sustituye a la
  # primera, no se suma a ella). El art. 60.2, párrafo segundo, de la LIRPF no se modifica: 3.000
  # euros más en concepto de gastos de asistencia por el descendiente que acredite necesitar
  # ayuda de terceras personas o movilidad reducida, o el grado del 65 %, que lo concede por sí
  # solo y no duplica el aumento. El descendiente con derecho al mínimo del art. 58 y sin grado
  # acreditado (art. 60.2: «que sean personas con discapacidad») aporta $0.
  definition descendants_disability_amounts equals
    map each d among allowance_generating_descendants to
      (if d.disability_level = None then $0
       else
         (if d.disability_level = AtLeast65 then $9,900 else $3,300)
         + (if d.disability_level = AtLeast65
               or d.requires_assistance_or_reduced_mobility
              then $3,000 else $0))

  # Art. 61.1.ª LIRPF: el prorrateo es por persona, con el número de contribuyentes con derecho a
  # ese descendiente concreto (decisión 5), acotado a 1 para que un valor fuera de contrato no
  # divida por cero. La parte se arrastra en `decimal` y no se redondea aquí (ADR 003 §3.d.1).
  definition descendants_prorated_disability_amounts equals
    map each position among
      (List.sequence of 1, ((number of allowance_generating_descendants) + 1)) to
      (let slot equals List.nth_element of allowance_generating_descendants, position in
       let amount_slot equals List.nth_element of descendants_disability_amounts, position in
       match slot with pattern
       # La rama `Absent` no se alcanza —la posición existe siempre en la lista— y solo cierra
       # el tipo del `optional`.
       -- Absent: 0.0
       -- Present content d:
         (match amount_slot with pattern
          -- Absent: 0.0
          -- Present content amount:
            (decimal of amount)
            / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1)))))

  # Art. 31 bis y art. 61.1.ª LIRPF: la suma de las partes prorrateadas se convierte a `money` una
  # sola vez (ADR 003 §3.d.1), con dos decimales.
  definition regional_descendants_disability_allowance equals
    $1.00 * (Decimal.sum of descendants_prorated_disability_amounts)
```

### Cierre del mínimo personal y familiar autonómico (art. 56.3 LIRPF)

```catala
scope LaRiojaPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar que se aplica al gravamen autonómico es la suma
  # de los arts. 57, 58, 59 y 60 con las cuantías que apruebe la Comunidad. La Ley 10/2017 solo
  # cambia el mínimo por discapacidad de descendientes (art. 31 bis, decisión 1), de modo que el
  # importe riojano es el estatal menos su mínimo por discapacidad de descendientes más el de este
  # módulo, y el resto de los mínimos no se recalcula (decisión 8).
  definition regional_personal_and_family_allowance equals
    state_personal_and_family_allowance
    - state_descendants_disability_allowance
    + regional_descendants_disability_allowance
```
