> Module Murcia_childcare_deduction
> Using Fiscal_types

# W2-MU-06 — Deducción por gastos de guardería del primer ciclo de educación infantil

Deducción autonómica de la cuota íntegra murciana por los gastos de guardería del primer ciclo de
educación infantil (art. 1.Tres del texto refundido), con el 20 por 100, el tope de 1.000 euros por
cada descendiente que genere derecho al mínimo por descendientes del art. 58 LIRPF, el límite de base
imponible del apartado 4 y el prorrateo del apartado 5.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` de `sources/MANIFEST.json`: Decreto Legislativo 1/2010, de 5 de noviembre, por el que se
aprueba el Texto Refundido de las disposiciones legales vigentes en la Región de Murcia en materia de
tributos cedidos; commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`, SHA-256
`8569e361abe5c359b06d124775c08a99a31c327210edb36f215849c74a8917f0`), líneas 213 a 228. La `catala-metadata`
es la congelada por el Planner (`docs/wave2_backlog/murcia.json`, ticket `W2-MU-06`, huella
`9ab2bda06ed3e88a28ccd0a46bb32e6bb4ad1c08bb7690d7e8ec5330b9d3db48`) y se reproduce aquí sin cambios.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Un elemento de la lista por descendiente con derecho al mínimo del art. 58 LIRPF.** El apartado 3
   fija el tope «por cada uno de los hijos o descendientes» y el apartado 2 minora la base «en el importe
   de las becas y ayudas» de ese descendiente, así que el gasto y la beca llegan ya emparejados por
   descendiente y la suma se hace al final (spec congelada).
2. **La base de la deducción se acota en `$0` por descendiente (ADR 003 §4.1).** El apartado 2 minora la
   base en las becas; si la beca supera el gasto, la base de ese descendiente es `$0` y no resta de los
   demás. El suelo va en cada sumando, no en el total.
3. **El 20 por 100 del apartado 1 y el tope del apartado 3 se componen en `decimal` y se convierten a
   `money` una sola vez (ADR 003 §3.d.1).** `coefficient` es `0.2` y `amount_per_descendant` es una lista
   de `decimal`; el único redondeo es el del producto final con el que se entrega la salida.
4. **El tope se divide entre los declarantes con derecho antes de acotar el sumando (spec congelada).**
   El apartado 5 dice que el importe «se prorrateará por partes iguales en la declaración de cada uno» y
   el Manual práctico de Renta 2025 lo fija en «un máximo de 500 euros cada uno» cuando el menor convive
   con dos progenitores: el tope de 1.000 euros del apartado 3 se divide entre los declarantes con
   derecho (duda D-15 de la spec congelada) y la cantidad satisfecha entra ya repartida por el llamador.
   El divisor se acota con `Integer.max` para no dividir por cero (ADR 003 §4.4, clase `zero_divisor`).
5. **«No supere la cantidad de 30.000 euros» es `<=` (ADR 003 §1.1).** 30.000,00 euros en tributación
   individual y 50.000,00 en conjunta dan derecho; un céntimo más lo retira. La suma se hace sobre los
   dos importes tal como llegan, con su signo: una base imponible general negativa (arts. 48.a y 50.3
   LIRPF) se conserva y el límite se cumple igual (ADR 003 §4.1).
6. **Sin derecho a la deducción por base imponible no hay importe, y se modela con `label`/`exception`.**
   La regla base del apartado 4 es `$0` y la excepción positiva es la regla del apartado 1; no hay
   ninguna condición negativa, así que no se silencia ningún `Conflict` (AGENTS.md §1.2).
7. **La convivencia con los menores y la etapa educativa son hechos acreditados del llamador.** El
   apartado 5 exige la convivencia y el apartado 1 la etapa de primer ciclo de educación infantil cursada
   en centros autorizados e inscritos por la Consejería competente; nada de eso se reconstruye aquí
   (ADR 003 §4.2).

## Artículo 1.Tres. Deducción por gastos de guardería.

Tres. Deducción por gastos de guardería.

De acuerdo con lo establecido en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción autonómica por gastos de guardería, con las siguientes condiciones:

