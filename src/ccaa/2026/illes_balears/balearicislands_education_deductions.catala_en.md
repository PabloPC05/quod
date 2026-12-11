> Module BalearicIslands_education_deductions
> Using Fiscal_types

# W2-IB-07 — Deducciones por libros de texto, aprendizaje extraescolar de idiomas y estudios superiores fuera de la isla de residencia (Illes Balears)

Decreto Legislativo 1/2014, de 6 de junio, por el que se aprueba el Texto Refundido de las
disposiciones legales de la Comunidad Autónoma de las Illes Balears en materia de tributos cedidos
por el Estado. Texto literal copiado sin modificar de
`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma `CCAA_ILLES_BALEARS` del
`sources/MANIFEST.json`, commit `7662a9e5c3e3b2220359bd58185c68a1ce678915`): el art. 4 en sus
líneas 356 a 381, el art. 4 bis en sus líneas 382 a 397 y el art. 4 ter en sus líneas 398 a 423. Se
copian también, con su texto intacto, las notas `<small>` de consolidación que cierran los tres
preceptos: van como elementos de lista (`- <small>`) y no como citas `>`, porque el analizador de
Catala 1.3.2 lee el `>` de una cita como directiva —la misma convención de
`src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md:99`—, y solo cambia la decoración de
Markdown, no el texto. El articulado vigente en 2026 de los arts. 4 y 4 bis lleva la redacción de la
Ley 11/2022 y la del Decreto-ley 4/2022, y el del art. 4 ter y del apartado 4 del art. 4 la de la Ley
11/2023 y la de la Ley 6/2025. La norma no contiene redacción con efectos 1 de enero de 2027.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-07`, huella
`1d0a6dadec617415793c6b6728555395d782ab1a36ff3d5d4a72c24d80add76d`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope BalearicIslandsTextbooksDeduction:
  # Art. 4.1: «se deducirá el 100% de los importes destinados a estos gastos por cada hijo que
  # curse estos estudios, hasta el límite máximo de 220 euros por hijo».
  # Art. 4.4: el límite «será de 350 euros por hijo» cuando el contribuyente sea menor de 30
  # años, tenga un grado de discapacidad igual o superior al 33 %, tenga derecho al mínimo por
  # discapacidad de ascendientes o descendientes, integre una familia numerosa o una familia
  # monoparental de las previstas en el art. 7.7 de la Ley 8/2018 o sea un trabajador autónomo
  # dado de alta 183 días o más.
  input textbook_expenses content list of money
  input enhanced_cap_circumstances_met content boolean
  # Art. 4.3: «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación conjunta y de 33.000 euros en el caso de tributación individual». Art. 4.4,
  # párrafo segundo: +20 % para familias numerosas o monoparentales y +30 % para las familias
  # numerosas de categoría especial.
  input large_family_general_or_single_parent_category content boolean
  input large_family_special_category content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4.2, párrafo segundo: si los hijos conviven con ambos padres y estos tributan
  # individualmente, se prorratean por partes iguales tanto las cantidades satisfechas como el
  # límite máximo.
  input taxpayers_sharing_deduction content integer
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal cap_per_child content decimal
  internal deductible_expenses content list of decimal
  internal deduction_per_child content list of decimal
  output textbooks_deduction content money

declaration scope BalearicIslandsForeignLanguageLearningDeduction:
  # Art. 4 bis.1: «se deducirá el 15 % de los importes destinados a dicho aprendizaje, con el
  # límite de 110 euros por hijo». El Manual de la AEAT precisa que «el límite puede aplicarse
  # de forma global para el conjunto de hijos que den derecho a la aplicación del mínimo por
  # descendientes», y esa lectura global es la que se congela.
  input language_expenses content list of money
  # Art. 4 bis.3: límite de renta de 33.000 / 52.800 euros, sin incrementos por familia
  # numerosa.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4 bis.2: prorrateo por partes iguales entre los dos padres en declaración individual.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal aggregate_cap content decimal
  internal deductible_expenses content decimal
  output foreign_language_learning_deduction content money

