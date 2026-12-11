> Module Asturias_school_materials_deduction
> Using Fiscal_types

# W2-AS-11 — Libros de texto y material escolar: tramos por base imponible y tope de familia numerosa (art. 14 ter)

Deducción de la cuota íntegra autonómica asturiana por los libros de texto y el material escolar de
los descendientes en Educación Primaria y Educación Secundaria Obligatoria. El artículo tiene cuatro
apartados: el primero fija el límite por descendiente en una tabla de tres tramos por modalidad de
declaración más un tope propio para la familia numerosa; el segundo retira la deducción por encima de
26 000 euros de base imponible en tributación individual y 37 000 en conjunta; el tercero atribuye la
deducción al ascendiente que satisfizo las cantidades y prorratea su importe por partes iguales; y el
cuarto la minora, por cada descendiente, en las becas y ayudas que cubran esos gastos.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`,
SHA-256 `7caf36926a2d1d13cb06ac72640a33dfc854814d48353e7c7771113c9daff1fe`, líneas 459 a 491). Se
copian también, íntegras, las tres notas de consolidación que cierran el artículo —la que lo
modifica, la que reformó el apartado 2 y la que lo añadió—, porque están dentro del bloque fijado y
no forman parte del texto articulado: no se usan en el cálculo. El BOE las publica como citas en
bloque (`> <small>…`) y aquí llevan un marcador de lista (`- <small>…`), que es la misma cita bajo
otra decoración Markdown y la forma que usa el resto del repositorio
(`src/lirpf/2026/state_deductions.catala_en.md`): el analizador de Catala no admite la cita en
bloque y el texto de la nota no se altera.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-11`, huella
`b9a88af33cfb718d7ce18062dfc3e141ade8a65819ccb448717944033cce9760`) y se reproduce aquí sin cambios:

```catala-metadata
declaration structure AsturiasSchoolExpense:
  data deductible_expense content money
  data scholarships_for_same_expense content money

declaration scope AsturiasSchoolMaterialsDeduction:
  # Art. 14 ter.1: el 100 por ciento de los importes destinados a la adquisición de libros
  # de texto y material escolar de Educación Primaria y Educación Secundaria Obligatoria,
  # con el límite por descendiente del cuadro de las letras a) y b) según la suma de la base
  # imponible general y de la base imponible del ahorro —50, 37,50 y 25 euros en individual
  # y 100, 75 y 50 en conjunta— y el de la letra c) para los miembros de familia numerosa:
  # 150 euros en conjunta y 75 en individual. El Manual práctico de Renta 2025 precisa que
  # los dos importes de la letra c) están referidos a cada uno de los hijos que originen el
  # derecho y que los límites se aplican individualmente, sin poder aplicarse de forma
  # global al conjunto de descendientes. Art. 14 ter.2: base imponible no superior a 26.000
  # euros en individual ni a 37.000 en conjunta. Art. 14 ter.3: el importe de la deducción
  # —no así el límite máximo— se prorratea por partes iguales. Art. 14 ter.4: la deducción
  # se minora, por cada descendiente, en las becas y ayudas que cubran esos gastos; el
  # Manual precisa que la minoración va, también por cada hijo, sobre la deducción ya
  # limitada.
  input school_expenses content list of AsturiasSchoolExpense
  input large_family_title content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal maximum_per_descendant content decimal
  internal sharing_share content decimal
  internal amount_per_descendant content list of decimal
  output school_materials_deduction content money
```

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La deducción es el 100 % del gasto; no hay porcentaje corrector (art. 14 ter.1).** El
   precepto manda deducir «los importes destinados a la adquisición de libros de texto» y «las
   cantidades destinadas a la adquisición de material escolar», sin tipo aplicable. El módulo, por
   tanto, no reconstruye el gasto: `deductible_expense` llega ya calificado por el llamador y
   acotado por el límite de la tabla.

2. **Un elemento por descendiente, y el límite se aplica a cada uno por separado (art. 14 ter.1 y
   .4).** Los tramos se publican «por descendiente» y la minoración del apartado 4 es «por cada
   descendiente»; el Manual práctico de Renta 2025 añade que los límites «se aplican
   individualmente, sin poder aplicarse de forma global al conjunto de descendientes». Con un gasto
   agregado no se podría acotar cada descendiente por su cuenta: dos descendientes con 1 000,00 y
   20,00 euros de gasto dan 100,00 + 20,00 = 120,00 euros, mientras que el agregado acotaría en
   100,00.

