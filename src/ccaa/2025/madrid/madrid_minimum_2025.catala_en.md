> Module Madrid_minimum_2025
> Using Fiscal_types
> Using Minimo_personal

## Artículo 2. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.956,65 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.234,26 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.502,58 euros anuales.


## Artículo 2 bis. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.575,85 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.897,83 euros anuales por el segundo.

c) 4.400 euros anuales por el tercero.

d) 4.950 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de tres años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 3.005,16 euros anuales.


## Artículo 2 ter. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.234,26 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.502,58 euros anuales.


## Artículo 2 quater. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.219,81 euros anuales cuando sea una persona con discapacidad y 9.659,44 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

b) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.219,81 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

c) El mínimo por discapacidad de ascendientes o descendientes será de 3.219,81 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.659,44 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

d) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.219,81 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.


```catala-metadata
declaration scope MadridTaxpayerPersonalAllowance2025:
  # Art. 2 a) y b): 5.956,65 euros anuales y los aumentos de 1.234,26 euros
  # (más de 65 años) y 1.502,58 euros (más de 75 años).
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope MadridTaxpayerPersonalAllowance2025:
  # Art. 61.3.ª LIRPF: las circunstancias personales y familiares se determinan a
  # la fecha de devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  label general_minimum_art_2_a
  definition regional_taxpayer_personal_allowance equals $5,956.65

  # Art. 2 b): «edad superior a 65 años» se aplica con 65 años cumplidos (ADR 002 y
  # ADR 003 §1.3).
  label over_65_increase_art_2_b
  exception general_minimum_art_2_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,956.65 + $1,234.26

  # Art. 2 b), segundo inciso: el aumento por más de 75 años es adicional al de 65.
  label over_75_additional_increase_art_2_b
  exception over_65_increase_art_2_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,956.65 + $1,234.26 + $1,502.58
```

## Artículo 2 ter. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.234,26 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.502,58 euros anuales.

Las dos cuantías son por ascendiente y anuales. El módulo no vuelve a comprobar los requisitos de
derecho al mínimo —convivencia, rentas y declaración de los arts. 59.1, 61.2.ª y 61.5.ª LIRPF—, que
depuran la lista de entrada (decisión 5); sí aplica el prorrateo del art. 61.1.ª y la cuantía del
art. 61.4.ª para el ascendiente fallecido (decisiones 2 y 4).

La `catala-metadata` congelada declara el interno `ascendant_ages`, que se calcula aquí con la misma
fecha de referencia que los importes. Catala 1.3.2 no permite recorrer dos listas paralelas a la vez,
así que el importe de cada ascendiente vuelve a calcular la edad de su propio registro en lugar de
leerla de esa lista, y el compilador informa `ascendant_ages` como variable que no contribuye a las
salidas: es un efecto de la interfaz congelada, no una omisión del cálculo.

```catala-metadata
declaration scope MadridAscendantsAllowance2025:
  # Art. 2 ter: 1.234,26 euros anuales por ascendiente, con un aumento de
  # 1.502,58 euros cuando es mayor de 75 años.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal ascendant_ages content list of integer
  internal amount_per_ascendant content list of decimal
  output regional_ascendants_allowance content money
```

```catala
scope MadridAscendantsAllowance2025:
  # Art. 61.3.ª LIRPF: la edad se computa a la fecha de devengo y, si el ascendiente
  # ha fallecido, a la fecha de fallecimiento (`Minimo_personal`, nota 4).
  definition ascendant_ages equals
    map each a among allowance_generating_ascendants to
      (let age_reference equals
         match a.death_date with pattern
         -- Absent: accrual_date
         -- Present content death_day: death_day
       in
       (output of Fiscal_types.CompletedAge with {
         -- birth_date: a.ascendant_birth_date
         -- reference_date: age_reference
       }).completed_age)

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
          ($1,234.26
            + (if (output of Fiscal_types.CompletedAge with {
                    -- birth_date: a.ascendant_birth_date
                    -- reference_date: age_reference
                  }).completed_age >= 75
                then $1,502.58 else $0)))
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
             $1,234.26
               + (if (output of Fiscal_types.CompletedAge with {
                       -- birth_date: a.ascendant_birth_date
                       -- reference_date: age_reference
                     }).completed_age >= 75
                   then $1,502.58 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  definition regional_ascendants_allowance equals
    $1.00 * (Decimal.sum of amount_per_ascendant)
```