declaration scope BalearicIslandsHigherEducationAwayFromIslandDeduction:
  # Art. 4 ter.1: «una deducción de 1.800 euros por cada descendente que dependa económicamente
  # del contribuyente y curse, fuera de la isla del archipiélago balear en que se encuentre la
  # residencia habitual del contribuyente, estudios ... de educación superior, con el límite
  # del 50 % de la cuota íntegra autonómica».
  input qualifying_descendants_count content integer
  # Art. 4 ter.3 a): los estudios deben completar un curso académico o un mínimo de 30
  # créditos; c): el descendiente no puede obtener rentas superiores a 8.000 euros. Hechos del
  # llamador, que entrega solo los descendientes que cumplen.
  # Art. 4 ter.3 b): límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Cuota íntegra autonómica del ejercicio (casilla [0546] del Manual): el tope del 50 % se
  # aplica sobre ella. La publica `BalearicIslandsGrossTax.regional_gross_tax` (W2-IB-01) y en
  # la tanda paralela entra como dato del llamador.
  input regional_gross_tax content money
  # Art. 4 ter.2: cuando los descendientes conviven con dos o más ascendientes que tributan
  # individualmente, la deducción se prorratea por partes iguales.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_before_cap content decimal
  internal gross_tax_cap content decimal
  output higher_education_away_from_island_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El tope del art. 4.1 es por hijo, no agregado.** «Hasta el límite máximo de 220 euros por
   hijo» —y de 350 con las circunstancias del apartado 4— se aplica a cada hijo por separado, tal
   como exige `docs/ADR/004-dudas-planner-oleada-2a.md` §8 para la estructura análoga de Galicia y
   repite `rounding_notes` del backlog: dos hijos con gastos de 500,00 y 20,00 euros dan
   220,00 + 20,00 = 240,00 euros, no 220,00. Por eso la entrada es una lista con un elemento por
   hijo y la salida es la suma de los sumandos ya acotados.
2. **El art. 4.4 no eleva el tope del apartado 1 por el hecho de ser familia numerosa: eleva el
   límite de renta del apartado 3.** El párrafo segundo dice «los límites de renta a que se
   refiere el apartado 3 de este artículo se incrementarán en un 20 %» y «en el caso particular de
   familias numerosas de categoría especial, en un 30 %», y el Manual de la AEAT publica las cuatro
   cifras que lo confirman (39.600 / 63.360 y 42.900 / 68.640, es decir 33.000 y 52.800
   incrementados). Los dos booleanos de familia entran, por tanto, en `income_limit` y no en
   `cap_per_child`; el tope de 350 euros por hijo depende solo de
   `enhanced_cap_circumstances_met`, que reúne las seis circunstancias alternativas del apartado 4
   (menos de 30 años, discapacidad del 33 % o más, mínimo por discapacidad de ascendientes o
   descendientes, familia numerosa, familia monoparental del art. 7.7 de la Ley 8/2018 y autónomo
   con 183 días o más de alta).
3. **La categoría especial es un supuesto particular de la familia numerosa y prevalece sobre la
   general.** «En el caso particular de familias numerosas de categoría especial, en un 30 %» es un
   subconjunto del supuesto anterior, no una tercera alternativa acumulable: las categorías general
   y especial del art. 6 de la Ley 8/2018 son excluyentes entre sí. Se resuelve con prioridad en una
   sola definición —`1.3` si `large_family_special_category`, `1.2` si
   `large_family_general_or_single_parent_category`, `1.0` en otro caso— y no con dos `exception`
   hermanas, que harían saltar un `Conflict` si el llamador marcara las dos.
4. **«No supere» es `<=` y se compara en `decimal`.** Es la desigualdad literal del art. 4.3 y del
   art. 4 ter.3.b) (ADR 003 §1.1): el importe exacto del límite conserva el derecho y el céntimo
   siguiente lo retira. La base imponible total es la suma de las bases general y del ahorro; la
   comparación se hace con `decimal of` sobre las dos entradas, no en `money`, para no desplazar el
   umbral por un redondeo intermedio (ADR 003 §3.a). La base general negativa se conserva con su
   signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se recorta.
