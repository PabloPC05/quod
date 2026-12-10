> Module Madrid_disability_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-04 — Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quater)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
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
declaration scope MadridDisabilityAllowance:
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
scope MadridDisabilityAllowance:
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
