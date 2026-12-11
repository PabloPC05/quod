> Module Asturias_family_deductions
> Using Fiscal_types

# Decreto Legislativo 2/2014, de 22 de octubre (Asturias) — Artículos 11 y 12: deducción para
# familias numerosas y deducción para familias monoparentales

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md`
(`BOE-A-2015-945`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, fijado en
`sources/MANIFEST.json`): texto refundido de las disposiciones legales del Principado de Asturias en
materia de tributos cedidos por el Estado. Se copian los párrafos de los artículos 11 y 12.

Se omiten las tres notas `<small>` de consolidación que acompañan a los dos artículos en la fuente: son
comentarios del editor y no texto articulado, y su forma de cita Markdown (`> <small>…`) choca con la
directiva `>` con que Catala marca el módulo y sus dependencias, igual que en `Aragon_adoption…`,
`Andalucia_family_deductions` y el resto de módulos autonómicos. La omisión no afecta a ninguna regla:
las citas de las modificaciones (Ley 4/2023 y Ley 10/2022) se recogen en las notas de este módulo.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-09`, huella
`1e26924c987da5d1eff9b69af10592fdbbfde99aad607c5f3691119547977bac`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration enumeration AsturiasLargeFamilyCategory:
  -- General
  -- Special

declaration scope AsturiasLargeFamilyDeduction:
  # Art. 11.1: 1.000 euros para las familias numerosas de categoría general y 2.000 euros
  # para las de categoría especial, con el título expedido por la autoridad competente en
  # materia de servicios sociales a la fecha de devengo. Art. 11.1, párrafo segundo:
  # se equiparan a la categoría general las unidades formadas por uno o dos ascendientes con
  # dos hijos, sean o no comunes, y en ese supuesto solo tiene derecho el contribuyente cuya
  # base imponible no resulte superior a 35.000 euros en individual ni a 45.000 en conjunta.
  # Art. 11.3: prorrateo por partes iguales entre los contribuyentes con derecho que
  # tributen individualmente. El Manual práctico de Renta 2025 precisa que el número de
  # personas con derecho se determina sin tener en cuenta si sus bases imponibles alcanzan
  # o no el límite: el divisor es el número de contribuyentes con derecho, no el de los que
  # pueden aplicarla.
  input large_family_category content AsturiasLargeFamilyCategory
  input two_children_household_without_title content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_required content boolean
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output large_family_deduction content money

declaration scope AsturiasSingleParentFamilyDeduction:
  # Art. 12.1: 500 euros para el contribuyente que tenga a su cargo descendientes y no
  # conviva con cualquier otra persona ajena a ellos, salvo ascendientes que generen el
  # mínimo por ascendientes del art. 59 LIRPF. Art. 12.5: solo tiene derecho el contribuyente
  # cuya base imponible no resulte superior a 45.000 euros, y tampoco quien sume renta del
  # período y anualidades por alimentos exentas por encima de esa cifra. Art. 12.6: no se
  # aplica en custodia compartida. Art. 12.7: se entiende que hay convivencia cuando se ha
  # producido durante al menos 183 días al año.
  input shared_custody content boolean
  input cohabitation_days_with_descendants content integer
  input general_tax_base content money
  input savings_tax_base content money
  input exempt_food_annuities content money
  internal income_limit_met content boolean
  output single_parent_family_deduction content money