> Using Fiscal_types
> Using Minimo_personal

# W2-M-03 — Mínimo por descendientes con las cuantías autonómicas (art. 2 bis)

Texto literal copiado sin modificar de `sources/ccaa/2025/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación del artículo es la del art. único.3 de la Ley 13/2023, de 15 de diciembre,
con efectos desde el 1 de enero de 2023, y el fichero no contiene texto posterior en el cuerpo
(`sources/README.md`).

El art. 2 bis **sustituye** las cuantías del art. 58 de la LIRPF en el gravamen autonómico; no se
suman a ellas (`docs/wave2_backlog/madrid.json`, W2-M-03). El mínimo estatal por descendientes lo
sigue calculando `Minimo_personal`, y la suma del art. 56.3 se cierra en la integración de la tanda.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** El encabezamiento del art. 2 bis limita la norma
   autonómica a «los siguientes importes» de mínimo por descendientes: los requisitos de derecho al
   mínimo —convivencia, rentas del descendiente y exclusión por declaración de los arts. 58.1,
   61.2.ª y 61.5.ª LIRPF— siguen rigiendo sin cambios. Por eso este módulo no los reimplementa: la
   lista `allowance_generating_descendants` llega ya depurada por
   `Minimo_personal.AllowanceGeneratingDescendants` y aquí solo se sustituyen los importes
   (`docs/wave2_backlog/madrid.json`, W2-M-03, nota del Integrador).
2. **Ordinal de los descendientes.** El art. 2 bis numera primero, segundo, tercero y «cuarto y
   siguientes», pero no dice cómo se ordenan los descendientes. Se toma el orden de la lista que
   aporta el llamador, criterio ya fijado en la nota 2 de `Minimo_personal` para el art. 58.1, que
   tampoco lo establece. El ordinal se materializa recorriendo las posiciones 1 a *n* con
   `List.sequence of 1, (n + 1)` y `List.nth_element`, el mismo patrón ya fusionado para el
   art. 4 bis.Dos de `Galicia_minimum`: una lista vacía da una lista vacía y un solo descendiente da
   la posición 1.
3. **Edad.** «menor de tres años» es `completed_age < 3` a la fecha de devengo del art. 61.3.ª LIRPF
   (ADR 002 y ADR 003 §1.3), y el aumento no se aplica al descendiente que ha cumplido los tres años
   aunque sea por un día. El cálculo se hace aquí con `Fiscal_types.CompletedAge`, de modo que el
   llamador aporta la fecha de nacimiento y la de devengo, no la edad (ADR 003 §1.3).
4. **Prorrateo del art. 61.1.ª LIRPF.** La norma autonómica sustituye la cuantía, no la regla de
   concurrencia: cuando varios contribuyentes tienen derecho al mínimo por el mismo descendiente, el
   importe se prorratea por partes iguales. Cada `Minimo_personal.Descendant` lleva su propio
   `taxpayers_sharing_minimum` (entero ≥ 1, precondición del `scope`) y la división se protege con
   `Integer.max of 1, …`, de modo que un valor fuera de contrato no divide por cero.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** El importe de cada descendiente —cuantía
   autonómica del ordinal más, en su caso, el aumento de 3.005,16 euros, dividida entre los
   contribuyentes con derecho— se compone en `decimal`, la lista se suma en `decimal` y la conversión
   a `money` es una sola, al final. Un redondeo por persona se apartaría del céntimo de la AEAT: dos
   descendientes compartidos por dos contribuyentes suman 2.736,84 euros y no los 2.736,85 de
   redondear cada parte por separado.
6. **Descendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce el mínimo del
   art. 58: lo **sustituye** por una cuantía propia de 2.400 euros anuales, y Madrid no fija una
   cuantía autonómica para el fallecimiento. En el mínimo autonómico el descendiente fallecido
   computa por 2.400 euros, sin el aumento de 3.005,16 euros de la letra final del art. 2 bis. Como
   lo que se sustituye es el importe de cada persona y no el de la lista, la sustitución se aplica
   con la condición explícita `death_date != Absent` de cada elemento (nota 8 de `Minimo_personal` y
   `Galicia_minimum`, decisión 4), sin silenciar ningún conflicto con una condición negativa. El
   prorrateo del art. 61.1.ª se aplica también a esa cuantía.
7. **Lista vacía.** Sin descendientes con derecho al mínimo no hay importe que sustituir: la lista de
   entrada puede venir vacía y el mínimo autonómico por descendientes es `$0`.
8. **Interfaz congelada: una sola entrada, simétrica a `Galicia_minimum`.** La `catala-metadata` de
   la spec declara la entrada `allowance_generating_descendants`, que ya trae la lista depurada por
   `Minimo_personal.AllowanceGeneratingDescendants`, y el cálculo lee esa entrada: el módulo no
   vuelve a recorrer ni a filtrar la lista, porque aplicarla otra vez a su propio resultado es
   idempotente y no reclasifica a nadie. Una versión anterior de la spec declaraba además el
   sub-scope `descendants_generating_allowance` (`Minimo_personal.AllowanceGeneratingDescendants`)
   como canal de consumo; era un canal muerto —la entrada repite el resultado de ese mismo `scope` y
   el compilador lo informaba como variable que no contribuye a las salidas— y se ha retirado, igual
   que en `Galicia_minimum`, que recibe la misma lista como entrada y no declara el sub-scope. El
   `consumes` del ticket (`docs/wave2_backlog/madrid.json`, W2-M-03) queda como entrada con el nombre
   de la lista.

## Artículo 2 bis. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.575,85 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.897,83 euros anuales por el segundo.

c) 4.400 euros anuales por el tercero.

d) 4.950 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de tres años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 3.005,16 euros anuales.

El ordinal de las letras a) a d) se resuelve con la posición de cada descendiente en la lista de
entrada (decisión 2) y el último párrafo es un aumento de la cuantía del ordinal que corresponda, no
una cuantía autónoma (decisión 3). Las cuantías son por descendiente y anuales.

```catala-metadata
declaration scope MadridDescendantsAllowance2025:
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
scope MadridDescendantsAllowance2025:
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
               ((if position = 1 then $2,575.85
                 else if position = 2 then $2,897.83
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
                   then $3,005.16 else $0))))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))

  definition regional_descendants_allowance equals
    $1.00 * (Decimal.sum of amount_per_descendant)
