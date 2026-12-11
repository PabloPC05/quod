> Module CastileLaMancha_birth_and_family_deductions
> Using Fiscal_types

# W2-CM-02 — Deducciones por nacimiento o adopción, familia numerosa y familia monoparental (arts. 1, 2 y 2 bis)

Las tres deducciones de la cuota íntegra autonómica de Castilla-La Mancha que giran alrededor de los
hijos y de la estructura familiar: la del art. 1 por los hijos nacidos o adoptados en el período
impositivo —100 euros por un parto o adopción de un hijo, 500 por dos y 900 por tres o más—, la del
art. 2 por el título de familia numerosa —200 euros en categoría general y 400 en especial, con 300
y 900 cuando algún miembro con derecho al mínimo por discapacidad acredita el 65 por 100—, y la del
art. 2 bis por la familia monoparental —200 euros—. Las tres están sujetas al límite de base
imponible del art. 13.2 y a la reducción por prorrateo del art. 13.4, párrafo segundo, que es la que
este módulo recibe ya resuelta como fracción del llamador.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`): líneas 129 a 137 para el art. 1 —la letra c), que el
bloque de líneas 129 a 136 no alcanza, se abre en su propia línea del mismo precepto—, 139 a 147
para el art. 2 —el apartado 2, que el bloque de líneas 139 a 146 no alcanza, se abre igualmente en
su línea—, 149 a 162 para el art. 2 bis y 669 a 694 para el art. 13. Se omiten las tres notas
`<small>` de consolidación del BOE (líneas 164, 695, 697 y 699) porque no forman parte del texto
articulado y el intérprete de Catala 1.3.2 no admite líneas que empiecen por `>` fuera de los bloques
de código.

`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §9 se refiere a esta comunidad, pero resuelve el
art. 12 bis (residencia habitual en zonas rurales), que no es ninguno de los artículos de este
ticket: aquí mandan el texto de los arts. 1, 2, 2 bis y 13 y las convenciones generales del ADR 003.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La deducción del art. 1 es por parto o adopción, no por declaración.** El texto concede las
   cantidades «por hijos nacidos o adoptados en el periodo impositivo» y las escalona por el número
   de hijos de cada parto («partos o adopciones de un hijo», «de dos hijos», «de tres o más hijos»),
   de modo que dos partos de un hijo dan 100 + 100 = 200 euros y no los 500 de un parto de dos. La
   entrada es una lista `children_per_birth` con un elemento por parto o adopción —el número de
   hijos de ese parto—, ya depurada por el llamador: que los hijos generen el derecho al mínimo por
   descendientes es un hecho acreditado (arts. 58 y 61 LIRPF) y el módulo no reclasifica a nadie
   (ADR 003 §4.4).
2. **«No sea superior a» es `<=` (ADR 003 §1.1).** La base imponible del art. 13.2 —suma de la base
   imponible general y la del ahorro— se compara en `money` con 27.000,00 euros en tributación
   individual y 36.000,00 en conjunta: el importe exacto del umbral da derecho a la deducción y el
   céntimo siguiente la deja en cero. Una base negativa se conserva con su signo (arts. 48.a y 50.3
   LIRPF, ADR 003 §4.1): el límite se cumple igual y el módulo no la recorta a cero antes de
   comparar.
3. **Las tres letras del art. 1 y las dos del art. 2.1 son escalones excluyentes y el texto resuelve
   cuál aplica, no el contribuyente.** En el art. 2.1 la categoría general del apartado a) es la
   regla base y las otras tres cuantías —categoría especial del b), y las de 300 y 900 euros del
   apartado 2— se encadenan con `label`/`exception` en el orden del texto, cada una con su condición
   positiva, sin ninguna condición negativa del llamador (`AGENTS.md` §1.2 y ADR 003 §4.3). En el
   art. 1 el escalón depende del número de hijos de *cada* parto y no del total de la declaración,
   así que la cuantía por parto se selecciona dentro del recorrido de la lista con la escalera de
   `if` del propio recorrido, donde las tres letras no pueden concurrir sobre el mismo elemento y no
   hay `Conflict` que resolver.