3. **Los tramos se cierran al céntimo y la modalidad elige la tabla (art. 14 ter.1.a) y b)).** El
   texto publica el límite inferior y el superior de cada tramo («Hasta 12 000,00 euros», «Entre
   12 000,01 y 20 000,00 euros»), así que el importe exacto del límite pertenece al tramo que lo
   nombra y el céntimo siguiente al siguiente: `<=` sobre `money`, sin ambigüedad de frontera
   (ADR 003 §1.1 y §3.b). La letra a) es la tabla de las declaraciones conjuntas
   (12 000/20 000/37 000) y la letra b) la de las individuales (6 500/10 000/26 000): son cifras
   distintas y no se extrapola el par de una a otra.

4. **La familia numerosa lleva un tope fijo y no recorre la tabla (art. 14 ter.1.c)).** Con el
   título, el importe máximo es de 150 euros por descendiente en conjunta y 75 en individual, sin
   depender de la suma de las bases. El Manual precisa que esos dos importes están referidos a cada
   uno de los hijos que originan el derecho, que es la misma regla «por descendiente» de las letras
   a) y b).

5. **El apartado 2 retira la deducción y no solo el último tramo (art. 14 ter.2).** «Solo tendrá
   derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26 000 euros
   en tributación individual, ni a 37 000 euros en tributación conjunta»: por encima de esos
   importes no hay deducción alguna, tampoco el tramo inferior de la tabla. La base que se mide es
   la suma de la base imponible general y de la del ahorro, la misma magnitud que fija el tramo
   —son las casillas [0435] y [0460] de la declaración que cita el Manual—, y la condición es
   `<=` porque el precepto dice «no resulte superior» (ADR 003 §1.1).

6. **Primero el límite del apartado 1 y después la beca del apartado 4.** «La deducción
   establecida en el presente artículo deberá minorarse, por cada descendiente, en la cantidad
   correspondiente a las becas y ayudas percibidas»: la minoración opera sobre la deducción ya
   acotada por el límite, no sobre el gasto, y lo hace descendiente a descendiente. El Manual
   práctico de Renta 2025 lo confirma («sobre la deducción ya limitada»). Con un gasto de
   1 000,00 euros, un límite de 100,00 y una beca de 40,00 la deducción es 60,00, no 960,00
   acotados después. La minoración entra antes del reparto del apartado 3, de modo que lo que se
   prorratea es la deducción ya neta; el caso `Beca_Tambien_Se_Prorratea` fija esa lectura.

7. **El apartado 3 prorratea el importe de la deducción, no el límite (art. 14 ter.3).** «El
   importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de
   ellos»: el límite por descendiente se aplica entero a cada uno y el reparto va después, sobre el
   importe resultante. Por eso el reparto lo hace el propio módulo —con `taxpayers_sharing_deduction`
   y `sharing_share`— y `deductible_expense` llega como el gasto del descendiente antes de repartir:
   si el llamador lo entregara ya atribuido, el prorrateo se aplicaría dos veces. El número de
   contribuyentes se acota a 1 antes de dividir, de modo que el cero nunca llega al denominador
   (`Integer.max of (n, 1)`, ADR 003 §4.4), y la fracción se acota en `[0, 1]` (ADR 003 §3.e.2).

8. **Un solo redondeo (ADR 003 §3.d.1 y AGENTS.md §5.4).** La cadena completa —límite por
   descendiente, minoración de la beca, suma de los descendientes y prorrateo— se arrastra en
   `decimal`, y se convierte a `money` una sola vez, con `$1.00 * (…)`, al cerrar la salida. Ningún
   importe intermedio es un importe legal: los límites son literales en céntimos y la beca es un
   dato del llamador, así que no hay ningún `money` intermedio que redondear.

9. **Suelo en `$0` por sumando y en el total (ADR 003 §4.1).** Cada descendiente aporta `0,00` si
   su gasto es negativo o si la beca agota su deducción, y el total vuelve a acotarse: una deducción
   en cuota es una minoración y nunca resta, de modo que un importe de entrada negativo no rebaja la
   deducción de los demás descendientes ni deja la salida por debajo de cero.

