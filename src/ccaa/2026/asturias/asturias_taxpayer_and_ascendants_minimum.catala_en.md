> Module Asturias_taxpayer_and_ascendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-AS-02 — Mínimo del contribuyente y mínimo por ascendientes (arts. 2 bis y 2 quater)

Mínimo del contribuyente y mínimo por ascendientes del gravamen autonómico asturiano, con las
cuantías que el art. 2 bis y el art. 2 quater del Decreto Legislativo 2/2014, de 22 de octubre, por
el que se aprueba el Texto Refundido de las Leyes de Ordenación del Territorio y Urbanismo del
Principado de Asturias, fijan en lugar de las de los arts. 57 y 59 de la Ley 35/2006 (LIRPF), que
este módulo deja en manos de `Minimo_personal`.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`), que
es el texto de la norma citada arriba y donde los dos artículos llevan la redacción que les dio el
art. único.2 de la Ley 3/2025, de 19 de noviembre, con efectos desde el 1 de enero de 2026. Se copia
el texto articulado tal cual, sin resumir ni parafrasear: `scripts/check_legal_text.py` compara
párrafo a párrafo contra `sources/`. Se omiten las dos notas `<small>` de consolidación que cierran
cada artículo —el historial de la reforma que los introdujo—, que no forman parte del texto
articulado, igual que en el resto de los módulos autonómicos.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Se sustituyen cuantías, no supuestos.** Los dos artículos fijan los importes del mínimo del
   contribuyente y del mínimo por ascendientes en el gravamen autonómico (art. 56.3 LIRPF y art. 46.1
   de la Ley 22/2009); no derogan la regulación estatal del derecho al mínimo. Por eso este módulo no
   reclasifica a nadie: recibe de `Minimo_personal.AllowanceGeneratingAscendants` la lista ya
   depurada por los requisitos del art. 2 quater.1 —edad o discapacidad, convivencia y rentas no
   superiores a 8.000 euros— y solo cambia los importes. La convivencia se rechaza en el llamador y
   este `scope` no vuelve a comprobarla (precondición de la spec congelada).
2. **Edad.** Se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo del Impuesto
   (art. 61.3.ª LIRPF, «la situación existente en la fecha de devengo»), y «edad superior a 65 años»,
   «superior a 75 años» y «mayor de 75 años» se aplican con 65 y 75 años cumplidos o más (ADR 002 y
   ADR 003 §1.1 y §1.3). El llamador aporta fechas, no edades.
3. **Los aumentos son adicionales.** El de 75 años del art. 2 bis.2 y del art. 2 quater.2 se acumula
   al de 65 años, porque el texto dice que el mínimo «se aumentará adicionalmente»: un contribuyente
   de 75 o más años percibe 6.105 + 1.265 + 1.540 euros, y un ascendiente de 75 o más, 1.265 + 1.540.
4. **Prorrateo del art. 61.1.ª LIRPF.** La norma autonómica sustituye la cuantía, no la regla de
   concurrencia: cuando varios contribuyentes tienen derecho al mínimo por el mismo ascendiente, el
   importe se prorratea por partes iguales. Cada `Minimo_personal.Ascendant` lleva su propio
   `taxpayers_sharing_minimum` —el número de contribuyentes con derecho a esa persona concreta, no un
   número por declaración (nota 3 de `Minimo_personal`)—, que es un entero ≥ 1 por contrato; la
   división se protege con `Integer.max of (…, 1)` para que un valor fuera de contrato no divida por
   cero. El mínimo del contribuyente no se prorratea.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** El importe de cada ascendiente se compone en
   `decimal` —cuantía autonómica dividida entre los contribuyentes con derecho— y la lista se suma
   también en `decimal`; la conversión a `money` es una sola, al final. Redondear persona a persona se
   apartaría del céntimo cuando la cuantía anual no es divisible por el número de contribuyentes.
6. **Ascendiente fallecido (ADR 004 §4).** El art. 61.4.ª LIRPF no aumenta ni reduce el mínimo del
   art. 59: lo sustituye por una cuantía propia, 1.150 euros anuales por ese ascendiente. El
   Decreto Legislativo 2/2014 no fija una cuantía asturiana propia para el fallecimiento, así que en
   el mínimo autonómico esa persona computa por la del art. 61.4.ª y no por los 1.265 euros del
   art. 2 quater ni por su aumento de 75 años. Como lo que se sustituye es el importe de cada persona
   y no el de la lista, la sustitución se aplica con la condición explícita `death_date != Absent` de
   cada elemento, sin condición negativa que silencie un conflicto (`AGENTS.md` §1.2 y nota 8 de
   `Minimo_personal`).
7. **Listas vacías y suelo cero.** Sin ascendientes con derecho no hay mínimo que sumar: la lista de
   entrada puede venir vacía y su mínimo es `$0`. Los dos sumandos de la cuantía por ascendiente son
   importes legales positivos y el divisor es ≥ 1, así que el suelo `$0` de cada sumando se cumple por
   construcción y no necesita acotarse con `Money.max`.
8. **Etiquetas y excepciones.** Las reglas del art. 2 bis.2 que sustituyen el importe del contribuyente
   son escalares del `scope` y se modelan con `label` y `exception` encadenadas en el orden del texto
   (65 años y, sobre 65, 75 años). En el mínimo por ascendientes la definición modificada es el importe
   de cada elemento de una lista y Catala 1.3.2 no admite una etiqueta por elemento, así que el
   aumento de 75 años se aplica con una condición explícita dentro del recorrido, como en
   `MadridAscendantsAllowance` y `ValenciaAscendantsAllowance`.

La `catala-metadata` congelada declara el interno `ascendant_ages`, que se calcula aquí a la fecha de
devengo. El importe de cada ascendiente vuelve a calcular la edad de su propio registro —Catala 1.3.2
no permite recorrer dos listas paralelas a la vez—, de modo que el compilador informa `ascendant_ages`
como variable que no contribuye a las salidas: es un efecto de la interfaz congelada, no una omisión
del cálculo.

## Artículo 2 bis. Mínimo del contribuyente.

1\. El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.540 euros anuales.

Las tres cuantías son anuales y sustituyen a las del art. 57 LIRPF (5.550, 1.150 y 1.400 euros) en el
cálculo del gravamen autonómico. La edad se mide con la fecha de nacimiento y la de devengo, nunca con
una edad declarada por el llamador (decisión 2).

```catala-metadata
declaration scope AsturiasTaxpayerMinimum:
  # Art. 2 bis.1: «El mínimo del contribuyente será, con carácter general, de 6.105 euros
  # anuales». Art. 2 bis.2: se aumenta en 1.265 euros si la edad es superior a 65 años y
  # adicionalmente en 1.540 euros si es superior a 75. La edad se computa a la fecha de
  # devengo (art. 61.3.ª LIRPF) con `Fiscal_types.CompletedAge`, y «superior a 65/75 años»
  # se aplica con 65 y 75 años cumplidos (ADR 002 y ADR 003 §1.1).
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_minimum content money
```

```catala
scope AsturiasTaxpayerMinimum:
  # Art. 61.3.ª LIRPF: las circunstancias personales y familiares se determinan
  # «atendiendo a la situación existente en la fecha de devengo del Impuesto».
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 2 bis.1: «El mínimo del contribuyente será, con carácter general, de 6.105
  # euros anuales».
  label general_minimum_art_2_bis_1
  definition regional_taxpayer_minimum equals $6,105.00

  # Art. 2 bis.2, primer inciso: «Cuando el contribuyente tenga una edad superior a 65
  # años, el mínimo se aumentará en 1.265 euros anuales». «Superior a 65 años» son 65
  # cumplidos o más (ADR 002 y ADR 003 §1.1).
  label over_65_increase_art_2_bis_2
  exception general_minimum_art_2_bis_1
  definition regional_taxpayer_minimum
  under condition taxpayer_age >= 65
  consequence equals $6,105.00 + $1,265.00

  # Art. 2 bis.2, segundo inciso: «Si la edad es superior a 75 años, el mínimo se
  # aumentará adicionalmente en 1.540 euros anuales»; el aumento es adicional al de 65
  # años y a 75 cumplidos o más se perciben las dos cuantías (decisión 3).
  label over_75_additional_increase_art_2_bis_2
  exception over_65_increase_art_2_bis_2
  definition regional_taxpayer_minimum
  under condition taxpayer_age >= 75
  consequence equals $6,105.00 + $1,265.00 + $1,540.00
