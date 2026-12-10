> Module Madrid_taxpayer_and_ascendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-02 — Mínimo del contribuyente y mínimo por ascendientes con las cuantías autonómicas (arts. 2 y 2 ter)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación de los dos artículos es la del art. único de la Ley 13/2023, de 15 de
diciembre, con efectos desde el 1 de enero de 2023, y el fichero no contiene texto posterior en el
cuerpo (`sources/README.md`).

Los arts. 2 y 2 ter **sustituyen** las cuantías de los arts. 57 y 59 de la LIRPF en el gravamen
autonómico; no se suman a ellas (`docs/wave2_backlog/madrid.json`, W2-M-02). Los dos `scope` de este
módulo publican esas cuantías; los mínimos estatales los sigue calculando `Minimo_personal`, y la
suma del art. 56.3 se cierra en la integración de la tanda.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Edad.** «edad superior a 65 años» y «mayor de 75 años» se miden con la edad cumplida a la fecha
   de devengo del art. 61.3.ª LIRPF, y 65 y 75 años exactos cumplen el supuesto (`docs/ADR/002-umbrales-de-edad.md`
   y `docs/ADR/003-convenciones-de-modelado.md` §1.3): `completed_age >= 65` y `completed_age >= 75`.
   El cálculo se hace aquí con `Fiscal_types.CompletedAge`, de modo que el llamador aporta la fecha
   de nacimiento y la de devengo, no la edad (ADR 003 §1.3).
2. **Prorrateo del art. 61.1.ª LIRPF.** La norma autonómica sustituye la cuantía, no la regla de
   concurrencia: cuando varios contribuyentes tienen derecho al mínimo por el mismo ascendiente, el
   importe se prorratea por partes iguales. Cada `Minimo_personal.Ascendant` lleva su propio
   `taxpayers_sharing_minimum` (entero ≥ 1, precondición del `scope`) y la división se protege con
   `Integer.max of 1, …`, de modo que un valor fuera de contrato no divide por cero.
3. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** La cuantía por ascendiente se compone en `decimal`
   —cuantía autonómica dividida entre los contribuyentes con derecho— y la lista se suma en
   `decimal`; la conversión a `money` es una sola, al final. Un redondeo por persona se apartaría del
   céntimo de la AEAT cuando la cuantía anual no es divisible por el número de contribuyentes.
4. **Ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF sustituye la cuantía del mínimo de la
   persona fallecida por 1.150 euros anuales y Madrid no fija una cuantía propia para ese supuesto,
   de modo que en el mínimo autonómico el ascendiente fallecido computa por 1.150 euros, sin el
   aumento autonómico de la letra b) del art. 2 ter. Su edad se computa a la fecha de fallecimiento,
   no a la de devengo, por la misma razón que en `Minimo_personal` (allí, nota 4): quien muere antes
   del devengo no cumple años después de morir.
5. **Sin filtrado de los requisitos de derecho.** La lista `allowance_generating_ascendants` llega ya
   depurada por `Minimo_personal.AllowanceGeneratingAscendants` (arts. 59.1, 61.2.ª y 61.5.ª LIRPF),
   así que este módulo no vuelve a aplicar la convivencia, el umbral de rentas ni la exclusión por
   declaración: solo sustituye las cuantías del art. 2 ter y aplica el prorrateo y el art. 61.4.ª.
6. **Etiquetas y excepciones.** Los dos aumentos del art. 2 b) y la sustitución del art. 61.4.ª son
   excepciones encadenadas a la regla general que modifican (`AGENTS.md` §1.2 y ADR 003 §4.3), en el
   orden de prelación del texto: 65 años, 75 años y, en el mínimo por ascendientes, el fallecimiento.

## Artículo 2. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.956,65 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.234,26 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.502,58 euros anuales.

El segundo aumento de la letra b) es «adicional»: se acumula al de 65 años, de modo que un
contribuyente de 75 años o más percibe las dos cuantías. La regla general es la cuantía de la letra
a) y cada aumento es excepción de la anterior, en el orden de prelación del texto.

```catala-metadata
declaration scope MadridTaxpayerPersonalAllowance:
  # Art. 2 a) y b): 5.956,65 euros anuales y los aumentos de 1.234,26 euros
  # (más de 65 años) y 1.502,58 euros (más de 75 años).
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope MadridTaxpayerPersonalAllowance:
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
declaration scope MadridAscendantsAllowance:
  # Art. 2 ter: 1.234,26 euros anuales por ascendiente, con un aumento de
  # 1.502,58 euros cuando es mayor de 75 años.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal ascendant_ages content list of integer
  internal amount_per_ascendant content list of decimal
  output regional_ascendants_allowance content money
```

```catala
scope MadridAscendantsAllowance:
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