```

## Contrato de las entradas

`AsturiasLargeFamilyDeduction`:

- `-- large_family_category: General | Special`. Categoría del título de familia numerosa vigente a
  la fecha de devengo, calificada con arreglo a la Ley 40/2003, de 18 de noviembre, a la que remite
  el art. 11.2 (hecho del llamador, ADR 003 §4.2 y ADR 007 §8). Si la unidad accede a la deducción
  por la equiparación del párrafo segundo del art. 11.1, la categoría es `General`.
- `-- two_children_household_without_title: true` cuando la unidad obtiene el derecho **por la
  equiparación** del art. 11.1, párrafo segundo —constituida a la fecha de devengo por uno o dos
  ascendientes con dos hijos, sean o no comunes, y sin el título del párrafo primero—; `false`
  cuando lo obtiene por el título del párrafo primero. Es un hecho positivo del llamador y no una
  condición negativa del modelo (AGENTS.md §1.2; ADR 007 §8, razón 3).
- `-- general_tax_base`, `-- savings_tax_base`: bases imponibles general y del ahorro del cierre de
  la Oleada 1 (`Tax_bases_integration`), con el signo que tengan (arts. 48.a y 50.3 LIRPF).
- `-- filing_mode: Individual | Joint`: modalidad de tributación resuelta por `Joint_filing`.
- `-- taxpayers_sharing_deduction`: número de contribuyentes con derecho a la deducción (precondición
  entero ≥ 1); el art. 11.3 lo usa como divisor cuando se declara individualmente.

`AsturiasSingleParentFamilyDeduction`:

- `-- shared_custody: true` en los supuestos de custodia compartida del art. 12.6.
- `-- cohabitation_days_with_descendants`: días de convivencia con los descendientes en el ejercicio,
  contados por el llamador según el art. 12.7; en los casos de separación, divorcio o viudedad del
  año solo computan los días posteriores a esa situación.
- `-- general_tax_base`, `-- savings_tax_base`: las mismas dos bases de la Oleada 1.
- `-- exempt_food_annuities`: anualidades por alimentos exentas del art. 7.k LIRPF, que el art. 12.5
  suma a la renta del período para el segundo de sus umbrales de 45.000 euros.

Son precondiciones del llamador, no entradas del *scope* congelado: que el contribuyente «tenga a su
cargo descendientes» y que «no conviva con cualquier otra persona ajena a los citados descendientes»
(art. 12.1), salvo los ascendientes que generen el mínimo del art. 59 LIRPF; y los requisitos de
renta de los descendientes de los apartados 2 y 4 (8.000 euros anuales, excluidas las exentas). El
llamador solo invoca el *scope* cuando se cumplen, igual que acredita la convivencia del art. 11.3.

## Decisiones de modelado

1. **El límite de base imponible del art. 11 alcanza solo al supuesto de la equiparación (ADR 007
   §8).** «En este supuesto» sigue a la frase que crea la equiparación, de modo que los 35.000 euros
   en individual y los 45.000 en conjunta se exigen únicamente a la unidad que accede a la deducción
   por el párrafo segundo; la que ostenta el título del párrafo primero no tiene límite, tenga los
   hijos que tenga. El módulo lo resuelve con `income_limit_required` —la propia entrada
   `two_children_household_without_title`— y la condición positiva `income_limit_required and
   income_limit_met`, sin condición negativa en el llamador.

2. **Los dos umbrales son `<=` y la base imponible es la suma de las dos bases (arts. 11.1, párrafo
   segundo, y 12.5).** «No resulte superior» es `<=` en la tabla del ADR 003 §1.1: 35.000,00 euros
   exactos en individual, 45.000,00 en conjunta y 45.000,00 en el art. 12.5 dan derecho, y un céntimo
   más lo quita. La base se suma con el signo que traigan sus componentes (ADR 003 §4.1): una base
   negativa no se recorta para comparar.

3. **El art. 12.5 tiene dos umbrales de 45.000 euros y se cumplen los dos.** El primero mide la base
   imponible; el segundo, «la suma de renta del período y anualidades por alimentos exentas», que es
   la renta antes de la exención del art. 7.k. El cierre de la Oleada 1 entrega las dos bases
   imponibles, así que ese segundo importe se compone como base general más base del ahorro más las
   anualidades exentas. La diferencia con la «renta del período» en sentido estricto son las
   reducciones de la base (arts. 48 y 50 LIRPF), que no llegan al *scope*; queda anotado en el cierre
   del ticket.

4. **Las condiciones del art. 12.1, 12.2, 12.3 y 12.4 son hechos del llamador.** La spec congelada no
   recibe ni la existencia de descendientes a cargo, ni la ausencia de terceros convivientes, ni las
   rentas de los descendientes: son calificaciones jurídicas que no están en `sources/` y el módulo no
   las reconstruye (ADR 003 §4.2). Lo mismo vale para la categoría del título de familia numerosa, que
   la decide la Ley 40/2003 (art. 11.2, ADR 007 §8).

5. **La custodia compartida se excluye con la negación de su propio supuesto (art. 12.6).** El
   apartado 6 no crea una regla que compita con la del apartado 1: excluye del supuesto de hecho, y se
   escribe como `not (shared_custody)` dentro de la condición positiva que concede la deducción
   (`andalucia_disability_deductions` hace lo mismo con la exclusión del art. 15.3 de la Ley 5/2021).
   No hay ningún `Conflict` que silenciar (AGENTS.md §1.2).

6. **Los 183 días del art. 12.7 son `>= 183`.** «Al menos 183 días al año» es «igual o superior a», la
   fila `>=` de la tabla del ADR 003 §1.1: 183 días de convivencia dan derecho y 182 no (la misma
   frontera que el ADR 003 §1 fija para «al menos la mitad del período impositivo»).

7. **Las cuantías son importes legales en `money`:** 1.000 euros del art. 11.1 a), 2.000 del art. 11.1
   b) y 500 del art. 12.1. No son umbrales, son sumandos, y se aplican tal cual; la unidad equiparada
   del párrafo segundo percibe la cuantía de la categoría general, porque la equiparación es «a familia
   numerosa de categoría general».

8. **Prorrateo por partes iguales con el número de contribuyentes con derecho (art. 11.3).** El divisor
   es `taxpayers_sharing_deduction`, acotado con `Integer.max of (…, 1)` para que un valor fuera de
   contrato no divida por cero (ADR 003 §4.4), y la parte se compone en `decimal` (`sharing_share`),
   de modo que el único producto sobre `money` redondea una sola vez al céntimo (ADR 003 §3.c.1 y
   §3.d.1): 1.000 euros entre tres contribuyentes son 333,33 y no 333,34. El Manual práctico de Renta
   2025 precisa que el número de personas con derecho se determina sin mirar si sus bases alcanzan el
   límite, que es lo que hace la spec congelada. El art. 12 no tiene prorrateo: la familia monoparental
   la integra un solo contribuyente.

9. **Sin derecho, importe cero: regla base y excepciones encadenadas.** Las dos deducciones se modelan
   con una regla base de importe cero y las concesiones como excepciones de la anterior bajo condiciones
   positivas, de modo que ni el límite de base imponible ni la falta de convivencia se expresan con un
   `not` que silencie un `Conflict` (AGENTS.md §1.2) y la deducción en cuota nunca resulta negativa
   (`Money.max of $0, …`, ADR 003 §4.1).

## Artículo 11. Deducción para familias numerosas.

###### Artículo 11. Deducción para familias numerosas.

1\. Los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales, tendrán derecho a una deducción de:

a) 1000 euros para familias numerosas de categoría general.

b) 2000 euros para familias numerosas de categoría especial.

Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos, sean o no comunes. En este supuesto solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación conjunta.

2\. Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

3\. La deducción únicamente resultará aplicable en los supuestos de convivencia del contribuyente con el resto de la unidad familiar. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y éstos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma. Las anteriores circunstancias se entenderán referidas a la fecha de devengo del impuesto.


El apartado 1 concede 1.000 euros a la familia numerosa de categoría general y 2.000 a la de categoría
especial, con el título vigente a la fecha de devengo; su párrafo segundo equipara a la categoría
general la unidad de uno o dos ascendientes con dos hijos y somete solo ese supuesto a los límites de
35.000 y 45.000 euros de base imponible. El apartado 2 remite a la Ley 40/2003 para el concepto y la
categoría, y el apartado 3 exige la convivencia con el resto de la unidad familiar y reparte la
deducción por partes iguales cuando varios contribuyentes con derecho declaran individualmente.

```catala
scope AsturiasLargeFamilyDeduction:
  # Art. 11.1, párrafo segundo: «En este supuesto solo tendrá derecho a esta deducción el
  # contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni
  # a 45 000 euros en tributación conjunta». «En este supuesto» es el de la equiparación que abre el
  # párrafo, así que el límite solo obliga a la unidad que accede a la deducción por equiparación y no
  # a la que ostenta el título del párrafo primero (ADR 007 §8). El hecho llega positivo del llamador:
  # `two_children_household_without_title` es esa vía de acceso, no la negación de otra.
  definition income_limit_required equals
    two_children_household_without_title

  # Art. 11.1, párrafo segundo: «no resulte superior a 35 000 euros en tributación individual ni a
  # 45 000 euros en tributación conjunta». «No resulte superior» es `<=` (ADR 003 §1.1): 35.000,00
  # euros exactos en individual y 45.000,00 en conjunta dan derecho, y un céntimo más lo quita. La
  # base imponible es la suma de las bases general y del ahorro, con el signo que traigan (ADR 003
  # §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 11.3: «la deducción se prorrateará por partes iguales» entre los contribuyentes con derecho.
  # La parte se compone en `decimal` para no redondear dos veces (ADR 003 §3.c.1); el divisor es el
  # número de contribuyentes con derecho, sin mirar si alcanzan el límite (Manual práctico de Renta
  # 2025), y se acota con `Integer.max` para que un valor fuera de contrato no divida por cero
  # (ADR 003 §4.4). Con el divisor en 1 o más, la parte queda en (0, 1]. El prorrateo solo opera
  # cuando los contribuyentes con derecho «realicen declaración individual del impuesto»: en
  # tributación conjunta la declaración es una sola y la deducción no se divide.
  definition sharing_share equals
    if filing_mode = Individual
    then 1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
    else 1.0

  # Arts. 11.1 y 11.3: sin título de familia numerosa, sin el supuesto de equiparación o con la base
  # imponible por encima del límite del párrafo segundo, no hay derecho a la deducción.
  label no_large_family_deduction
  definition large_family_deduction equals $0

  # Art. 11.1, párrafo segundo: la unidad de uno o dos ascendientes con dos hijos que no ostenta el
  # título accede a la deducción por la equiparación, en la cuantía de la categoría general (1.000
  # euros), y solo si su base imponible no supera el límite. El producto sobre `money` redondea una
  # sola vez al céntimo (ADR 003 §3.c.1) y el importe nunca es negativo (ADR 003 §4.1).
  label large_family_deduction_equivalent_household_art_11_1
  exception no_large_family_deduction
  definition large_family_deduction
  under condition income_limit_required and income_limit_met
  consequence equals
    Money.max of $0, ($1,000.00 * sharing_share)

  # Art. 11.1, párrafo primero: la unidad que ostenta el título tiene derecho por esa vía y sin límite
  # de base imponible, con la cuantía de su categoría —1.000 euros la general y 2.000 la especial
  # (letras a y b)—, repartida por partes iguales (art. 11.3). La condición es la negación de la vía de
  # acceso del párrafo segundo: las dos ramas son supuestos distintos del mismo apartado y no una
  # regla que silencie a la otra, así que no hay `Conflict` que ocultar (AGENTS.md §1.2).
  label large_family_deduction_titled_art_11_1
  exception large_family_deduction_equivalent_household_art_11_1
  definition large_family_deduction
  under condition not (income_limit_required)
  consequence equals
    if large_family_category = General
    then Money.max of $0, ($1,000.00 * sharing_share)
    else Money.max of $0, ($2,000.00 * sharing_share)
