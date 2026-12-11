> Module Canarias_rental_market_placement_deduction
> Using Fiscal_types

# Decreto Legislativo 1/2009 (Canarias) — Artículo 16. Deducción por la puesta de viviendas en el mercado de arrendamiento de viviendas habituales

Mil euros por cada bien inmueble radicado en Canarias que pase a estar arrendado como vivienda en
los términos del artículo 2 de la Ley 29/1994, con dos precisiones que la letra fija: la deducción
es única por inmueble y se aplica en el primer período impositivo en que la vivienda se arrienda
(apartado 2), y su importe se prorratea según el porcentaje de participación en la propiedad o
usufructo del inmueble (apartado 2, párrafo segundo). El contribuyente puede aplicarla, como máximo,
a cinco inmuebles destinados a vivienda, excluidos garajes y trasteros (apartado 3.c).

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma
`CCAA_CANARIAS` del `sources/MANIFEST.json`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La cuantía es un importe legal en `money` y el prorrateo viaja en `decimal`.** El apartado 1
   fija 1.000 euros por inmueble y el apartado 2 ordena prorratearlos «en función del porcentaje de
   participación». La cadena completa —el importe legal y su producto por la cuota de titularidad—
   se arrastra en `decimal` y se convierte a `money` una sola vez, al final, con `$1.00 * …` (ADR
   003 §3.d.1 y `AGENTS.md` §5.4): dos inmuebles al 50 % dan 1.000,00 euros exactos y no 1.000,01,
   que es lo que produciría redondear cada sumando por separado desde un `money` intermedio.
2. **La cuota de titularidad se acota en `[0, 1]`.** El porcentaje de participación es una fracción
   que prorratea y, como todo tipo o fracción, se acota con `Decimal.min of 1.0, (Decimal.max of
   ownership_share, 0.0)` antes de multiplicar (ADR 003 §3.e.2). Un valor fuera de contrato —una
   cuota negativa o superior al 100 %— no puede inflar la deducción por encima de los 1.000 euros
   por inmueble ni producir un importe negativo.
3. **Cada sumando y el total tienen suelo en `$0`.** El suelo del ADR 003 §4.1 se aplica dos veces:
   al importe de cada inmueble dentro de `prorated_deductions` y a la suma que se convierte a
   `money`. Con la acotación de la nota 2 el suelo no debería activarse nunca; se escribe igual
   porque el artículo modela una minoración de la cuota y su importe no puede ser negativo.
4. **La deducción es única por inmueble y cada uno computa como una unidad.** El apartado 2 prohíbe
   aplicarla dos veces sobre el mismo bien y el apartado 3.c) aclara que, a efectos del cómputo del
   tope, «cada uno computará como una unidad, con independencia del porcentaje de titularidad». La
   lista `placed_properties` es, por tanto, un conjunto de inmuebles distintos —un elemento por
   inmueble, no uno por cotitular—; su unicidad es una precondición del llamador, que el módulo no
   deduce del porcentaje de titularidad (ADR 003 §4.4).
5. **El tope de cinco inmuebles también es precondición del llamador.** La ley no dice cuáles de
   los inmuebles se eligen cuando hay más de cinco, de modo que la elección es del contribuyente y
   entra resuelta en la lista, «cinco como máximo» según el contrato congelado (ADR 003 §4.4, nota
   del backlog). El *scope* suma lo que recibe y no trunca la lista: una lista de seis inmuebles es
   un error de quien llama, y el test que lo comprueba deja ver el importe sin recortar en lugar de
   enmascararlo.
6. **Los requisitos del apartado 1 y del apartado 3 son derecho a la deducción, no tramos de su
   importe.** El contrato congelado no recibe la imputación de renta inmobiliaria del ejercicio
   anterior (art. 85 LIRPF), el plazo de seis meses desde la adquisición, la duración efectiva de
   tres años del contrato del apartado 3.a), el parentesco del arrendatario del apartado 3.b) ni la
   exclusión de la actividad económica: el llamador entrega en `placed_properties` solo los
   inmuebles que ya cumplen todo lo anterior, y el módulo no los vuelve a juzgar ni inventa una
   regla de importe `$0` para un supuesto que no recibe (ADR 003 §4.2 y §4.4).
7. **Los garajes y trasteros, fuera por construcción.** El apartado 3.c) los excluye del cómputo y
   el contrato congelado no distingue tipos de inmueble: la lista solo lleva inmuebles destinados al
   arrendamiento de vivienda, y ese depurado es del llamador.
8. **El apartado 4 no es una magnitud de la deducción.** La integración en la base del ejercicio del
   incumplimiento y los intereses de demora de la Ley 58/2003 se devengan en un período posterior y
   dependen de un hecho —el incumplimiento— que el contrato no recibe: no se modelan aquí.

## Texto literal del BOE

## Artículo 16. Deducción por la puesta de viviendas en el mercado de arrendamiento de viviendas habituales.