5. **El prorrateo del art. 4.2 alcanza a las cantidades satisfechas y al tope.** El apartado 2
   párrafo segundo manda prorratear la deducción «por partes iguales en la declaración de cada uno»
   y el Manual de la AEAT precisa que «se prorratean tanto las cantidades satisfechas como el límite
   máximo». Se modela con un único factor `1 / max(taxpayers_sharing_deduction, 1)` que multiplica
   el gasto y el tope antes de compararlos, de modo que la comparación `min` es la del precepto. El
   mismo criterio, con el tope global del art. 4 bis y con los 1.800 euros del art. 4 ter, en los
   otros dos `scope`.
6. **El art. 4 bis se lee con el tope global que congela la spec.** «Con el límite de 110 euros por
   hijo» admite la lectura por hijo y la agregada; el Manual de la AEAT escribe que «el límite puede
   aplicarse de forma global para el conjunto de hijos que dan derecho a la aplicación del mínimo por
   descendientes» y la `catala-metadata` congela esa lectura (D-IB-05 del backlog). Con dos hijos y
   gastos de 2.000,00 y 100,00 euros la lectura global da `min(15 % × 2.100,00; 220,00) = 220,00` y
   la individual `min(300,00; 110,00) + min(15,00; 110,00) = 125,00`; el módulo devuelve la primera.
7. **El art. 4 ter no prorratea el tope del 50 %.** El tope se mide sobre la cuota íntegra
   autonómica de la declaración (casilla [0546]), que ya es la del contribuyente que deduce, así que
   el prorrateo del apartado 2 recae solo sobre los 1.800 euros por descendiente. El tope se compara
   en `decimal` (`50 %` de la cuota) con la deducción antes de acotar, y la conversión a `money` es
   única y final (ADR 003 §3.c.1 y §3.d.1).
8. **Los hechos del art. 4 ter.3.a) y c) y del art. 4.2 y 4 bis.2 llegan ya depurados.** El curso
   académico completo o los 30 créditos, las rentas del descendiente no superiores a 8.000 euros y
   el derecho al mínimo por descendientes del art. 58 LIRPF son hechos acreditados del llamador: el
   módulo recibe solo los hijos o descendientes que cumplen y no reconstruye el hecho ni lo
   convierte en una condición de importe (ADR 003 §4.2). La justificación documental del art. 4.3
   («mediante las facturas o los documentos equivalentes») tampoco se modela: no es una condición
   cuyo incumplimiento reduzca la cuantía.
9. **Regla base de importe cero y excepción positiva (AGENTS.md §1.2).** Cada deducción se modela
   con una regla base de `$0` —el supuesto en que no se cumple el límite de renta— y la concesión
   como `exception` de la anterior bajo la condición positiva `income_limit_met`. No aparece ningún
   `not` en `under condition`.
10. **Suelo en `$0` en cada sumando y en el total (ADR 003 §4.1).** Un gasto de entrada negativo
    aporta `$0` en lugar de restar de los demás hijos, y la salida se acota otra vez. En el art. 4
    ter el suelo cubre además la cuota íntegra autonómica negativa, que dejaría el tope del 50 % por
    debajo de cero.
11. **Divisores a salvo de cero (ADR 003 §4.4).** `taxpayers_sharing_deduction` es un entero ≥ 1 por
    contrato del llamador; un `0` o un negativo está fuera de dominio y se acota a `1` con
    `Integer.max` para que ningún prorrateo divida por cero.

## Artículo 4. Deducción por gastos de adquisición de libros de texto.


1\. Por el concepto de gastos en libros de texto editados para el desarrollo y la aplicación de los currículos correspondientes al segundo ciclo de educación infantil, a la educación primaria, a la educación secundaria obligatoria, al bachillerato y a los ciclos formativos de formación profesional específica, se deducirá el 100% de los importes destinados a estos gastos por cada hijo que curse estos estudios, hasta el límite máximo de 220 euros por hijo.

2\. A efectos de la aplicación de esta deducción, sólo podrán tenerse en cuenta los hijos que, a su vez, den derecho al mínimo por descendientes regulados en el artículo 58 de la Ley 35/2006.

Si los hijos conviven con ambos padres y éstos optan por la tributación individual, la deducción se prorrateará por partes iguales en la declaración de cada uno.