10. **Regla base de importe cero y excepción positiva (AGENTS.md §1.2).** La deducción se modela con
    una regla base de importe cero —el supuesto en que la base supera el límite del apartado 2— y la
    concesión como excepción de la anterior bajo la condición positiva `income_limit_met`. No
    aparece ningún `not` en `under condition`.

## Artículo 14 ter. Deducción por adquisición de libros de texto y material escolar.

###### Artículo 14 ter. Deducción por adquisición de libros de texto y material escolar.

1\. Los contribuyentes podrán deducirse los importes destinados a la adquisición de libros de texto para sus descendientes, que hayan sido editados para Educación Primaria y Educación Secundaria Obligatoria, así como las cantidades destinadas a la adquisición de material escolar para dichos niveles educativos con los siguientes límites:

a) En las declaraciones conjuntas, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

– Hasta 12 000,00 euros: 100 euros por descendiente.

– Entre 12 000,01 y 20 000,00 euros: 75 euros por descendiente.

– Entre 20 000,01 y 37 000,00 euros: 50 euros por descendiente.

b) En las declaraciones individuales, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

– Hasta 6 500,00 euros: 50 euros por descendiente.

– Entre 6 500,01 y 10 000,00: euros 37,50 euros por descendiente.

– Entre 10 000,01 y 26 000,00 euros: 25 euros por descendiente.

c) En el supuesto de contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales, el importe máximo de la deducción será de 150 euros en el supuesto de declaración conjunta y 75 euros cuando se opte por presentar declaración individual.

2\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26 000 euros en tributación individual, ni a 37 000 euros en tributación conjunta.

3\. La deducción corresponderá al ascendiente que haya satisfecho las cantidades destinadas a la adquisición de los libros de texto y del material escolar. Cuando exista más de un contribuyente con derecho a la aplicación del beneficio fiscal, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

4\. La deducción establecida en el presente artículo deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas percibidas en el período impositivo procedentes del Principado de Asturias o de cualquier otra Administración Pública que cubra la totalidad o parte de los gastos por adquisición de los libros de texto y material escolar.

- <small>Se modifica por el art. 39.7 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

- <small>Se modifica el apartado 2 por el art. 38.10 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

- <small>Se añade por el art. 13.3 de la Ley 11/2014, de 29 de diciembre. [Ref. BOE-A-2015-1764](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1764).</small>

## Implementación