4. **El prorrateo del art. 13.4, párrafo segundo, entra como fracción del llamador.** El precepto
   reduce «el importe de la deducción para los demás contribuyentes» a «la proporción que resulte de
   la aplicación de las normas para el prorrateo del mínimo por descendientes», y esa proporción
   depende de cuántos contribuyentes tienen derecho sobre los mismos descendientes y de si alguno
   incumple el art. 13.2 (art. 61.1.ª LIRPF, partes iguales): es un dato de la unidad familiar que el
   módulo recibe ya calculado en `proration_share`. La fracción se acota en `[0, 1]` (ADR 003
   §3.e.2) por los dos extremos, y 1 —el valor por defecto— significa que no hay reducción.
5. **Un solo redondeo (ADR 003 §3.d.1).** La suma de las cuantías de cada parto se hace sobre
   céntimos exactos (ADR 003 §3.b) y el único producto de la cadena es el de esa suma por la
   fracción del art. 13.4, que se compone en `decimal` y se convierte a `money` una sola vez. No hay
   dos productos ni dos divisiones encadenados sobre `money`.
6. **Suelo en `$0` en el total y en cada parto (ADR 003 §4.1).** Una deducción en cuota es una
   minoración y su importe nunca es negativo: la salida se acota con `Money.max of $0, (…)` y cada
   sumando del recorrido del art. 1 también, de modo que una lista vacía —`Money.sum` de una lista
   vacía es cero— o un número de hijos fuera de dominio dan 0,00 euros y no un importe negativo.
7. **El 65 por 100 del art. 2.2 es una frontera de hecho acreditado, no de importe.** El precepto
   exige que el cónyuge o descendiente con derecho al mínimo personal y familiar tenga acreditado
   «un grado de discapacidad igual o superior al 65 por ciento» y que genere el derecho al mínimo por
   discapacidad del art. 60 LIRPF; el grado y su reconocimiento son del llamador (ADR 003 §4.2) y
   entran como un booleano ya resuelto con el umbral `>= 65 %`.
8. **La exclusión del art. 2 bis.3 también es del llamador.** La persona viuda o en situación
   equiparada condenada por sentencia firme por homicidio doloso sobre su cónyuge o ex cónyuge no es
   familia monoparental; el módulo no juzga sentencias ni reconstruye la situación, y recibe
   `single_parent_family = false` cuando concurre (ADR 003 §4.4). Lo mismo vale para las condiciones
   del apartado 2 —menor de edad o mayor con medidas de apoyo, convivencia, dependencia económica
   exclusiva con derecho a la totalidad del mínimo por descendientes y ausencia de anualidades por
   alimentos—.
9. **Las tres deducciones se calculan por separado.** El art. 13.3 declara incompatibles las del
   art. 2 y el art. 9 ter y las del art. 2 bis y el art. 9 quater, pero no las de los arts. 1, 2 y
   2 bis entre sí: cada *scope* publica la suya y la incompatibilidad con las deducciones de otros
   tickets de la tanda se resuelve en el llamador (ADR 003 §4.3).
10. **Las cuantías fijas no son umbrales de comparación.** Los 100, 500, 900, 200, 400, 300 y 900
    euros y el 65 por 100 son importes y un hecho que el texto fija, no fronteras que se puedan
    cruzar: se prueban por su valor exacto. Los únicos umbrales con céntimos de estos artículos son
    27.000,00 y 36.000,00 euros, y son los que llevan las tres pruebas de frontera.

## Texto literal

###### Artículo 1. Deducción por nacimiento o adopción de hijos.

Siempre que generen el derecho a la aplicación del mínimo por descendientes establecido en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, los contribuyentes podrán deducirse de la cuota íntegra autonómica las siguientes cantidades por hijos nacidos o adoptados en el periodo impositivo:

a) 100 euros en el caso de partos o adopciones de un hijo.

b) 500 euros en el caso de partos o adopciones de dos hijos.

c) 900 euros en el caso de partos o adopciones de tres o más hijos.

###### Artículo 2. Deducción por familia numerosa.

1\. Los contribuyentes que a la fecha de devengo del impuesto tengan reconocida la condición de familia numerosa, de conformidad con lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, podrán deducirse de la cuota íntegra autonómica las siguientes cantidades:

a) Familias numerosas de categoría general: 200 euros.

b) Familias numerosas de categoría especial: 400 euros