```

## Artículo 2 quater. Mínimo por ascendientes.

1\. El mínimo por ascendientes será de 1.265 euros anuales, por cada uno de ellos mayor de 65 años o con discapacidad cualquiera que sea su edad que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros.

Entre otros casos, se considerará que conviven con el contribuyente los ascendientes con discapacidad que, dependiendo del mismo, sean internados en centros especializados.

2\. Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 1.540 euros anuales.

Las dos cuantías son por ascendiente y anuales, y sustituyen a las del art. 59 LIRPF (1.150 y 1.400
euros). El módulo no vuelve a comprobar los requisitos de derecho al mínimo —edad o discapacidad,
convivencia, rentas y declaración de los arts. 59.1, 61.2.ª y 61.5.ª LIRPF—, que depuran la lista de
entrada (decisión 1); sí aplica el prorrateo del art. 61.1.ª y la cuantía del art. 61.4.ª para el
ascendiente fallecido (decisiones 4 y 6).

```catala-metadata
declaration scope AsturiasAscendantsMinimum:
  # Art. 2 quater.1: 1.265 euros anuales por cada ascendiente mayor de 65 años o con
  # discapacidad, cualquiera que sea su edad, que conviva con el contribuyente y no tenga
  # rentas anuales, excluidas las exentas, superiores a 8.000 euros. Art. 2 quater.2: se
  # aumenta en 1.540 euros si el ascendiente es mayor de 75 años.
  # Precondición del llamador: la lista llega ya filtrada por el art. 2 quater.1 (edad,
  # discapacidad, convivencia y umbral de rentas); el scope suma y no vuelve a comprobarlos.
  # `taxpayers_sharing_minimum` de `Minimo_personal.Ascendant` es el divisor del art. 61.1.ª
  # LIRPF, que el llamador entrega ya resuelto para cada persona.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal ascendant_ages content list of integer
  internal amount_per_ascendant content list of decimal
  output regional_ascendants_allowance content money