```

> Using Fiscal_types
> Using Minimo_personal

# W2-M-04 — Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quater)

Texto literal copiado sin modificar de `sources/ccaa/2025/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación del artículo es la del art. único.5 de la Ley 13/2023, de 15 de diciembre,
con efectos desde el 1 de enero de 2023, y el fichero no contiene texto posterior en el cuerpo
(`sources/README.md`).

El art. 2 quater **sustituye** las cuantías del art. 60 de la LIRPF en el gravamen autonómico; no se
suman a ellas (`docs/wave2_backlog/madrid.json`, W2-M-04). Este `scope` publica la suma autonómica
del mínimo por discapacidad del contribuyente y de sus ascendientes y descendientes; el mínimo estatal
lo sigue calculando `Minimo_personal` y la suma de los cuatro mínimos del art. 56.3 LIRPF se cierra en
la integración de la tanda.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Quién es «persona con discapacidad».** El art. 60.3 LIRPF lo define como acreditar un grado
   igual o superior al 33 por ciento, que es exactamente `Fiscal_types.DisabilityLevel` distinto de
   `None`: `None` no genera mínimo, `Between33And65` son 3.219,81 euros y `AtLeast65` son 9.659,44
   euros. El módulo no declara un grado propio ni convierte porcentajes. Los umbrales 33 % y 65 % no
   se comparan aquí con ningún importe: son los dos cortes del tipo del glosario, y por eso las
   fronteras se prueban con las tres ramas de `DisabilityLevel`.