```

## Artículo 12. Deducción para familias monoparentales.

###### Artículo 12. Deducción para familias monoparentales.

1\. Podrá aplicar una deducción de 500 euros todo contribuyente que tenga a su cargo descendientes, siempre que no conviva con cualquier otra persona ajena a los citados descendientes, salvo que se trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes establecido en el artículo 59 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

2\. Se considerarán descendientes a los efectos de la presente deducción:

a) Los hijos menores de edad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

b) Los hijos mayores de edad con discapacidad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) Los descendientes a que se refieren las letras a) y b) anteriores que, sin convivir con el contribuyente, dependan económicamente de él y estén internados en centros especializados.

3\. Se asimilarán a descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación civil aplicable.

4\. En caso de convivencia con descendientes que no generen derecho a deducción, no se perderá el derecho a la misma siempre y cuando las rentas anuales de aquél, excluidas las exentas, no sean superiores a 8.000 euros.

5\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 45.000 euros. No tendrán derecho a deducir cantidad alguna por esta vía los contribuyentes cuya suma de renta del período y anualidades por alimentos exentas excedan de 45.000 euros.

6\. La presente deducción no resultará aplicable a los supuestos de custodia compartida.

7\. Cuando a lo largo del ejercicio se lleve a cabo una alteración de la situación familiar por cualquier causa, a efectos de aplicación de la deducción, se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos 183 días al año.


El apartado 1 concede 500 euros al contribuyente que tiene descendientes a su cargo y no convive con
terceros ajenos a ellos, salvo ascendientes que generen el mínimo del art. 59 LIRPF; los apartados 2 a
4 delimitan quiénes son descendientes y con qué rentas; el apartado 5 fija dos umbrales de 45.000
euros —la base imponible y la suma de renta del período con las anualidades por alimentos exentas—; el
apartado 6 excluye la custodia compartida; y el apartado 7 entiende que hay convivencia cuando se ha
producido durante al menos 183 días al año.

```catala
scope AsturiasSingleParentFamilyDeduction:
  # Art. 12.5: dos umbrales de 45.000 euros y se cumplen los dos. El primero mide «la base imponible»,
  # que es la suma de las bases general y del ahorro; el segundo, «la suma de renta del período y
  # anualidades por alimentos exentas», que el cierre de la Oleada 1 entrega como esas mismas bases más
  # las anualidades del art. 7.k LIRPF. «No resulte superior» y «excedan de» son `<=` en su forma
  # negativa (ADR 003 §1.1): 45.000,00 euros exactos dan derecho y 45.000,01 lo quitan en los dos. Las
  # bases se suman con el signo que traigan (ADR 003 §4.1).
  definition income_limit_met equals
    ((general_tax_base + savings_tax_base) <= $45,000.00)
    and ((general_tax_base + savings_tax_base + exempt_food_annuities) <= $45,000.00)

  # Arts. 12.5 a 12.7: el contribuyente sin derecho a la deducción —por superar alguno de los dos
  # umbrales del apartado 5, por custodia compartida o por no alcanzar los 183 días de convivencia del
  # apartado 7— no deduce cantidad alguna por esta vía.
  label no_single_parent_family_deduction
  definition single_parent_family_deduction equals $0

  # Arts. 12.1 y 12.5 a 12.7: «una deducción de 500 euros» para el contribuyente con descendientes a su
  # cargo que convive con ellos —«al menos 183 días al año» es `>= 183` (ADR 003 §1.1)—, con la base
  # imponible dentro de los dos umbrales del apartado 5 y fuera del supuesto de custodia compartida del
  # apartado 6, que se escribe como la negación de su propio supuesto y no silencia ninguna otra regla
  # (AGENTS.md §1.2). Es una cuantía legal en `money`, sin prorrateo: la familia monoparental la integra
  # un solo contribuyente.
  label single_parent_family_deduction_art_12_1
  exception no_single_parent_family_deduction
  definition single_parent_family_deduction
  under condition income_limit_met
    and not (shared_custody)
    and cohabitation_days_with_descendants >= 183
  consequence equals
    Money.max of $0, $500.00
```