```

```catala
scope AsturiasAscendantsMinimum:
  # Art. 61.3.ª LIRPF: la edad se computa a la fecha de devengo del Impuesto.
  definition ascendant_ages equals
    map each a among allowance_generating_ascendants to
      (output of Fiscal_types.CompletedAge with {
        -- birth_date: a.ascendant_birth_date
        -- reference_date: accrual_date
      }).completed_age

  # Art. 2 quater.1 y 2: 1.265 euros anuales por ascendiente y 1.540 euros más cuando
  # es mayor de 75 años —75 cumplidos o más, ADR 002 y ADR 003 §1.3—. El aumento
  # modifica el importe de cada elemento de la lista y Catala 1.3.2 no admite una
  # etiqueta por elemento, así que se aplica con una condición explícita dentro del
  # recorrido (decisión 8). El prorrateo del art. 61.1.ª se lleva en `decimal` hasta el
  # único redondeo final (ADR 003 §3.c.1) y el divisor se acota a 1 para que un valor
  # fuera de contrato no divida por cero (decisión 4).
  label ascendant_amount_art_2_quater_1
  definition amount_per_ascendant equals
    map each a among allowance_generating_ascendants to
      (decimal of
         ($1,265.00
           + (if (output of Fiscal_types.CompletedAge with {
                   -- birth_date: a.ascendant_birth_date
                   -- reference_date: accrual_date
                 }).completed_age >= 75
               then $1,540.00 else $0)))
      / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))

  # Art. 61.4.ª LIRPF y ADR 004 §4: por el ascendiente fallecido la cuantía es la de
  # 1.150 euros anuales, que sustituye a la del art. 2 quater y a su aumento porque el
  # Decreto Legislativo 2/2014 no fija cuantía propia para el fallecimiento. La
  # sustitución es por persona y se aplica con la condición explícita de cada elemento,
  # nunca con una condición negativa que silencie el conflicto (decisión 6).
  label deceased_ascendant_amount_art_61_4
  exception ascendant_amount_art_2_quater_1
  definition amount_per_ascendant
  under condition
    exists a among allowance_generating_ascendants such that a.death_date != Absent
  consequence equals
    map each a among allowance_generating_ascendants to
      (decimal of
         (if a.death_date != Absent then $1,150.00
          else
            $1,265.00
              + (if (output of Fiscal_types.CompletedAge with {
                      -- birth_date: a.ascendant_birth_date
                      -- reference_date: accrual_date
                    }).completed_age >= 75
                  then $1,540.00 else $0)))
      / (decimal of (Integer.max of (a.taxpayers_sharing_minimum, 1)))

  # Suma en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1). Con la lista
  # vacía la suma es 0.0 y el mínimo es `$0` (decisión 7).
  definition regional_ascendants_allowance equals
    $1.00 * (Decimal.sum of amount_per_ascendant)
```