1\. Los contribuyentes podrán deducir el 20 por 100 de las cantidades satisfechas por gastos educativos originados durante el período impositivo por los hijos o descendientes por los que tengan derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio, correspondientes a la etapa de Primer Ciclo de Educación Infantil a que se refiere el artículo 14.1 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación, cursada en centros autorizados e inscritos por la Consejería competente en materia de educación.

2\. La base de deducción estará constituida por las cantidades satisfechas por los conceptos de custodia, alimentación y adquisición de vestuario de uso exclusivo escolar. A estos efectos las cantidades satisfechas a guarderías y centros de educación infantil por la preinscripción y matrícula de dichos menores se considerarán gastos de custodia. Dicha base de deducción se minorará en el importe de las becas y ayudas obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos citados.

3\. La cantidad a deducir no excederá de 1.000 euros por cada uno de los hijos o descendientes que generen el derecho a la deducción.

4\. Será requisito para la aplicación de esta deducción que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere la cantidad de 30.000 euros, en declaraciones individuales y 50.000 euros en declaraciones conjuntas.

5\. Solo tendrán derecho a practicar la deducción los contribuyentes que convivan con los menores escolarizados. Cuando el menor conviva con más de un progenitor, tutor o adoptante, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, en caso de que optaran por tributación individual.

6\. Los contribuyentes deberán conservar, durante el plazo máximo de prescripción, las facturas acreditativas de los gastos previstos en el apartado 1.

Cuatro. Deducción autonómica por inversiones en dispositivos domésticos de ahorro de agua.

Los apartados 1 a 6 fijan el porcentaje, la base, el tope por descendiente, el límite de base
imponible, el prorrateo entre contribuyentes y la conservación de facturas. El apartado 6 no altera el
importe —es una obligación de conservación de justificantes, no un requisito de cuantía— y por eso no
entra en el cálculo.

```catala-metadata
declaration structure MurciaChildcareExpense:
  # Art. 1.Tres.2: la base son las cantidades satisfechas por custodia, alimentación y
  # adquisición de vestuario de uso exclusivo escolar del descendiente, minorada en las
  # becas y ayudas obtenidas de cualquier Administración Pública que cubran esos gastos.
  data childcare_expense content money
  data public_scholarship_amount content money

declaration scope MurciaChildcareDeduction:
  # Art. 1.Tres.1: el 20 por 100 de los gastos de guardería del primer ciclo de educación
  # infantil. Un elemento por descendiente con derecho al mínimo por descendientes del
  # art. 58 LIRPF (art. 1.Tres.1), porque el tope del apartado 3 y la minoración por becas
  # del apartado 2 son por descendiente.
  input descendants content list of MurciaChildcareExpense
  # Art. 1.Tres.4: «la suma de la base imponible general y de la base imponible del ahorro
  # no supere la cantidad de 30.000 euros, en declaraciones individuales y 50.000 euros en
  # declaraciones conjuntas».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Tres.5: el importe «se prorrateará por partes iguales en la declaración de cada
  # uno» de los progenitores, tutores o adoptantes. El Manual 2025 lo fija en 500 euros
  # para cada uno cuando ambos tienen derecho (duda D-15): el tope de 1.000 euros por
  # descendiente se divide entre los declarantes con derecho.
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_per_descendant content money
  internal amount_per_descendant content list of decimal
  internal coefficient content decimal
  internal income_limit_met content boolean
  output childcare_deduction content money
```