2\. Las deducciones serán de 300 y 900 euros, respectivamente, cuando alguno de los cónyuges o descendientes a los que sea de aplicación el mínimo personal y familiar del impuesto, tenga acreditado un grado de discapacidad igual o superior al 65 por ciento y generen el derecho a la aplicación del mínimo por discapacidad establecido en la Ley 35/2006, de 28 de noviembre.

###### Artículo 2 bis. Deducción por familia monoparental.

1\. El padre o la madre que a la fecha de devengo del impuesto formen parte de una familia monoparental, podrán deducirse de la cuota íntegra autonómica la cantidad de 200 euros.

2\. A los efectos de esta deducción, y sin perjuicio del concepto legal que pueda establecer la legislación básica estatal, o en su caso, la normativa regional, tendrá la consideración de familia monoparental la formada por la madre o el padre separados legalmente o sin vínculo matrimonial y las hijas e hijos que convivan y dependan económicamente de forma exclusiva de una u otro y que reúnan alguno de los siguientes requisitos:

a) Ser menores de edad, con excepción de quienes, con el consentimiento de los padres, vivan independientes de estos.

b) Ser mayores de edad que tengan establecidas alguna de las medidas de apoyo para el ejercicio de su capacidad jurídica de acuerdo con la legislación civil.

Se entenderá que hay dependencia económica de forma exclusiva, cuando la madre o el padre tenga derecho a la totalidad del mínimo por descendiente previsto en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, respecto de las hijas e hijos que integran la familia monoparental y no perciba anualidades por alimentos por las hijas e hijos.

3\. A los efectos de esta deducción, en ningún caso se considerará familia monoparental la persona viuda o en situación equiparada que hubiere sido condenada por sentencia firme por la comisión de un delito doloso de homicidio en cualquiera de sus formas, cuando la víctima fuera su cónyuge o ex-cónyuge o persona que hubiera estado ligada a ella por una análoga relación de afectividad.

###### Artículo 13. Normas comunes para la aplicación de las deducciones establecidas en los artículos anteriores.

1\. Las deducciones establecidas en los artículos anteriores se aplicarán conforme la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas por el orden con el que se regulan en la presente ley.

2\. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

3\. Las siguientes deducciones son incompatibles entre sí:

a) Las previstas en los artículos 2 y 9 ter.

b) Las previstas en los artículos 2 bis y 9 quater.

c) Las previstas en los artículos 4 y 9 quinquies.

d) Las previstas en los artículos 4 y 5 son incompatibles entre sí respecto de una misma persona. En los casos de tributación conjunta, la deducción aplicable por descendientes con discapacidad será la establecida en el artículo 5 de esta ley.

e) Las previstas en el artículo 6 con las establecidas en los artículos 4 y 5, respecto de la misma persona mayor de 75 años. En los supuestos en los que la persona mayor de 75 años tenga un grado de discapacidad acreditado igual o superior al 65 por ciento, se aplicarán las deducciones establecidas en los artículos 4 o 5 que, en su calidad de contribuyente o de ascendiente del contribuyente, respectivamente, le corresponda.

f) Las previstas en los artículos 9, 9 bis, 9 ter, 9 quáter y 9 quinquies.

g) Las previstas en los artículos 12 y 12 ter.

4\. Para la aplicación de las deducciones establecidas en los artículos 1, 2, 2 bis, 3, 3 bis, 4, 5 y 6 se tendrán en cuenta las normas para la aplicación del mínimo del contribuyente, por descendientes, ascendientes y discapacidad contenidas en la Ley 35/2006, de 28 de noviembre.