3\. En cualquier caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el caso de tributación individual, así como la justificación documental, mediante las facturas o los documentos equivalentes correspondientes, los cuales deben mantenerse a disposición de la administración tributaria.

4\. Cuando el contribuyente sea menor de 30 años, tenga reconocido un grado de discapacidad igual o superior al 33%, tenga derecho al mínimo por discapacidad de ascendientes o descendientes en el impuesto sobre la renta de las personas físicas, o sea el padre, la madre o los padres que convivan con el hijo o los hijos sometidos a la patria potestad y que integren una familia numerosa, en los términos que establece el artículo 6 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, o una familia monoparental de las previstas en el artículo 7.7 de la citada Ley 8/2018, o un trabajador autónomo que esté de alta en el régimen especial de trabajadores autónomos o por cuenta propia de la Seguridad Social que proceda un mínimo de 183 días a lo largo del periodo impositivo correspondiente, el límite máximo a que hace referencia el apartado 1 de este artículo será de 350 euros por hijo.

Además, en el supuesto de familias numerosas o monoparentales de las previstas en el artículo 7.7 de la citada Ley 8/2018, los límites de renta a que se refiere el apartado 3 de este artículo se incrementarán en un 20% y, en el caso particular de familias numerosas de categoría especial, en un 30%.

- <small>Se modifica el apartado 4 por la disposición final 2.2 de la Ley 6/2025, de 23 de julio. [Ref. BOE-A-2025-22028](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-22028)</small>

- <small>Se añade el apartado 4 por el art. 4 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

- <small>Se modifica por la disposición final 4.5 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