2. **9.659,44 euros no se derivan del otro importe.** El literal del BOE no es 3 × 3.219,81 (que
   daría 9.659,43): se copia la cifra publicada. El módulo nunca multiplica una cuantía por tres.
3. **El aumento por gastos de asistencia presupone el mínimo por discapacidad.** «Dicho mínimo se
   aumentará» (letras b y d) se refiere al mínimo de las letras a) y c), que solo existe para quien
   acredita la discapacidad del art. 60.3 LIRPF: sin grado acreditado no hay persona con discapacidad
   a la que la ley conceda el aumento. Es la misma lectura que aplica `Minimo_personal` (nota 8 de
   `DisabilityAllowance`) y `Galicia_minimum`. Por eso la condición de la ayuda de terceras personas o
   movilidad reducida se escribe junto a «tiene discapacidad» y no sola.
4. **Concurrencia de los dos supuestos del aumento.** «Necesitar ayuda de terceras personas o
   movilidad reducida» y «un grado igual o superior al 65 por ciento» pueden concurrir sobre el mismo
   mínimo, y la consecuencia es la misma cuantía. Se modelan como excepciones **encadenadas** sobre la
   regla general que las concede (`AGENTS.md` §1.2 y ADR 003 §4.3), en el orden de prelación del texto,
   nunca como excepciones hermanas y nunca con un `not` que silencie el conflicto.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** La cuantía del contribuyente, la del aumento y la
   de cada ascendiente o descendiente se componen en `decimal`, el prorrateo del art. 61.1.ª LIRPF se
   hace también en `decimal` y la conversión a `money` es una sola, al final. Un redondeo por persona
   se apartaría del céntimo de la AEAT cuando la cuantía anual no es divisible por el número de
   contribuyentes con derecho.
6. **Prorrateo del art. 61.1.ª LIRPF.** La norma autonómica sustituye la cuantía, no la regla de
   concurrencia: cuando dos o más contribuyentes tienen derecho al mínimo por el mismo ascendiente o
   descendiente, su importe se prorratea entre ellos por partes iguales. Cada
   `Minimo_personal.Ascendant` y cada `Minimo_personal.Descendant` llevan su propio
   `taxpayers_sharing_minimum` (entero ≥ 1, precondición del `scope`) y la división se protege con
   `Integer.max of 1, …`, de modo que un valor fuera de contrato no divide por cero. El mínimo del
   contribuyente sobre sí mismo no se prorratea.
7. **Sin nuevo filtrado de los requisitos de derecho (arts. 58.1, 59.1, 61.2.ª y 61.5.ª LIRPF).** Las
   listas `allowance_generating_descendants` y `allowance_generating_ascendants` llegan ya depuradas
   por `Minimo_personal.AllowanceGeneratingDescendants` y `AllowanceGeneratingAscendants`, así que
   este módulo no vuelve a aplicar la convivencia, el umbral de rentas ni la exclusión por
   declaración. Sí aplica el requisito propio del art. 2 quater c): solo la persona **con
   discapacidad** genera el mínimo («que sean personas con discapacidad», cualquiera que sea su edad),
   porque el mínimo por descendientes y por ascendientes de los arts. 58 y 59 no exige discapacidad y
   la lista de entrada no viene filtrada por ese hecho.
8. **El art. 61.4.ª LIRPF no se aplica a este mínimo.** El art. 61.4.ª sustituye «la cuantía» del
   mínimo **por descendientes o ascendientes** de los arts. 58 y 59 por 2.400 euros anuales o 1.150
   euros anuales cuando la persona ha fallecido; el mínimo por discapacidad de ascendientes y
   descendientes es otro de los cuatro mínimos que el art. 56.3 LIRPF suma y el art. 61.4.ª no lo
   nombra. Por eso un ascendiente o descendiente con discapacidad fallecido dentro del período
   impositivo computa aquí por las cuantías del art. 2 quater c) y d), y la cuantía del art. 61.4.ª se
   aplica en el mínimo por descendientes y por ascendientes (tickets W2-M-03 y W2-M-02; ADR 004 §4).
   Este módulo no necesita `accrual_date` ni `death_date`: el art. 2 quater no condiciona el mínimo a
   la edad («cualquiera que sea su edad») ni al momento del fallecimiento.