No obstante, cuando dos o más contribuyentes tengan derecho a la aplicación de las deducciones previstas en los artículos 1, 2, 5 y 6.2 de esta ley, respecto de los mismos ascendientes, descendientes o personas mayores de 75 años, y alguno de ellos no cumpla el requisito establecido en el apartado 2 de este artículo, el importe de la deducción para los demás contribuyentes quedará reducido a la proporción que resulte de la aplicación de las normas para el prorrateo del mínimo por descendientes, ascendientes y discapacidad previstas en la Ley 35/2006, de 28 de noviembre.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`, ticket
`W2-CM-02`, huella `2695798a531a78e794625bc05bec1183f01de9b525849b05c6b30c82b0dd972b`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileLaManchaBirthOrAdoptionDeduction:
  # Art. 1: por los hijos nacidos o adoptados en el período impositivo que generen el derecho
  # al mínimo por descendientes (arts. 58 y 61 LIRPF), 100 euros por un parto o adopción de un
  # hijo, 500 por dos hijos y 900 por tres o más. Lo que genera el derecho es el número de
  # hijos de cada parto y no el total de nacimientos del ejercicio (Manual de Renta 2025).
  input children_per_birth content list of integer
  # Art. 13.2: «la suma de la base imponible general y la del ahorro, casillas [0435] y [0460]
  # del contribuyente, no supere: 27.000 euros en tributación individual; 36.000 euros en
  # tributación conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: cuando otro contribuyente con derecho sobre los mismos
  # descendientes no cumpla el requisito del art. 13.2, «el importe de la deducción para los
  # demás contribuyentes quedará reducido a la proporción que resulte de la aplicación de las
  # normas para el prorrateo del mínimo por descendientes» (art. 61.1.ª LIRPF: partes iguales).
  # Fracción en [0, 1]; por defecto 1.
  input proration_share content decimal
  internal income_limit_met content boolean
  internal amount_per_birth content money
  internal birth_deduction_before_sharing content money
  output birth_or_adoption_deduction content money

declaration scope CastileLaManchaLargeFamilyDeduction:
  # Art. 2.1: título de familia numerosa vigente a la fecha de devengo (Ley 40/2003): 200 euros
  # en categoría general y 400 euros en categoría especial.
  input large_family_title content boolean
  input large_family_special_category content boolean
  # Art. 2.2: 300 y 900 euros, respectivamente, cuando algún cónyuge o descendiente al que sea
  # de aplicación el mínimo personal y familiar tenga acreditado un grado de discapacidad igual
  # o superior al 65 por ciento y genere el derecho al mínimo por discapacidad (art. 60 LIRPF).
  input family_member_with_disability_at_least_65 content boolean
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo por descendientes.
  input proration_share content decimal
  internal income_limit_met content boolean
  internal large_family_amount content money
  output large_family_deduction content money

declaration scope CastileLaManchaSingleParentFamilyDeduction:
  # Art. 2 bis.1: 200 euros para el padre o la madre que a la fecha de devengo forme parte de
  # una familia monoparental en el sentido del apartado 2 (hijas e hijos menores de edad, o
  # mayores con medidas de apoyo, que convivan y dependan económicamente de forma exclusiva,
  # con derecho a la totalidad del mínimo por descendientes y sin anualidades por alimentos) y
  # que no incurra en la exclusión del apartado 3.
  input single_parent_family content boolean
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo por descendientes.
  input proration_share content decimal
  internal income_limit_met content boolean
  internal single_parent_amount content money
  output single_parent_family_deduction content money
```

## Implementación

### Artículos 1 y 13.2. Nacimiento o adopción con el límite de base imponible

La cuantía de cada parto sale de las tres letras del art. 1 y se suma en `money` sobre céntimos
exactos; el límite del art. 13.2 se modela como la regla base de importe cero y su excepción
positiva, y el prorrateo del art. 13.4 se aplica después, una sola vez, con la fracción acotada.