- <small>Se modifica el apartado 1 por la disposición final 17 del Decreto-ley 6/2022, de 13 de junio. [Ref. BOE-A-2022-13798#df-17](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-13798)</small>

- <small>Se modifica el apartado 3 por la disposición final 2.3 del Decreto-ley 4/2022, de 30 de marzo de 2022. [Ref. BOE-A-2022-9389#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9389)</small>

- <small>Se modifica por la disposición final 2.6 a 8 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

El apartado 1 fija el 100 % del gasto con un tope por hijo; el apartado 2 limita los hijos computables
a los que generan el mínimo estatal y ordena el prorrateo entre los padres que tributan
individualmente; el apartado 3 somete el derecho a la base imponible total y a la justificación
documental; y el apartado 4 eleva el tope por hijo a 350 euros cuando concurre alguna de sus
circunstancias y sube los límites de renta del apartado 3 un 20 % —un 30 % en la categoría especial
de familia numerosa—.

```catala
scope BalearicIslandsTextbooksDeduction:
  # Contrato de las entradas:
  # -- textbook_expenses: lista con un elemento por hijo, en `money`. Art. 4.1: «los importes
  #    destinados a estos gastos por cada hijo que curse estos estudios» (segundo ciclo de
  #    educación infantil, primaria, ESO, bachillerato o ciclos formativos de formación profesional
  #    específica). Art. 4.2: solo llegan los hijos que dan derecho al mínimo por descendientes del
  #    art. 58 LIRPF, con el gasto atribuido a este declarante (decisión 8).
  # -- enhanced_cap_circumstances_met: booleano. Art. 4.4, párrafo primero: una cualquiera de las
  #    seis circunstancias que elevan el tope a 350 euros por hijo —menor de 30 años, discapacidad
  #    reconocida del 33 % o más, derecho al mínimo por discapacidad de ascendientes o
  #    descendientes, familia numerosa del art. 6 de la Ley 8/2018, familia monoparental del
  #    art. 7.7 de la misma ley o autónomo con 183 días o más de alta—, acreditada por el llamador.
  # -- large_family_general_or_single_parent_category: booleano. Art. 4.4, párrafo segundo: «en el
  #    supuesto de familias numerosas o monoparentales de las previstas en el artículo 7.7», que
  #    incrementa un 20 % los límites de renta del apartado 3.
  # -- large_family_special_category: booleano. Art. 4.4, párrafo segundo: «en el caso particular de
  #    familias numerosas de categoría especial», que los incrementa un 30 % y prevalece sobre el
  #    20 % (decisión 3).
  # -- general_tax_base y savings_tax_base: `money`. Art. 4.3: la «base imponible total» es la suma
  #    de la base imponible general y de la base imponible del ahorro (arts. 48 y 49 LIRPF); la
  #    general negativa se conserva con su signo (decisión 4).
  # -- filing_mode: `Fiscal_types.FilingMode`. Art. 4.3: 52.800 euros en la tributación conjunta y
  #    33.000 en la individual, y art. 4.2, párrafo segundo, para el prorrateo.
  # -- taxpayers_sharing_deduction: entero ≥ 1. Art. 4.2, párrafo segundo: número de declarantes
  #    entre los que se prorratea la deducción, tanto las cantidades satisfechas como el tope.

  # Art. 4.3 y 4.4, párrafo segundo: el límite de la base imponible total según la modalidad, con el
  # incremento del 20 % para familias numerosas generales o monoparentales y del 30 % para las
  # numerosas de categoría especial. El incremento recae sobre el límite de renta y no sobre el tope
  # por hijo (decisión 2) y la categoría especial prevalece sobre la general (decisión 3). Se
  # arrastra en `decimal` porque el resultado es un umbral que se compara, no un importe que se paga
  # (ADR 003 §3.a).
  definition income_limit equals
    (if filing_mode = Joint then 52800.0 else 33000.0)
    * (if large_family_special_category then 1.3
       else if large_family_general_or_single_parent_category then 1.2
       else 1.0)

  # Art. 4.3: «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación conjunta y de 33.000 euros en el caso de tributación individual». «No supere» es
  # `<=` (ADR 003 §1.1) y la comparación se hace en `decimal` sobre la suma de las dos bases para no
  # desplazar el umbral por el redondeo de `money` (ADR 003 §3.a); la base general negativa conserva
  # su signo, así que la suma se cumple igual y no se recorta (decisión 4).
  definition income_limit_met equals
    ((decimal of general_tax_base) + (decimal of savings_tax_base)) <= income_limit

  # Art. 4.1 y 4.4: el tope por hijo —220 euros, o 350 cuando concurre alguna circunstancia del
  # apartado 4— prorrateado por el número de declarantes del art. 4.2, párrafo segundo. Es un
  # `decimal` porque se compara con el gasto prorrateado antes de la conversión única a `money`
  # (ADR 003 §3.c.1). El divisor se blinda con `Integer.max` (ADR 003 §4.4 y decisión 11).
  definition cap_per_child equals
    (if enhanced_cap_circumstances_met then 350.0 else 220.0)
    / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.2, párrafo segundo: «la deducción se prorrateará por partes iguales en la declaración de
  # cada uno», que el Manual de la AEAT concreta en que se prorratean «tanto las cantidades
  # satisfechas como el límite máximo». Cada gasto se divide por el número de declarantes y el 100 %
  # del art. 4.1 se aplica después sobre el resultado, así que la multiplicación por uno no se
  # escribe (decisión 5).
  definition deductible_expenses equals
    map each expense among textbook_expenses to
      (decimal of expense) / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.1 y 4.4: el importe por hijo es el 100 % de su gasto prorrateado con el tope prorrateado
  # por hijo, aplicado hijo a hijo y no sobre la suma (ADR 004 §8 y decisión 1). El suelo en `0.0`
  # de cada sumando es la regla de las deducciones en cuota del ADR 003 §4.1: un gasto de entrada
  # negativo aporta cero y no resta de los demás hijos (decisión 10).
  definition deduction_per_child equals
    map each expense among deductible_expenses to
      Decimal.max of 0.0, (Decimal.min of expense, cap_per_child)

  # Art. 4.3: sin el límite de renta no hay derecho a la deducción. Es la regla base del importe y la
  # concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2 y decisión 9).
  label no_right_to_textbooks_deduction_art_4_3
  definition textbooks_deduction equals $0

  # Art. 4.1, 4.2 y 4.4: suma de los importes por hijo ya acotados y prorrateados. Cada sumando se
  # compone en `decimal` y se convierte a `money` una sola vez, y la salida es la suma de los
  # sumandos ya redondeados, porque el tope es por descendiente (ADR 004 §8 y `rounding_notes` del
  # ticket: 220,00 ÷ 3 = 73,33 por hijo y 219,99 en total); el total se acota también en `$0`
  # (decisión 10).
  label textbooks_deduction_art_4_1
  exception no_right_to_textbooks_deduction_art_4_3
  definition textbooks_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0, (Money.sum of (map each amount among deduction_per_child to ($1.00 * amount)))
```

## Artículo 4 bis. Deducción autonómica por gastos de aprendizaje extraescolar de idiomas extranjeros.


1\. Por el concepto de gastos en el aprendizaje extraescolar de idiomas extranjeros por los hijos que cursen los estudios a que se refiere el artículo 4 anterior, se deducirá el 15 % de los importes destinados a dicho aprendizaje, con el límite de 110 euros por hijo.

2\. A efectos de la aplicación de esta deducción, solo se podrán tener en cuenta los hijos que, a su vez, den derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006.

Si los hijos conviven con ambos padres y estos optan por la tributación individual, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

3\. En cualquier caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el caso de tributación individual, así como la justificación documental, mediante las facturas o los documentos equivalentes correspondientes, los cuales deben mantenerse a disposición de la administración tributaria.

- <small>Se modifican los apartados 1 y 3 por la disposición final 4.6 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

- <small>Se modifica el apartado 3 por la disposición final 2.4 del Decreto-ley 4/2022, de 30 de marzo de 2022. [Ref. BOE-A-2022-9389#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9389)</small>

- <small>Se añade por la disposición final 2.9 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

El apartado 1 da el 15 % del gasto con un tope de 110 euros por hijo; el apartado 2 limita los hijos
computables y ordena el prorrateo entre los padres que tributan individualmente; y el apartado 3
somete el derecho al mismo límite de base imponible total del art. 4.3, sin los incrementos por
familia numerosa del art. 4.4, que no lo mencionan.

```catala
scope BalearicIslandsForeignLanguageLearningDeduction:
  # Contrato de las entradas:
  # -- language_expenses: lista con un elemento por hijo, en `money`. Art. 4 bis.1: «los importes
  #    destinados a dicho aprendizaje» por los hijos que cursen los estudios del art. 4, con el
  #    gasto atribuido a este declarante y solo los hijos que dan derecho al mínimo por
  #    descendientes del art. 4 bis.2 (decisión 8).
  # -- general_tax_base y savings_tax_base: `money`. Art. 4 bis.3: la base imponible total es la
  #    suma de las dos bases; la general negativa conserva su signo (decisión 4).
  # -- filing_mode: `Fiscal_types.FilingMode`. Art. 4 bis.3: 52.800 euros en la conjunta y 33.000 en
  #    la individual, sin incrementos por familia numerosa.
  # -- taxpayers_sharing_deduction: entero ≥ 1. Art. 4 bis.2, párrafo segundo: número de declarantes
  #    entre los que se prorratea la deducción.

  # Art. 4 bis.3: «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación conjunta y de 33.000 euros en el caso de tributación individual». «No supere» es
  # `<=` (ADR 003 §1.1) y la comparación se hace en `decimal` (ADR 003 §3.a). El precepto no lleva
  # los incrementos del art. 4.4, que remiten solo a los límites «del apartado 3» del art. 4.
  definition income_limit_met equals
    ((decimal of general_tax_base) + (decimal of savings_tax_base))
    <= (if filing_mode = Joint then 52800.0 else 33000.0)

  # Art. 4 bis.1: «el límite de 110 euros por hijo», en la lectura global que congela la spec
  # (decisión 6): 110 euros por cada hijo computable, prorrateados por el número de declarantes del
  # art. 4 bis.2. Se arrastra en `decimal` hasta la conversión única final (ADR 003 §3.c.1) y el
  # divisor se blinda con `Integer.max` (ADR 003 §4.4 y decisión 11).
  definition aggregate_cap equals
    (110.0 * (decimal of (number of language_expenses)))
    / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4 bis.2, párrafo segundo: la suma de los importes destinados al aprendizaje, prorrateada por
  # partes iguales entre los declarantes (decisión 5).
  definition deductible_expenses equals
    (Decimal.sum of (map each expense among language_expenses to (decimal of expense)))
    / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4 bis.3: sin el límite de renta no hay derecho a la deducción. Regla base del importe y
  # excepción positiva, sin ningún `not` (AGENTS.md §1.2 y decisión 9).
  label no_right_to_foreign_language_learning_deduction_art_4_bis_3
  definition foreign_language_learning_deduction equals $0

  # Art. 4 bis.1: el 15 % de los importes destinados al aprendizaje, con el límite global de 110
  # euros por hijo computable. El porcentaje y el tope se comparan en `decimal` y la conversión a
  # `money` es única y final (ADR 003 §3.c.1 y §3.d.1): con dos hijos y gastos de 2.000,00 y 100,00
  # euros el resultado es `min(315,00; 220,00) = 220,00` y no los 125,00 de la lectura por hijo
  # (decisión 6). El suelo en `0.0` cubre el gasto de entrada negativo y el total se acota en `$0`
  # (ADR 003 §4.1 y decisión 10).
  label foreign_language_learning_deduction_art_4_bis_1
  exception no_right_to_foreign_language_learning_deduction_art_4_bis_3
  definition foreign_language_learning_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.max of 0.0,
        (Decimal.min of (deductible_expenses * 15%), aggregate_cap)))
```

## Artículo 4 ter. Deducción autonómica para cursar estudios de educación superior fuera de la isla de residencia habitual.


1\. Se establece una deducción de 1.800 euros por cada descendente que dependa económicamente del contribuyente y curse, fuera de la isla del archipiélago balear en que se encuentre la residencia habitual del contribuyente, estudios universitarios, enseñanzas artísticas superiores, formación profesional de grado superior, enseñanzas profesionales de artes plásticas y diseño de grado superior, enseñanzas deportivas de grado superior o cualquier otro estudio que, de acuerdo con la legislación orgánica estatal en materia de educación, se considere educación superior, con el límite del 50 % de la cuota íntegra autonómica. La deducción se aplica a la declaración del ejercicio en el que se empieza el curso académico.

2\. A efectos de aplicar esta deducción, solo se podrán tener en cuenta los descendientes que, a su vez, dan derecho al mínimo por descendientes que regula el artículo 58 de la Ley 35/2006.

Si los descendientes conviven con dos o más ascendientes y estos tributan de manera individual, la deducción se prorrateará por partes iguales en la declaración de cada uno.

3\. Esta deducción no será aplicable en los siguientes casos:

a) Cuando los estudios no completen un curso académico o un mínimo de treinta créditos.

b) Cuando la base imponible total del contribuyente sea superior a 33.000 euros en el caso de tributación individual o a 52.800 en el caso de tributación conjunta.

c) Cuando el descendiente que genera el derecho a la deducción obtenga durante el ejercicio rentas superiores a 8.000 euros.

