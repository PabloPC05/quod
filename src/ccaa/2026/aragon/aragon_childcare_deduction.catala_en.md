> Module Aragon_childcare_deduction
> Using Fiscal_types

# Decreto Legislativo 1/2005 (Aragón) — Artículo 110-17: deducción por gastos de guardería de hijos menores de 3 años

Deducción de la cuota íntegra autonómica aragonesa del 15 por 100 de las cantidades satisfechas por
la custodia de los hijos menores de 3 años en guarderías o centros de educación infantil, con un
máximo de 250 euros por cada hijo inscrito, que baja a 125 euros en el período impositivo en el que
el niño cumple los 3 años y que se incrementa un 20 por 100 cuando resulta aplicable el régimen de
fiscalidad diferenciada del medio rural (art. 160-2.7). El importe de cada hijo se prorratea por
partes iguales entre los contribuyentes con quienes convive.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` de `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`), líneas
480-495 para el art. 110-17 y 1833-1876 para el art. 160-2, que son los dos `source_lines` del
ticket. Se omiten las notas `<small>` de consolidación del BOE —el historial de reformas de cada
precepto—, que no forman parte del texto articulado y que el intérprete de Catala 1.3.2 no admite
fuera de los bloques de código porque empiezan por `>`. El art. 110-17 no figura en la tabla de
redacciones con efectos 1 de enero de 2027 de `sources/README.md`, así que el texto copiado es el
vigente en 2026.

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §1 y §2 se refieren a Aragón, pero resuelven el
art. 110-5 (cuidado de personas dependientes) y el art. 110-9 (arrendamiento de vivienda social), que
no son los artículos de este ticket: aquí mandan el texto de los arts. 110-17 y 160-2.7 y las
convenciones generales del ADR 003. La decisión de que la deducción por hijo es un importe por hijo y
no por declaración la comparte este artículo con el art. 110-5 —«un máximo de 250 euros por cada hijo
inscrito»—, y el prorrateo del apartado 2 solo tiene sentido operativo persona a persona (ADR 006
§1).

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La deducción es por hijo, no por declaración.** El apartado 1 limita la deducción a «un máximo
   de 250 euros por cada hijo inscrito en dichas guarderías o centros» y el apartado 2 prorratea «el
   importe de la deducción» entre los contribuyentes con quienes convive el hijo. La lista
   `descendants` trae un elemento por hijo con su gasto, su límite reducido del apartado 3 y su
   propio número de contribuyentes con derecho, y el total es la suma de los sumandos. El tope se
   agota por hijo y entre los dos progenitores: la suma de las deducciones de ambos no puede superar
   la cuantía máxima por hijo, y por eso el tope se aplica a cada sumando antes del prorrateo y no
   sobre el total (`rounding_notes` del ticket).
2. **«Inferior a» es `<` y «no supere» es `<=` (ADR 003 §1.1).** La suma de la base liquidable
   general y de la base liquidable del ahorro tiene que ser *inferior* a 35.000,00 euros en
   declaración individual y a 50.000,00 en conjunta, de modo que el importe exacto del umbral queda
   fuera; la base imponible del ahorro solo tiene que *no superar* 4.000,00 euros, de modo que el
   importe exacto entra. Una base liquidable negativa se conserva con su signo (arts. 48.a y 50.3
   LIRPF, ADR 003 §4.1): el límite se cumple igual y el módulo no la recorta a cero antes de
   comparar.
3. **El límite de 4.000 euros se mide sobre la base imponible del ahorro, no sobre la liquidable.**
   Es el único precepto del bloque que distingue las dos magnitudes —«siempre que la base imponible
   del ahorro, sea cual sea la modalidad de declaración, no supere 4.000 euros»—, y la
   `catala-metadata` congelada recibe por eso `savings_taxable_base` (liquidable) y `savings_tax_base`
   (imponible) como entradas distintas (nota del `consumes` del ticket).
4. **El incremento del 20 por 100 se aplica a los dos límites y solo a ellos (art. 160-2.7).** El
   precepto dice que «los límites establecidos en el artículo 110-17 […] se incrementarán un 20 por
   100»: el 15 por 100 de la base no cambia, y los límites pasan a 250 × 1,2 = 300 y 125 × 1,2 = 150
   euros, que son los importes que publica el Manual de Renta 2025 (notas del ticket). Cada límite se
   compone en `decimal` con `$1.00 * (decimal of … * (1.0 + 20%))`, que es un único producto y una
   única conversión (ADR 003 §3.d.1).
5. **El límite del apartado 3 sustituye al del apartado 1, no se suma a él.** «El límite de la misma
   […] será de 125 euros» en el período en que el niño cumple los 3 años, de modo que el hijo que
   cumple los 3 años en el período aporta como máximo 125 euros (150 con el régimen diferenciado) y
   no 250 + 125.
6. **El cumplimiento de los 3 años es un hecho que resuelve el llamador.** La `catala-metadata`
   congelada recibe `child_turns_three_in_period` y no una fecha de nacimiento: la edad se computa a
   la fecha de devengo (art. 61.3.ª LIRPF, `Fiscal_types.CompletedAge`) y el llamador decide si el
   cumpleaños cae dentro del período. El módulo no reconstruye la fecha ni el grado.
7. **«Solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por
   descendientes» (letra a): la lista llega depurada.** La condición del art. 58 LIRPF la resuelve el
   llamador, que conoce las circunstancias personales y familiares a la fecha de devengo; el módulo
   no la rehace.
8. **Sin el límite de renta no hay deducción, y eso se dice con `label`/`exception`.** La regla base
   del importe es `$0` con su etiqueta y la concede una excepción con la condición positiva de la
   letra b); no se silencia ningún conflicto con una condición negativa (AGENTS.md §1.2).
9. **Redondeo único al final (ADR 003 §3.d.1 y §4.1).** El 15 por 100 del gasto, el tope por hijo y
   la parte del prorrateo se componen en `decimal`, los sumandos se agregan en `decimal` con
   `Decimal.sum` y la conversión a `money` es una sola, al cerrar la suma: es el único redondeo del
   resultado legal, que es la deducción del declarante y no cada parte. Con cuotas no exactas la
   diferencia es un céntimo —dos hijos con 250,00 ÷ 3 cada uno suman 166,666… y dan 166,67, no
   los 166,66 de redondear cada sumando—. Cada sumando se acota en `0.0` con `Decimal.max of 0.0`
   antes de dividir y el total en `$0` después: una deducción en cuota no es una minoración
   negativa.
10. **Divisor acotado a 1.** `taxpayers_sharing_deduction` es el número de contribuyentes con derecho
    a la deducción de ese hijo y su dominio es 1 o más; un 0 es un error del llamador (ADR 003 §4.4)
    que el módulo blinda con `Integer.max` para no dividir por cero.
11. **Los importes fijos no son umbrales de comparación.** Los 250, 125, 300 y 150 euros y el 15 y el
    20 por 100 son importes y coeficientes que el texto fija, no fronteras que se puedan cruzar: se
    prueban por su valor exacto. Los únicos umbrales con céntimos de este artículo son 35.000,00,
    50.000,00 y 4.000,00 euros.

## Artículo 110-17

###### Artículo 110-17. Deducción de la cuota íntegra autonómica por gastos de guardería de hijos menores de 3 años.

1\. Los contribuyentes podrán deducir el 15 por 100 de las cantidades satisfechas en el periodo impositivo por los gastos de custodia de hijos menores de 3 años en guarderías o centros de educación infantil, con un máximo de 250 euros por cada hijo inscrito en dichas guarderías o centros. Serán requisitos para la práctica de esta deducción los siguientes:

a) Para la aplicación de la presente deducción solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

b) Que la suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en declaraciones conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de declaración, no supere 4.000 euros.

2\. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

3\. El límite de la misma, en el período impositivo en el que el niño cumpla los 3 años de edad, será de 125 euros.

4\. A los efectos de aplicación de esta deducción, se entenderá como guardería o centro de educación infantil todo centro autorizado por el Departamento competente en materia de Educación que tenga por objeto la custodia de niños menores de 3 años.

El apartado 1 fija el 15 por 100 del gasto y el tope de 250 euros por hijo inscrito; la letra b)
condiciona la deducción entera a la suma de las bases liquidables y a la base imponible del ahorro;
el apartado 2 prorratea el importe del hijo entre los contribuyentes con quienes convive; el
apartado 3 reduce el límite a 125 euros en el período en que el niño cumple los 3 años y el apartado
4 delimita qué es guardería o centro de educación infantil, una condición del gasto que acredita el
llamador.

## Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

###### Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

1\. Deducción de la cuota íntegra autonómica del impuesto por nacimiento o adopción del tercer hijo o sucesivos.

La deducción prevista en el artículo 110-2 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

2\. Deducción de la cuota íntegra autonómica del impuesto en atención al grado de discapacidad de alguno de los hijos.

La deducción prevista en el artículo 110-3 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

3\. Deducción de la cuota íntegra autonómica para las adopciones internacionales.

La deducción prevista en el artículo 110-4 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

4\. Deducción de la cuota íntegra autonómica del impuesto por el cuidado de personas dependientes.

La deducción prevista en el artículo 110-5 de este texto refundido será de 300 euros cuando resulte aplicable el régimen de fiscalidad diferenciada.

5\. Deducción de la cuota íntegra autonómica del impuesto por adquisición o rehabilitación de vivienda habitual en núcleos rurales o análogos.

La deducción prevista en el artículo 110-10 de este texto refundido será del 7,5 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6\. Deducción de la cuota íntegra autonómica del impuesto por adquisición de libros de texto y material escolar.

6.1 La deducción prevista en el punto 2.1 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6.2 La deducción prevista en el punto 2.2 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

7\. Deducción de la cuota íntegra autonómica del impuesto por gastos de guardería de hijos menores de 3 años.

Los límites establecidos en el artículo 110-17 de este texto refundido se incrementarán un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

8\. Deducción de la cuota íntegra autonómica del impuesto por residencia en determinados municipios.

Los contribuyentes a los que se refiere el último párrafo del apartado 2 del artículo 160-1 de este texto refundido podrán deducir 600 euros de la cuota íntegra autonómica del impuesto si la suma de su base liquidable general y de la base liquidable del ahorro es inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en declaraciones conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de declaración, no supere los 4.000 euros. En el supuesto de tributación conjunta, la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos.

9\. Las medidas contenidas en este artículo serán de aplicación desde el 1 de enero de 2023.

De los nueve apartados del art. 160-2 solo el 7 afecta a este ticket: los límites del art. 110-17 se
incrementan un 20 por 100 con el régimen de fiscalidad diferenciada. Los demás se transcriben porque
forman parte del bloque fijado del artículo y porque sus deducciones viven en sus propios módulos.

## La `catala-metadata` congelada

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/aragon.json`, huella
`eb13deb91accaee243a242bc4c8bd3b73f06b4f591992f4baccaf93e426e8148`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration structure AragonChildcareExpense:
  # Art. 110-17.1: cantidades satisfechas por este declarante por la custodia del hijo menor de 3
  # años en guarderías o centros de educación infantil.
  data custody_expense content money
  # Art. 110-17.3: en el período impositivo en el que el niño cumple los 3 años el límite es de
  # 125 euros (150 con el régimen de fiscalidad diferenciada).
  data child_turns_three_in_period content boolean
  # Art. 110-17.2: contribuyentes con quienes convive el hijo, que prorratean la deducción por
  # partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonChildcareDeduction:
  # Art. 110-17.1.a): solo llegan los descendientes que dan derecho al mínimo por descendientes
  # del art. 58 LIRPF.
  input descendants content list of AragonChildcareExpense
  # Art. 110-17.1.b): suma de las bases liquidables general y del ahorro y base imponible del
  # ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 160-2.7: los límites se incrementan un 20 por 100 con el régimen de fiscalidad
  # diferenciada del medio rural.
  input differentiated_taxation_regime content boolean
  internal income_limit_met content boolean
  internal maximum_deduction_per_child content money
  internal deduction_per_child content money
  output childcare_deduction content money
