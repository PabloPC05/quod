> Module Andalucia_family_deductions
> Using Fiscal_types

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 13 y 14: deducciones por familia
# monoparental (con ascendientes mayores de 75 años) y por familia numerosa

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de consolidación,
que no forman parte del texto articulado; `sources/README.md` confirma que el fichero está consolidado
a 2026-01-01 y que la norma no contiene redacción con efectos 1 de enero de 2027.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-05`, huella
`38478afa06552a0200d1e252a109f03996bd5e3f0b24fbb3ded53ae2bd3b2175`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AndaluciaSingleParentFamilyDeduction:
  # Arts. 4 y 13.1: 100 euros para las madres o padres de familia monoparental a la
  # fecha de devengo.
  input single_parent_family content boolean
  # Art. 13.1, párrafo segundo: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.2: la deducción se incrementa adicionalmente en 100 euros por cada
  # ascendiente que conviva con la familia monoparental y genere el derecho al mínimo por
  # ascendientes mayores de 75 años (arts. 59 y 61 LIRPF).
  input cohabiting_ascendants_over_75_count content integer
  # Art. 13.3: reglas de prorrateo, convivencia y límites de la normativa estatal
  # (arts. 61 y 82 LIRPF): número de contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal base_amount content money
  internal ascendants_increment content money
  internal sharing_share content decimal
  output single_parent_family_deduction content money

declaration scope AndaluciaLargeFamilyDeduction:
  # Arts. 5.2 y 14.1: título de familia numerosa vigente a la fecha de devengo y
  # categoría; 200 euros si es general y 400 euros si es especial.
  input large_family_title content boolean
  input large_family_special_category content boolean
  # Art. 14.2: hermanos huérfanos en los supuestos de los párrafos d) y e) del art. 2.2
  # de la Ley 40/2003, de 18 de noviembre.
  input orphan_siblings_in_large_family content boolean
  # Art. 14.3: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 14.4: cuando sean varios los contribuyentes con derecho, partes iguales.
  input taxpayers_sharing_deduction content integer
  internal entitlement_met content boolean
  internal income_limit_met content boolean
  internal base_amount content money
  internal sharing_share content decimal
  output large_family_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Los dos límites de base imponible son `<=` y dependen de la modalidad (arts. 13.1, párrafo
   segundo, y 14.3).** «No sea superior» es `<=` en la tabla del ADR 003 §1.1, así que 80.000,00
   euros exactos en individual, 100.000,00 en conjunta, 25.000,00 en individual y 30.000,00 en
   conjunta dan derecho, y un céntimo más lo quita. El precepto fija dos umbrales por deducción
   según la modalidad, de modo que se aplica el que corresponde a `filing_mode` y no se sustituyen
   por un tope único de declaración. Los dos límites se miden sobre la suma de las bases imponibles
   general y del ahorro, con el signo que traigan (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): una base
   general negativa no se recorta para comparar.

2. **Las cuantías son importes legales en `money`:** 100 euros del art. 13.1, 100 euros por
   ascendiente del art. 13.2 y 200 o 400 euros del art. 14.1. No son umbrales, son sumandos, y se
   suman tal cual; el ADR 003 §3.c.2 admite el importe intermedio en `money` cuando la ley lo nombra.

3. **El umbral de los 75 años llega ya resuelto por el llamador.** El art. 13.2 no cuenta
   ascendientes: cuenta los que «generen el derecho a la aplicación del mínimo por ascendientes
   mayores de 75 años» de los arts. 59 y 61 LIRPF, y «mayor de 75 años» es `completed_age >= 75`
   según el ADR 002, medido a la fecha de devengo por el art. 61.3.ª LIRPF (ADR 003 §1.3 y §2.4).
   El módulo recibe `cohabiting_ascendants_over_75_count`, un entero positivo, y no edades ni
   fechas: la regla estatal del mínimo y la convivencia son hechos acreditados que no están en
   `sources/` (ADR 003 §4.2), y el contador se acota en 0 en lugar de inventar un resultado para un
   valor negativo.

4. **El concepto de familia monoparental y el título de familia numerosa son hechos del
   llamador.** El art. 4 enumera los dos requisitos de los hijos —menores de edad que no vivan
   independientes con consentimiento de los padres, y mayores de edad con discapacidad y curador
   judicial—; el art. 5.2 condiciona los beneficios al título vigente a la fecha de devengo y a su
   categoría. `single_parent_family`, `large_family_title` y `large_family_special_category` entran
   ya calificados y el módulo no los comprueba.

5. **Los hermanos huérfanos del art. 14.2 entran como hecho positivo y sin umbral propio.**
   `orphan_siblings_in_large_family` acredita los supuestos de los párrafos d) y e) del art. 2.2 de
   la Ley 40/2003, que no está en `sources/MANIFEST.json`; el derecho es el mismo del apartado 1 y
   su cuantía la de la categoría que corresponda, de modo que una unidad sin título de categoría
   especial cobra los 200 euros de la categoría general. El art. 14.3 limita la deducción completa,
   también en este supuesto, porque su requisito se refiere a «esta deducción» sin distinguir
   apartados.

6. **El reparto es por partes iguales y `taxpayers_sharing_deduction` es una precondición (entero
   >= 1).** La división se blinda con `Integer.max of (…, 1)`, igual que
   `Andalucia_birth_and_adoption_deductions`, para que un valor fuera de contrato no divida por cero
   (clase `zero_divisor` del ticket); el módulo no inventa un resultado para el cero. El art. 13.3
   nombra solo la deducción del apartado 2 y la spec congelada publica un único importe, así que el
   reparto se aplica al total de la deducción —los 100 euros del apartado 1 y los 100 por
   ascendiente— y no solo al incremento; la duda queda anotada en el cierre del ticket.

7. **Sin derecho, importe cero: regla base y excepción positiva.** Las dos deducciones se modelan
   como las del resto de la comunidad: una regla base de importe cero para el supuesto en que no se
   cumplen los requisitos y la concesión como excepción de la anterior bajo una condición positiva.
   Así ni el límite de base imponible ni la falta de título se expresan con un `not` (`AGENTS.md`
   §1.2 y `docs/CATALA_1X_SPEC.md` §3.3), y la deducción en cuota nunca resulta negativa (ADR 003
   §4.1).

8. **Redondeo único (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4).** La suma de cuantías legales se
   queda en `money` y la parte de cada contribuyente se compone en `decimal`, de modo que el único
   producto sobre `money` convierte a céntimos una sola vez: 300 euros entre dos contribuyentes son
   150,00 y 400 euros entre tres son 133,33, no 133,34. Repartir un importe ya redondeado o
   encadenar dos divisiones sobre `money` redondearía dos veces.

9. **La incompatibilidad del art. 11.5 se declara fuera del módulo.** La deducción por nacimiento,
   adopción o acogimiento es incompatible con la de familia numerosa del art. 14: cada *scope*
   calcula la suya y el llamador entrega `$0` en la que no aplique (ADR 004 §2; lo documenta
   `Andalucia_birth_and_adoption_deductions`). Las dos deducciones de este módulo son
   independientes entre sí y el texto no las declara incompatibles.

## Artículo 4. Concepto de familia monoparental.

###### Artículo 4. Concepto de familia monoparental.

A los efectos de esta Ley, en los casos de separación legal o cuando no existiera vínculo matrimonial, tendrá la consideración de familia monoparental la formada por la madre o el padre y los hijos que convivan con una u otro y que reúnan alguno de los siguientes requisitos:

a) Hijos menores de edad, con excepción de los que, con el consentimiento de los padres, vivan independientes de éstos.

b) Hijos mayores de edad con discapacidad a quienes, por resolución judicial, asista un curador.

El art. 4 delimita el supuesto de hecho del art. 13: la familia la forma el progenitor que convive
con los hijos que cumplen la letra a) o la letra b), y la calificación llega al módulo en
`single_parent_family`.

## Artículo 5. Concepto de familia numerosa.

###### Artículo 5. Concepto de familia numerosa.

1\. A los efectos de esta Ley, el concepto de familia numerosa es el fijado en el artículo 2 de la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, o norma que la sustituya.

2\. La aplicación de los beneficios fiscales previstos en esta Ley para los miembros de familias numerosas queda condicionada a que los contribuyentes ostenten, a la fecha del devengo del impuesto, el título de familia numerosa que acredita dicha condición y categoría.

El apartado 1 remite a la Ley 40/2003 para el concepto y el apartado 2 exige el título vigente a la
fecha de devengo, con su categoría: los dos datos viajan en las entradas del *scope* del art. 14.

## Artículo 13. Deducción autonómica para madre o padre de familia monoparental y, en su caso, con ascendientes mayores de 75 años.

###### Artículo 13. Deducción autonómica para madre o padre de familia monoparental y, en su caso, con ascendientes mayores de 75 años.

1\. Sin perjuicio de lo dispuesto en el apartado 2 de este artículo, los contribuyentes que sean madres o padres de familia monoparental en la fecha del devengo del impuesto tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 100 euros.

Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros en tributación individual o a 100.000 euros en caso de tributación conjunta.

2\. La deducción prevista en el apartado anterior se incrementará adicionalmente en 100 euros por cada ascendiente que conviva con la familia monoparental, siempre que éstos generen el derecho a la aplicación del mínimo por ascendientes mayores de 75 años establecido en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando varios contribuyentes tengan derecho a la aplicación de la deducción prevista en el apartado 2, se estará a las reglas de prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

El apartado 1 concede 100 euros al progenitor de familia monoparental y somete el derecho a la suma
de las dos bases imponibles; el apartado 2 añade otros 100 euros por cada ascendiente que conviva con
la familia y que genere el mínimo estatal de ascendientes mayores de 75 años; el apartado 3 remite al
prorrateo y a los límites de la normativa estatal.

```catala
scope AndaluciaSingleParentFamilyDeduction:
  # Art. 13.1, párrafo segundo: «cuando la suma de las bases imponibles general y del ahorro no sea
  # superior a 80.000 euros en tributación individual o a 100.000 euros en caso de tributación
  # conjunta». «No sea superior» es `<=` (ADR 003 §1.1): 80.000,00 euros exactos en individual y
  # 100.000,00 en conjunta dan derecho, y un céntimo más lo quita. Una base negativa se conserva con
  # su signo (ADR 003 §4.1) y el límite se cumple igual.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $80,000.00
    else (general_tax_base + savings_tax_base) <= $100,000.00

  # Art. 13.1: «una deducción de 100 euros» para las madres o padres de familia monoparental a la
  # fecha del devengo. Es una cuantía legal en `money`, no un umbral de comparación.
  definition base_amount equals $100.00

  # Art. 13.2: «se incrementará adicionalmente en 100 euros por cada ascendiente que conviva con la
  # familia monoparental», siempre que genere el derecho al mínimo por ascendientes mayores de 75
  # años de los arts. 59 y 61 LIRPF. El contador llega ya depurado por el llamador y se acota en 0
  # (precondición entero >= 0); el producto sobre `money` es único.
  definition ascendants_increment equals
    $100.00 * (decimal of (Integer.max of (cohabiting_ascendants_over_75_count, 0)))

  # Art. 13.3: el prorrateo por partes iguales entre los contribuyentes con derecho se compone en
  # `decimal` para no redondear dos veces. El número de contribuyentes es una precondición
  # (entero >= 1) y se acota a 1 para que un valor fuera de contrato no divida por cero (ADR 003
  # §4.4 y clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 4 y 13.1: sin familia monoparental, o con la suma de las bases imponibles por encima del
  # límite del párrafo segundo del apartado 1, no hay derecho a la deducción.
  label no_right_to_single_parent_family_deduction_art_13
  definition single_parent_family_deduction equals $0

  # Art. 13.1 y 13.2: 100 euros más 100 euros por cada ascendiente que conviva con la familia, en la
  # parte que corresponda a cada contribuyente con derecho (art. 13.3). La suma de las dos cuantías
  # legales se queda en `money` y el único producto sobre `money` redondea una sola vez al céntimo
  # (ADR 003 §3.c.1 y §3.d.1). El importe nunca es negativo (ADR 003 §4.1).
  label single_parent_family_deduction_art_13_1
  exception no_right_to_single_parent_family_deduction_art_13
  definition single_parent_family_deduction
  under condition single_parent_family and income_limit_met
  consequence equals
    Money.max of $0, ((base_amount + ascendants_increment) * sharing_share)