```catala
scope MurciaChildcareDeduction:
  # Contrato de entradas (las entrega el llamador):
  # -- descendants: un elemento por cada hijo o descendiente que genere derecho al mínimo por
  #    descendientes del art. 58 LIRPF (art. 1.Tres.1). `childcare_expense` son las cantidades
  #    satisfechas por custodia, alimentación y vestuario escolar de uso exclusivo, con la
  #    preinscripción y la matrícula como gastos de custodia, y ya repartidas entre los
  #    declarantes cuando el menor convive con más de uno; `public_scholarship_amount` son las
  #    becas y ayudas de cualquier Administración Pública que cubran esos gastos (art. 1.Tres.2).
  # -- general_tax_base: base imponible general del contribuyente (art. 101 LIRPF), con su signo.
  # -- savings_tax_base: base imponible del ahorro (art. 102 LIRPF), con su signo. La suma de las
  #    dos es la magnitud que el art. 1.Tres.4 compara con 30.000 y 50.000 euros.
  # -- filing_mode: modalidad de tributación; el art. 1.Tres.4 distingue individual y conjunta.
  # -- taxpayers_sharing_deduction: número de contribuyentes con derecho al prorrateo del
  #    art. 1.Tres.5 (1 si no hay prorrateo), entero >= 1 por contrato.

  # Art. 1.Tres.4: «la cantidad resultante de la suma de la base imponible general y de la base
  # imponible del ahorro no supere la cantidad de 30.000 euros, en declaraciones individuales y
  # 50.000 euros en declaraciones conjuntas». «No supere» es `<=` (ADR 003 §1.1): 30.000,00 euros
  # exactos en individual y 50.000,00 en conjunta dan derecho, y un céntimo más lo retira. Las dos
  # bases se suman con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $30,000.00
    else (general_tax_base + savings_tax_base) <= $50,000.00

  # Art. 1.Tres.3 y 1.Tres.5: «La cantidad a deducir no excederá de 1.000 euros por cada uno de los
  # hijos o descendientes» y, cuando el menor convive con más de un progenitor, tutor o adoptante,
  # «el importe de la deducción se prorrateará por partes iguales». El tope por descendiente se
  # divide entre los declarantes con derecho antes de acotar el sumando (spec congelada, duda D-15:
  # el Manual práctico de Renta 2025 lo fija en 500 euros para cada uno cuando ambos tienen
  # derecho). El divisor se acota con `Integer.max` para que un cero del llamador no divida por cero
  # (ADR 003 §4.4). Es un importe legal de `money` con un solo producto, así que no encadena
  # redondeos (ADR 003 §3.c.2).
  definition maximum_deduction_per_descendant equals
    $1.00 * (1000.00 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))

  # Art. 1.Tres.1: «podrán deducir el 20 por 100 de las cantidades satisfechas por gastos
  # educativos». El tipo es una fracción en `[0, 1]` y se arrastra en `decimal` para que el único
  # redondeo de la cadena sea el de la conversión final (ADR 003 §3.d.1 y §3.e.2).
  definition coefficient equals 20%

  # Art. 1.Tres.1, 1.Tres.2 y 1.Tres.3, por descendiente: el 20 por 100 de la base del apartado 2
  # —las cantidades satisfechas minoradas en las becas y ayudas—, acotado en el tope del apartado 3
  # ya repartido entre los declarantes con derecho. La resta se acota en `$0` para que una beca
  # superior al gasto deje ese descendiente en `0.0` y no reste del resto (ADR 003 §4.1), y la lista
  # se queda en `decimal` para que la suma y el redondeo ocurran una sola vez al final.
  definition amount_per_descendant equals
    map each descendant among descendants to
      Decimal.min of (decimal of maximum_deduction_per_descendant),
        (coefficient
         * (decimal of
              (Money.max of $0,
                 (descendant.childcare_expense - descendant.public_scholarship_amount))))

  # Art. 1.Tres.4: sin bases imponibles dentro del límite no hay derecho a la deducción. Es la regla
  # base del importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_childcare_deduction_art_1_tres_4
  definition childcare_deduction equals $0

  # Art. 1.Tres.1 a 1.Tres.5: la deducción es la suma de los importes por descendiente —cada uno ya
  # acotado en su base y en el tope del apartado 3—. La suma se hace en `decimal` y la conversión a
  # `money` es única (ADR 003 §3.d.1), con el suelo de cada sumando ya aplicado por separado
  # (ADR 003 §4.1). Una lista vacía devuelve `$0`.
  label childcare_deduction_art_1_tres_1
  exception no_right_to_childcare_deduction_art_1_tres_4
  definition childcare_deduction
  under condition income_limit_met
  consequence equals
    $1.00 * (Decimal.sum of amount_per_descendant)
```