```catala
scope AsturiasSchoolMaterialsDeduction:
  # Art. 14 ter.2: «Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no
  # resulte superior a 26 000 euros en tributación individual, ni a 37 000 euros en tributación
  # conjunta». «No resulte superior» es `<=` (ADR 003 §1.1): el importe exacto conserva el derecho y
  # el céntimo siguiente lo retira. La base que se mide es la suma de la base imponible general y de
  # la base imponible del ahorro —la misma magnitud que fija el tramo de la tabla y las casillas
  # [0435] y [0460] del Manual—, y se compara en `money` contra `money`, que es exacto (ADR 003
  # §3.b). Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF,
  # ADR 003 §4.1): la suma se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual then
      (general_tax_base + savings_tax_base) <= $26,000.00
    else
      (general_tax_base + savings_tax_base) <= $37,000.00

  # Art. 14 ter.1.a) y b): cuantía máxima por descendiente. La modalidad de declaración elige la
  # tabla —la letra a) es la de las conjuntas (12 000/20 000/37 000) y la letra b) la de las
  # individuales (6 500/10 000/26 000)—, y el importe de la suma de las bases elige el tramo dentro
  # de ella. Los tramos van cerrados al céntimo por el propio texto («Hasta 12 000,00 euros», «Entre
  # 12 000,01 y 20 000,00 euros»), así que el límite pertenece al tramo que lo nombra y el céntimo
  # siguiente al siguiente: `<=` sobre `money` (ADR 003 §1.1 y §3.b).
  #
  # Art. 14 ter.1.c): con el título de familia numerosa el importe máximo es fijo —150 euros en
  # conjunta y 75 en individual— y no recorre la tabla; el Manual práctico de Renta 2025 precisa que
  # está referido a cada uno de los hijos que originan el derecho. El apartado 2 se exige también
  # aquí, porque su límite de base imponible es general para toda la deducción.
  #
  # Por encima del último tramo de cada tabla —26 000,00 en individual y 37 000,00 en conjunta— el
  # límite es 0,00 y no el del tramo siguiente: el apartado 2 ha retirado ya la deducción completa,
  # y el tramo no se prolonga (nota del Planner en `docs/wave2_backlog/asturias.json`).
  #
  # La cuantía es un `decimal` porque la cadena del prorrateo y de la beca se arrastra sin redondear
  # hasta el producto final (ADR 003 §3.d.1); los seis importes legales son céntimos exactos.
  definition maximum_per_descendant equals
    if large_family_title then
      if filing_mode = Individual then 75.0 else 150.0
    else if filing_mode = Individual then
      if (general_tax_base + savings_tax_base) <= $6,500.00 then 50.0
      else if (general_tax_base + savings_tax_base) <= $10,000.00 then 37.50
      else if (general_tax_base + savings_tax_base) <= $26,000.00 then 25.0
      else 0.0
    else if (general_tax_base + savings_tax_base) <= $12,000.00 then 100.0
    else if (general_tax_base + savings_tax_base) <= $20,000.00 then 75.0
    else if (general_tax_base + savings_tax_base) <= $37,000.00 then 50.0
    else 0.0

  # Art. 14 ter.3: «el importe de la deducción se prorrateará por partes iguales en la declaración de
  # cada uno de ellos», es decir, entre los contribuyentes con derecho, que el llamador cuenta en
  # `taxpayers_sharing_deduction`. El divisor se acota en 1 antes de dividir: es una precondición
  # del llamador y el cero no puede llegar nunca al denominador (`Integer.max of (n, 1)`, ADR 003
  # §4.4). La fracción se acota en `[0, 1]` porque es una cuota de titularidad que prorratea
  # (ADR 003 §3.e.2): un número de contribuyentes menor que uno no puede elevar la deducción por
  # encima de su importe.
  definition sharing_share equals
    Decimal.min of 1.0,
      (Decimal.max of 0.0,
        (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 14 ter.1 y 14 ter.4, por descendiente y en el orden literal del precepto: la deducción es
  # el 100 % del gasto, acotado en la cuantía máxima del apartado 1, y después se minora «en la
  # cantidad correspondiente a las becas y ayudas percibidas» que cubran esos gastos. La cadena va
  # en `decimal` —el límite, el gasto y la beca son los tres importes en céntimos, sin producto ni
  # división intermedios— y cada sumando se acota en 0,00 por separado, de modo que un gasto
  # negativo o una beca superior a la deducción aportan cero en lugar de restar de los demás
  # descendientes (ADR 003 §4.1).
  definition amount_per_descendant equals
    map each d among school_expenses to
      Decimal.max of 0.0,
        ((Decimal.min of maximum_per_descendant, (decimal of d.deductible_expense))
         - (decimal of d.scholarships_for_same_expense))

  # Art. 14 ter.2: sin la base imponible dentro del límite que corresponde a la modalidad no hay
  # derecho a la deducción. Es la regla base del importe y la concede la excepción positiva de
  # abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_school_materials_deduction_art_14_ter_2
  definition school_materials_deduction equals $0

  # Art. 14 ter.1, 3 y 4: con la base dentro del límite, la deducción es la suma de los importes por
  # descendiente —cada uno ya acotado por su límite y minorado en su beca— prorrateada «por partes
  # iguales» entre los contribuyentes con derecho. La suma y el reparto se hacen en `decimal` y se
  # convierten a `money` una sola vez, con `$1.00 * (…)`, que es el único redondeo de la cadena
  # (ADR 003 §3.d.1); el total se acota en `$0` (ADR 003 §4.1). `Decimal.sum` de una lista vacía es
  # cero, así que la lista sin descendientes da 0,00 sin regla aparte.
  label school_materials_deduction_art_14_ter_1
  exception no_right_to_school_materials_deduction_art_14_ter_2
  definition school_materials_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00 * ((Decimal.sum of amount_per_descendant) * sharing_share))
```
