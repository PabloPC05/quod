> Module Madrid_descendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-03 — Mínimo por descendientes con las cuantías autonómicas (art. 2 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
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
8. **Interfaz congelada.** La `catala-metadata` de la spec declara el sub-scope
   `descendants_generating_allowance` (`Minimo_personal.AllowanceGeneratingDescendants`) como canal
   de consumo y, a la vez, la entrada `allowance_generating_descendants`, que ya trae el resultado de
   ese mismo `scope`. Para que el módulo esté bien formado se declaran las dos entradas del
   sub-scope —`accrual_date` y `descendants`, este último alimentado con la lista depurada— y el
   cálculo lee la entrada, de modo que el módulo no vuelve a recorrer ni a filtrar la lista: aplicarla
   otra vez al propio resultado es idempotente y no reclasifica a nadie. Por eso el compilador informa
   `descendants_generating_allowance` como variable que no contribuye a las salidas: es un efecto de la
   interfaz congelada (la entrada repite el resultado del sub-scope), no una omisión del cálculo.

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
declaration scope MadridDescendantsAllowance:
  # Art. 2 bis: 2.575,85 euros por el primero, 2.897,83 por el segundo, 4.400
  # por el tercero y 4.950 por el cuarto y siguientes, con un aumento de
  # 3.005,16 euros cuando el descendiente es menor de tres años.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  descendants_generating_allowance scope Minimo_personal.AllowanceGeneratingDescendants
  internal entitled_descendants content list of Minimo_personal.Descendant
  internal amount_per_descendant content list of decimal
  output regional_descendants_allowance content money
```

```catala
scope MadridDescendantsAllowance:
  # Decisión 8: las dos entradas del sub-scope congelado. La lista llega ya
  # depurada por `Minimo_personal.AllowanceGeneratingDescendants`, así que se le
  # pasa tal cual y el cálculo no la vuelve a recorrer.
  definition descendants_generating_allowance.accrual_date equals accrual_date
  definition descendants_generating_allowance.descendants equals
    allowance_generating_descendants

  # Decisión 1: la lista de entrada es la de descendientes con derecho al mínimo;
  # este módulo solo sustituye sus importes.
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