```catala
scope CastileLaManchaBirthOrAdoptionDeduction:
  # Art. 13.2: «cuya base imponible, entendiendo como tal la suma de la base imponible general y la
  # del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en
  # tributación conjunta». «No sea superior» es `<=` (ADR 003 §1.1) y la comparación es entre
  # importes en `money`, la suma de las dos bases sin conversión y sin recortar una base negativa
  # (arts. 48.a y 50.3 LIRPF; nota 2 de la cabecera).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $36,000.00
    else (general_tax_base + savings_tax_base) <= $27,000.00

  # Art. 1.a), b) y c): «100 euros en el caso de partos o adopciones de un hijo», «500 euros en el
  # caso de partos o adopciones de dos hijos», «900 euros en el caso de partos o adopciones de tres o
  # más hijos». La cuantía depende del número de hijos de cada parto y no del total del ejercicio
  # (nota 1): el recorrido de la lista selecciona el escalón de cada parto, donde las tres letras no
  # pueden concurrir sobre el mismo elemento, y la suma se hace con `Money.sum` sobre céntimos ya
  # exactos (ADR 003 §3.b). Un número de hijos fuera de dominio —cero o negativo, que es un dato
  # fuera de contrato del llamador (ADR 003 §4.4)— no aporta sumando (ADR 003 §4.1).
  definition amount_per_birth equals
    Money.sum of (map each children_count among children_per_birth to
      (if children_count >= 3 then $900.00
       else if children_count = 2 then $500.00
       else if children_count = 1 then $100.00
       else $0.00))

  # Art. 13.2: sin el requisito de base imponible no hay deducción. Es la regla base del `scope` y la
  # concesión es su excepción, de modo que el requisito no se escribe como una condición negativa del
  # llamador (AGENTS.md §1.2 y `docs/CATALA_1X_SPEC.md` §3.3).
  label birth_deduction_over_income_limit_art_13_2
  definition birth_deduction_before_sharing equals $0.00

  # Art. 1 con el art. 13.2: con la base imponible dentro del límite, el importe de la deducción es la
  # suma de las cuantías de los partos o adopciones del período, antes del prorrateo del art. 13.4.
  label birth_deduction_within_income_limit_art_13_2
  exception birth_deduction_over_income_limit_art_13_2
  definition birth_deduction_before_sharing
  under condition income_limit_met
  consequence equals amount_per_birth

  # Art. 13.4, párrafo segundo: «el importe de la deducción para los demás contribuyentes quedará
  # reducido a la proporción que resulte de la aplicación de las normas para el prorrateo del mínimo
  # por descendientes» (art. 61.1.ª LIRPF, partes iguales). La fracción entra ya calculada por el
  # llamador y se acota en `[0, 1]` por los dos extremos (ADR 003 §3.e.2): por abajo con
  # `Decimal.max` y por arriba con un `if` explícito, porque Catala 1.3.2 solo documenta
  # `Decimal.max` (`docs/CATALA_1X_SPEC.md` §2). El valor 1 es el de por defecto y significa que no
  # hay reducción.
  definition birth_or_adoption_deduction equals
    let proration_fraction equals
          (if proration_share > 1.0 then 1.0 else Decimal.max of 0.0, proration_share)
    in
    # Art. 1 con los arts. 13.2 y 13.4: el único producto de la cadena es el de la deducción ya
    # sumada en céntimos exactos por la fracción del prorrateo, de modo que hay un solo redondeo
    # (ADR 003 §3.d.1). El suelo en `$0` deja escrito que una deducción en cuota nunca es negativa
    # (ADR 003 §4.1).
    Money.max of $0, (birth_deduction_before_sharing * proration_fraction)
```

### Artículo 2. Familia numerosa y sus cuantías por discapacidad

Las cuatro cuantías del art. 2 se encadenan con `label`/`exception` en el orden del texto —categoría
general, categoría especial, y las dos del apartado 2 para la familia con miembro con discapacidad
del 65 por 100— y la deducción se condiciona al título acreditado y al límite del art. 13.2.