1\. Los contribuyentes propietarios o usufructuarios de inmuebles respecto de los que durante todo el periodo impositivo anterior hubiera procedido la imputación de una renta inmobiliaria en los términos del artículo 85 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, podrán deducir en la cuota 1.000 euros por cada uno de estos bienes inmuebles radicados en Canarias que se destinen a los arrendamientos de vivienda previstos en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, siempre que el arrendamiento no constituya una actividad económica.

También podrán aplicar esta deducción los contribuyentes que adquieran por cualquier título un bien inmueble, siempre que en el periodo impositivo anterior no hubiese sido arrendado y, en el plazo máximo de seis meses desde la adquisición, lo destinen al arrendamiento de viviendas previsto en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, siempre que el arrendamiento no constituya una actividad económica.

2\. La deducción será única por cada inmueble y aplicable en el primer periodo impositivo en el que la vivienda sea arrendada.

El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad o usufructo del inmueble.

3\. Para aplicar esta deducción deberán concurrir todos los requisitos siguientes:

a) El contrato de arrendamiento deberá tener una duración efectiva de al menos tres años. No obstante, no se perderá el derecho a la deducción en caso de que el contrato de arrendamiento tenga una duración inferior a tres años cuando dicho inmueble pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, siempre que la suma de los periodos de duración de estos contratos de arrendamiento sea de al menos tres años.

b) El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

c) Solo se aplicará esta deducción a un máximo de cinco inmuebles, destinados al arrendamiento de vivienda, excluidos garajes y trasteros. A los exclusivos efectos del cálculo de este número de inmuebles, cada uno computará como una unidad, con independencia del porcentaje de titularidad.

4\. El incumplimiento de los requisitos establecidos en este artículo para tener derecho a la aplicación de la deducción, dará lugar a que el contribuyente deba proceder a la integración en el Impuesto sobre la Renta de las Personas Físicas en el ejercicio del incumplimiento, de la cantidad que en su día se dedujo, liquidándose intereses de demora en los términos previstos en la Ley 58/2003, de 17 de diciembre, General Tributaria, y en su normativa de desarrollo.

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por el art. 1.2 del Decreto-ley 1/2025, de 3 de febrero. [Ref. BOE-A-2025-7592](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7592)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.17 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

```catala-metadata
declaration structure CanariasPropertyPlacedInRentalMarket:
  # Art. 16.1: 1.000 euros por cada bien inmueble radicado en Canarias destinado al
  # arrendamiento de vivienda; art. 16.2: el importe se prorratea en función del porcentaje
  # de participación en la propiedad o usufructo.
  data ownership_share content decimal

declaration scope CanariasRentalMarketPlacementDeduction:
  # Art. 16.1 y 16.3.c): la deducción es única por cada inmueble y se aplica a un máximo de
  # cinco inmuebles, excluidos garajes y trasteros; la lista llega del llamador con los
  # inmuebles arrendados a los que se aplica la deducción (precondición: cinco como máximo).
  input placed_properties content list of CanariasPropertyPlacedInRentalMarket
  internal prorated_deductions content list of decimal
  output rental_market_placement_deduction content money
```

Contrato de `placed_properties`: un elemento por inmueble, sin repetir ninguno (apartado 2), todos
radicados en Canarias y destinados al arrendamiento de vivienda del art. 2 de la Ley 29/1994, con
los requisitos de los apartados 1 y 3 ya acreditados (notas 5 y 6), sin garajes ni trasteros
(nota 7) y con cinco elementos como máximo (nota 5). `ownership_share` es la fracción de
participación en la propiedad o usufructo del inmueble, acotada en `[0, 1]` (nota 2).

```catala
scope CanariasRentalMarketPlacementDeduction:
  # Art. 16.1 y 16.2: 1.000 euros por inmueble, prorrateados por el porcentaje de participación
  # en la propiedad o usufructo. El importe legal entra como `decimal of $1,000.00` para que la
  # cadena no redondee dos veces (nota 1); la cuota de titularidad se acota en `[0, 1]` con las
  # dos funciones de `Decimal` (nota 2) y cada sumando tiene suelo en `0.0` (nota 3, ADR 003
  # §4.1). Los paréntesis fijan la precedencia de las funciones y del producto
  # (docs/CATALA_1X_SPEC.md §6).
  definition prorated_deductions equals
    map each placed_property among placed_properties to
      Decimal.max of 0.0,
        ((decimal of $1,000.00)
         * (Decimal.min of 1.0, (Decimal.max of placed_property.ownership_share, 0.0)))

  # Art. 16.1 y 16.2: la suma de los importes prorrateados se arrastra en `decimal` y se
  # convierte a `money` una sola vez (ADR 003 §3.d.1); el suelo del ADR 003 §4.1 se aplica
  # también aquí, porque el artículo minora la cuota y su importe nunca es negativo (nota 3).
  definition rental_market_placement_deduction equals
    $1.00 * (Decimal.max of 0.0, (Decimal.sum of prorated_deductions))
```