```

## Artículo 14. Deducción autonómica para familia numerosa.

###### Artículo 14. Deducción autonómica para familia numerosa.

1\. Los contribuyentes que sean ascendientes y formen parte de una familia numerosa tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 200 euros, en el caso de familias numerosas de categoría general, y de 400 euros para el caso de familias de categoría especial.

2\. De igual forma, tendrán derecho a esta deducción los hermanos huérfanos en los casos establecidos en los párrafos d) y e) del artículo 2.2 de la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

3\. Será requisito para la práctica de esta deducción que la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros en tributación individual o a 30.000 euros en caso de tributación conjunta.

4\. Cuando sean varios los contribuyentes que tengan derecho a la aplicación de la deducción, su importe se distribuirá por partes iguales.

El apartado 1 fija la cuantía según la categoría —200 euros para la general y 400 para la especial—;
el apartado 2 extiende el derecho a los hermanos huérfanos de la Ley 40/2003; el apartado 3 exige que
la suma de las dos bases imponibles no supere 25.000 euros en individual ni 30.000 en conjunta; y el
apartado 4 reparte el importe por partes iguales entre los contribuyentes con derecho.

```catala
scope AndaluciaLargeFamilyDeduction:
  # Arts. 5.2, 14.1 y 14.2: el derecho nace del título de familia numerosa vigente a la fecha de
  # devengo o de la condición de hermano huérfano en los supuestos de los párrafos d) y e) del art.
  # 2.2 de la Ley 40/2003. Los dos hechos son positivos y llegan acreditados por el llamador.
  definition entitlement_met equals
    large_family_title or orphan_siblings_in_large_family

  # Art. 14.3: «que la suma de las bases imponibles general y del ahorro no sea superior a 25.000
  # euros en tributación individual o a 30.000 euros en caso de tributación conjunta». «No sea
  # superior» es `<=` (ADR 003 §1.1): 25.000,00 euros exactos en individual y 30.000,00 en conjunta
  # dan derecho. Una base negativa se conserva con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $30,000.00

  # Art. 14.1: «una deducción de 200 euros, en el caso de familias numerosas de categoría general».
  # Es una cuantía legal en `money`.
  label base_amount_art_14_1
  definition base_amount equals $200.00

  # Art. 14.1, segunda mitad: «y de 400 euros para el caso de familias de categoría especial». Es una
  # excepción de la regla anterior, no una condición negativa (AGENTS.md §1.2). Una unidad sin título
  # no tiene categoría especial y se queda en los 200 euros.
  label special_category_amount_art_14_1
  exception base_amount_art_14_1
  definition base_amount
  under condition large_family_special_category
  consequence equals $400.00

  # Art. 14.4: el reparto por partes iguales se compone en `decimal` para no redondear dos veces. El
  # número de contribuyentes con derecho es una precondición (entero >= 1) y se acota a 1 para que un
  # valor fuera de contrato no divida por cero (ADR 003 §4.4 y clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 5.2 y 14.1 a 14.3: sin título de familia numerosa ni condición de hermano huérfano, o con
  # la suma de las bases imponibles por encima del límite, no hay derecho a la deducción.
  label no_right_to_large_family_deduction_art_14
  definition large_family_deduction equals $0

  # Art. 14.1, 14.2 y 14.4: la cuantía de la categoría, repartida por partes iguales entre los
  # contribuyentes con derecho. El único producto sobre `money` redondea una sola vez al céntimo (ADR
  # 003 §3.c.1 y §3.d.1) y el importe nunca es negativo (ADR 003 §4.1).
  label large_family_deduction_art_14_1
  exception no_right_to_large_family_deduction_art_14
  definition large_family_deduction
  under condition entitlement_met and income_limit_met
  consequence equals
    Money.max of $0, (base_amount * sharing_share)
```