- <small>Se modifica por el art. 5 de la Ley 11/2023, de 23 de noviembre. [Ref. BOE-A-2023-24913](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-24913)</small>

- <small>Se modifica por la disposición final 4.7 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

- <small>Se modifica la letra b) del apartado 3 por la disposición final 2.5 del Decreto-ley 4/2022, de 30 de marzo de 2022. [Ref. BOE-A-2022-9389#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9389)</small>

- <small>Se modifica el apartado 3 por la disposición final 2.1 de la Ley 14/2018, de 28 de diciembre. [Ref. BOE-A-2019-996](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-996)</small>

- <small>Se añade por la disposición final 2.3 de la Ley 13/2017, de 29 de diciembre. [Ref. BOE-A-2018-929](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-929)</small>

El apartado 1 fija la cuantía de 1.800 euros por descendiente y el tope del 50 % de la cuota íntegra
autonómica y precisa que la deducción se aplica en el ejercicio en que empieza el curso; el apartado 2
limita los descendientes computables a los que generan el mínimo estatal y ordena el prorrateo entre
los ascendientes que tributan individualmente; y el apartado 3 excluye los estudios que no completan
curso o 30 créditos, las bases imponibles por encima de 33.000 / 52.800 euros y los descendientes con
rentas superiores a 8.000 euros.

```catala
scope BalearicIslandsHigherEducationAwayFromIslandDeduction:
  # Contrato de las entradas:
  # -- qualifying_descendants_count: entero ≥ 0. Art. 4 ter.1 y 2: descendientes que dependen
  #    económicamente del contribuyente, cursan fuera de la isla de residencia habitual alguno de
  #    los estudios superiores enumerados y dan derecho al mínimo por descendientes del art. 58
  #    LIRPF. Llegan ya depurados por el llamador, que ha comprobado los hechos del art. 4 ter.3.a)
  #    —curso académico completo o 30 créditos como mínimo— y c) —rentas del descendiente no
  #    superiores a 8.000 euros— (decisión 8).
  # -- general_tax_base y savings_tax_base: `money`. Art. 4 ter.3.b): la base imponible total del
  #    contribuyente es la suma de las dos bases; la general negativa conserva su signo.
  # -- filing_mode: `Fiscal_types.FilingMode`. Art. 4 ter.3.b): 33.000 euros en la individual y
  #    52.800 en la conjunta.
  # -- regional_gross_tax: `money`. Art. 4 ter.1: la «cuota íntegra autonómica» sobre la que se mide
  #    el límite del 50 % (casilla [0546] del Manual de la AEAT). En la tanda paralela entra como
  #    dato del llamador porque la publica `BalearicIslandsGrossTax` (W2-IB-01).
  # -- taxpayers_sharing_deduction: entero ≥ 1. Art. 4 ter.2: número de ascendientes con derecho al
  #    mínimo que tributan individualmente, entre los que se prorratea la deducción.

  # Art. 4 ter.3.b): «la base imponible total del contribuyente sea superior a 33.000 euros en el
  # caso de tributación individual o a 52.800 en el caso de tributación conjunta» es el supuesto de
  # no aplicación, así que el derecho exige la negación del «superior a»: `<=` sobre la suma de las
  # dos bases (ADR 003 §1.1), comparada en `decimal` (ADR 003 §3.a). Este límite no lleva los
  # incrementos del art. 4.4, que solo alcanzan a los del apartado 3 del art. 4.
  definition income_limit_met equals
    ((decimal of general_tax_base) + (decimal of savings_tax_base))
    <= (if filing_mode = Joint then 52800.0 else 33000.0)

  # Art. 4 ter.1 y 2: 1.800 euros por descendiente, prorrateados por partes iguales entre los
  # ascendientes del apartado 2. Se arrastra en `decimal` hasta la conversión única de la salida
  # (ADR 003 §3.c.1): el tope del 50 % se compara después, en la misma escala. El divisor se blinda
  # con `Integer.max` y el número de descendientes se acota en 0 para que un contador fuera de
  # dominio no reste (ADR 003 §4.4, decisiones 10 y 11).
  definition deduction_before_cap equals
    (1800.0 * (decimal of (Integer.max of (qualifying_descendants_count, 0))))
    / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4 ter.1: «con el límite del 50 % de la cuota íntegra autonómica». El tope se mide sobre la
  # cuota de la propia declaración, que ya es la del contribuyente que deduce, así que no se
  # prorratea (decisión 7); se calcula en `decimal` para no redondear dos veces (ADR 003 §3.a).
  definition gross_tax_cap equals 50% * (decimal of regional_gross_tax)

  # Art. 4 ter.3.b): sin el límite de renta la deducción no es aplicable. Regla base del importe y
  # excepción positiva, sin ningún `not` (AGENTS.md §1.2 y decisión 9).
  label no_right_to_higher_education_away_from_island_deduction_art_4_ter_3_b
  definition higher_education_away_from_island_deduction equals $0

  # Art. 4 ter.1: la deducción por descendiente acotada en el 50 % de la cuota íntegra autonómica,
  # con una sola conversión a `money` al final (ADR 003 §3.c.1 y §3.d.1) y suelo en `$0` para la
  # cuota íntegra negativa, que dejaría el tope por debajo de cero (ADR 003 §4.1 y decisión 10).
  label higher_education_away_from_island_deduction_art_4_ter_1
  exception no_right_to_higher_education_away_from_island_deduction_art_4_ter_3_b
  definition higher_education_away_from_island_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.max of 0.0,
        (Decimal.min of deduction_before_cap, gross_tax_cap)))
```