## Artículo 2 quater. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.219,81 euros anuales cuando sea una persona con discapacidad y 9.659,44 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 por ciento.

b) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.219,81 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

c) El mínimo por discapacidad de ascendientes o descendientes será de 3.219,81 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo a que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.659,44 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 por ciento.

d) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.219,81 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 por ciento.

Las letras a) y b) forman el mínimo del contribuyente y las letras c) y d) el de cada ascendiente o
descendiente con discapacidad. La regla general de cada cuantía es la de la letra que la fija y cada
aumento es excepción de ella (decisión 4); el importe del contribuyente no se prorratea y el de cada
persona se divide entre los contribuyentes con derecho (decisión 6).

```catala-metadata
declaration scope MadridDisabilityAllowance2025:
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
scope MadridDisabilityAllowance2025:
  # Art. 2 quater a) y art. 60.1 y 60.3 LIRPF: 3.219,81 euros anuales cuando el
  # contribuyente es persona con discapacidad, que es acreditar un grado igual o
  # superior al 33 por ciento (`DisabilityLevel` distinto de `None`).
  label taxpayer_amount_art_2_quater_a_base
  definition taxpayer_amount equals 0.0

  label taxpayer_amount_art_2_quater_a
  exception taxpayer_amount_art_2_quater_a_base
  definition taxpayer_amount
  under condition taxpayer_disability_level != None
  consequence equals decimal of $3,219.81

  # Art. 2 quater a), segunda cuantía: 9.659,44 euros cuando se acredita un grado
  # igual o superior al 65 por ciento. Es la cifra del BOE, no el triple de
  # 3.219,81 (decisión 2).
  label taxpayer_amount_art_2_quater_a_severe
  exception taxpayer_amount_art_2_quater_a
  definition taxpayer_amount
  under condition taxpayer_disability_level = AtLeast65
  consequence equals decimal of $9,659.44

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
  consequence equals decimal of $3,219.81

  # Art. 2 quater b), segunda causa del aumento: el grado igual o superior al 65
  # por ciento se concede aunque no acredite ayuda de terceras personas (decisión
  # 4). Es excepción de la anterior y no su hermana, porque las dos causas pueden
  # concurrir sobre el mismo mínimo.
  label taxpayer_assistance_increase_art_2_quater_b_severe
  exception taxpayer_assistance_increase_art_2_quater_b
  definition taxpayer_assistance_increase
  under condition taxpayer_disability_level = AtLeast65
  consequence equals decimal of $3,219.81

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
          ((if d.disability_level = AtLeast65 then $9,659.44 else $3,219.81)
           + (if d.disability_level = AtLeast65
                 or d.requires_assistance_or_reduced_mobility
                then $3,219.81 else $0)))
       / (decimal of (Integer.max of (d.taxpayers_sharing_minimum, 1))))
    ++
    (map each a among (list of a among allowance_generating_ascendants such that
                         a.disability_level != None)
       to
       (decimal of
          ((if a.disability_level = AtLeast65 then $9,659.44 else $3,219.81)
           + (if a.disability_level = AtLeast65
                 or a.requires_assistance_or_reduced_mobility
                then $3,219.81 else $0)))
       / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1))))

  # Art. 60, párrafo primero, LIRPF (cuya cuantía sustituye el art. 2 quater): el
  # mínimo por discapacidad es la suma del del contribuyente y de los de sus
  # ascendientes y descendientes. La cadena se compone en `decimal` y se convierte
  # a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1).
  definition regional_disability_allowance equals
    $1.00 * ((taxpayer_amount + taxpayer_assistance_increase)
             + (Decimal.sum of relative_amounts))
```