```

## Implementación

```catala
scope AragonChildcareDeduction:
  # Art. 110-17.1.b): «Que la suma de la base liquidable general y de la base liquidable del ahorro
  # sea inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en
  # declaraciones conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de
  # declaración, no supere 4.000 euros». «Inferior a» es `<` y «no supere» es `<=` (nota 2): con
  # 35.000,00 o 50.000,00 euros exactos de suma no hay deducción, y con 4.000,00 euros exactos de
  # base imponible del ahorro sí la hay. La comparación se hace en `money` con `money`, que es
  # exacta (ADR 003 §3.b), y las bases se suman con su signo (nota 2).
  definition income_limit_met equals
    (if filing_mode = Joint
     then general_taxable_base + savings_taxable_base < $50,000.00
     else general_taxable_base + savings_taxable_base < $35,000.00)
    and savings_tax_base <= $4,000.00

  # Art. 110-17.1 y art. 160-2.7: «un máximo de 250 euros por cada hijo inscrito en dichas
  # guarderías o centros», incrementado un 20 por 100 con el régimen de fiscalidad diferenciada
  # (250 × 1,2 = 300, nota 4). Es un importe legal, así que se arrastra en `money` y se compone en
  # `decimal` con una sola conversión.
  definition maximum_deduction_per_child equals
    if differentiated_taxation_regime
    then $1.00 * (decimal of $250.00 * (1.0 + 20%))
    else $250.00

  # Art. 110-17.3 y art. 160-2.7: «El límite de la misma, en el período impositivo en el que el
  # niño cumpla los 3 años de edad, será de 125 euros», incrementado un 20 por 100 con el régimen
  # de fiscalidad diferenciada (125 × 1,2 = 150, nota 4). Sustituye al límite del apartado 1 y no
  # se le suma (nota 5).
  definition deduction_per_child equals
    if differentiated_taxation_regime
    then $1.00 * (decimal of $125.00 * (1.0 + 20%))
    else $125.00

  # Art. 110-17.1.b): fuera del límite de bases no procede la deducción. Es la regla base del
  # importe, y no niega ninguna excepción: la concede la condición positiva de abajo (nota 8 y
  # AGENTS.md §1.2).
  label no_income_limit_art_110_17_1_b
  definition childcare_deduction equals $0

  # Art. 110-17.1, 110-17.2 y 110-17.3, con el art. 160-2.7: con el límite de renta cumplido, la
  # deducción es la suma de los sumandos de los hijos, cada uno el 15 por 100 de su gasto acotado en
  # el límite que le corresponde —250 euros, 125 si cumple los 3 años en el período— y prorrateado
  # por partes iguales entre los contribuyentes con quienes convive (notas 1, 5 y 6).
  #
  # El 15 por 100, el tope legal de cada hijo y la parte del prorrateo se componen en `decimal`, los
  # sumandos se agregan también en `decimal` y la conversión a `money` es una sola, al cerrar la
  # suma: el resultado legal es la deducción del declarante y su único redondeo (nota 9 y ADR 003
  # §3.d.1). Dos hijos con el tope de 250 euros compartido entre tres aportan 250 / 3 + 250 / 3 =
  # 166,666… y dan 166,67 euros, no los 166,66 de redondear cada sumando. Un gasto negativo del
  # llamador se acota en `0.0` antes de dividir y el total en `$0`: una deducción en cuota nunca
  # resta (ADR 003 §4.1). El divisor se acota a 1 porque la precondición «>= 1» es del llamador
  # (nota 10 y ADR 003 §4.4).
  label childcare_deduction_art_110_17
  exception no_income_limit_art_110_17_1_b
  definition childcare_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.sum of (map each child among descendants to
         let child_limit equals
               if child.child_turns_three_in_period
               then deduction_per_child
               else maximum_deduction_per_child
         in let child_deduction equals
                Decimal.min of ((decimal of child_limit),
                   (15% * (decimal of child.custody_expense)))
            in Decimal.max of 0.0,
                 (child_deduction
                  / (decimal of (Integer.max of
                                   (child.taxpayers_sharing_deduction, 1)))))))
```