```catala
scope CastileLaManchaLargeFamilyDeduction:
  # Art. 13.2: el límite es el mismo de la deducción del art. 1 y la suma de las dos bases se compara
  # en `money` con 27.000,00 euros en tributación individual y 36.000,00 en conjunta (nota 2).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $36,000.00
    else (general_tax_base + savings_tax_base) <= $27,000.00

  # Art. 2.1.a): «Familias numerosas de categoría general: 200 euros». Es la regla general de la
  # cadena y la cuantía de la familia numerosa que no es de categoría especial ni tiene miembro con
  # el grado de discapacidad del apartado 2.
  label general_category_amount_art_2_1_a
  definition large_family_amount equals $200.00

  # Art. 2.1.b): «Familias numerosas de categoría especial: 400 euros». La categoría especial y la
  # general son excluyentes por definición (arts. 2 y 3 de la Ley 40/2003) y el texto resuelve cuál
  # aplica: la excepción la sustituye, no la suma (nota 3).
  label special_category_amount_art_2_1_b
  exception general_category_amount_art_2_1_a
  definition large_family_amount
  under condition large_family_special_category
  consequence equals $400.00

  # Art. 2.2: «Las deducciones serán de 300 y 900 euros, respectivamente, cuando alguno de los
  # cónyuges o descendientes a los que sea de aplicación el mínimo personal y familiar del impuesto,
  # tenga acreditado un grado de discapacidad igual o superior al 65 por ciento y generen el derecho
  # a la aplicación del mínimo por discapacidad». Los 300 euros son la cuantía de la categoría
  # general con ese grado; el grado y su reconocimiento son del llamador (nota 7) y el umbral entra
  # como el booleano ya resuelto contra el 65 por 100.
  label disability_general_category_amount_art_2_2
  exception special_category_amount_art_2_1_b
  definition large_family_amount
  under condition family_member_with_disability_at_least_65
  consequence equals $300.00

  # Art. 2.2: los 900 euros son la cuantía de la categoría especial con miembro con el grado del 65
  # por 100. La condición es la conjunción positiva de las dos anteriores y la regla es la última de
  # la cadena, así que prevalece sobre las dos que podría solapar (ADR 003 §4.3).
  label disability_special_category_amount_art_2_2
  exception disability_general_category_amount_art_2_2
  definition large_family_amount
  under condition family_member_with_disability_at_least_65 and large_family_special_category
  consequence equals $900.00

  # Art. 2.1: sin título de familia numerosa reconocido a la fecha de devengo no hay deducción, y el
  # art. 13.2 añade su propio requisito de base imponible. La regla base es de importe cero y la
  # concesión es su excepción (nota 3 y AGENTS.md §1.2).
  label large_family_deduction_over_income_limit_or_without_title_art_13_2
  definition large_family_deduction equals $0.00

  # Arts. 2.1, 2.2, 13.2 y 13.4: con el título acreditado y la base imponible dentro del límite, la
  # deducción es la cuantía de la cadena reducida a la fracción del prorrateo, que se acota en
  # `[0, 1]` (ADR 003 §3.e.2) y se aplica una sola vez sobre un importe legal exacto (ADR 003
  # §3.d.1). El suelo en `$0` deja escrito que la deducción nunca es negativa (ADR 003 §4.1).
  label large_family_deduction_art_2
  exception large_family_deduction_over_income_limit_or_without_title_art_13_2
  definition large_family_deduction
  under condition large_family_title and income_limit_met
  consequence equals
    let proration_fraction equals
          (if proration_share > 1.0 then 1.0 else Decimal.max of 0.0, proration_share)
    in Money.max of $0, (large_family_amount * proration_fraction)
```

### Artículo 2 bis. Familia monoparental

La cuantía del art. 2 bis.1 es única —200 euros— y el `scope` la concede cuando el llamador acredita
la condición de familia monoparental del apartado 2 y no concurre la exclusión del apartado 3, con el
límite del art. 13.2.

```catala
scope CastileLaManchaSingleParentFamilyDeduction:
  # Art. 13.2: el límite de base imponible del art. 2 bis es el mismo de las otras dos deducciones del
  # ticket (nota 2); el art. 13.2 nombra expresamente el art. 2 bis en su lista.
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $36,000.00
    else (general_tax_base + savings_tax_base) <= $27,000.00

  # Art. 2 bis.1: «podrán deducirse de la cuota íntegra autonómica la cantidad de 200 euros». Es una
  # cuantía única por declaración y no por hijo.
  definition single_parent_amount equals $200.00

  # Art. 2 bis.1 con el apartado 2: sin la condición de familia monoparental —y sin el requisito de
  # base imponible del art. 13.2, que el precepto nombra— no hay deducción. La regla base es de
  # importe cero y la concesión es su excepción (AGENTS.md §1.2).
  label single_parent_family_deduction_not_applicable_art_2_bis_2
  definition single_parent_family_deduction equals $0.00

  # Arts. 2 bis.1 y 13.4, párrafo segundo: con la condición acreditada y la base imponible dentro del
  # límite, la deducción es la cuantía del precepto reducida a la fracción del prorrateo, acotada en
  # `[0, 1]` (ADR 003 §3.e.2) y aplicada una sola vez sobre un importe legal exacto (ADR 003
  # §3.d.1). El suelo en `$0` deja escrito que la deducción nunca es negativa (ADR 003 §4.1).
  label single_parent_family_deduction_art_2_bis_1
  exception single_parent_family_deduction_not_applicable_art_2_bis_2
  definition single_parent_family_deduction
  under condition single_parent_family and income_limit_met
  consequence equals
    let proration_fraction equals
          (if proration_share > 1.0 then 1.0 else Decimal.max of 0.0, proration_share)
    in Money.max of $0, (single_parent_amount * proration_fraction)
```
