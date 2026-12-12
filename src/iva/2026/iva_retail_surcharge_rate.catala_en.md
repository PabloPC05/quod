> Module Iva_retail_surcharge_rate
> Using Fiscal_types

# W4-IVR-07 — Recargo de equivalencia: tipos del artículo 161 y cuota repercutida

El módulo cubre los arts. 161 y 162 de la Ley 37/1992 —los cuatro tipos del recargo de equivalencia
y la cuota que el vendedor repercute al comerciante minorista y que se liquida e ingresa junto con
el Impuesto— y publica el tipo como fracción (`IvaRetailSurchargeRate`) y la cuota del recargo
(`IvaRetailSurchargeAmount`). Los dos `scope` comparten la clase del tipo como entrada, de modo que
la cuota se calcula siempre con la misma tabla que el tipo publicado.

La base imponible del recargo no se reconstruye aquí: el art. 160 la identifica con la del Impuesto
(«La base imponible del recargo de equivalencia será la misma que resulte para el Impuesto sobre el
Valor Añadido», `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5609`) y la declara el núcleo del
IVA, que también decide qué bienes caen en cada apartado del art. 91. Los dos datos entran del
llamador —la base como importe y la clase del tipo como constructor de una enumeración cerrada— y
el módulo no duplica ni la base del art. 78 ni la tabla de bienes del art. 91 (ADR 015 §6).

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`, `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
`3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`): el art. 161 completo
(líneas 5611 a 5627), el art. 162 (líneas 5629 a 5631), la frase del art. 160 que hace del recargo
un tributo sobre la base del Impuesto (línea 5609) y los preceptos del art. 90 y del art. 91 a los
que remiten los números 2.º y 3.º del art. 161 (líneas 3703 a 3707, 3721 a 3725 y 3855). Las notas
de consolidación del BOE van sangradas y no como cita Markdown: fuera de las directivas `> Module` y
`> Using`, un `>` inicial es una directiva de módulo en Catala 1.3.2.

Decisiones de modelado que el texto legal no cierra y que se aplican aquí:

1. **La clase del tipo entra del llamador, no se deduce aquí (ADR 015 §6).** El art. 161 selecciona
   el tipo por el apartado del art. 91 aplicable a la entrega —el número 1.º para el régimen
   general, el 2.º para el apartado uno, el 3.º para el apartado dos— y el número 4.º por la sujeción
   al Impuesto Especial sobre las Labores del Tabaco. Qué bienes están en cada apartado del art. 91
   es materia del núcleo del IVA (`W4-IVA-04`), así que el régimen especial no vuelve a leer esa
   tabla: recibe la clase resuelta en `rate_class` y la publica tal cual.
2. **Los cuatro tipos son fracciones de `[0, 1]` y nunca se convierten a `money` (ADR 003
   §3.e.2).** El 5,2, el 1,4, el 0,50 y el 1,75 por ciento son `5.2%`, `1.4%`, `0.5%` y `1.75%`, que
   Catala lee como `0.052`, `0.014`, `0.005` y `0.0175`. El `0.5%` es exacto en fracción —`0.005`—,
   de modo que el 0,50 por ciento del número 3.º no necesita ningún redondeo previo. Ninguna de las
   cuatro fracciones es un importe en euros.
3. **Redondeo único (ADR 003 §3.d).** La cuota del recargo es un solo producto sobre `money`,
   `$1.00 * (applicable_surcharge_rate * (decimal of vat_taxable_base_of_the_operation))`: la
   fracción se compone con la base en `decimal` y la conversión a `money` —y con ella el redondeo al
   céntimo— ocurre una sola vez, al cerrar el producto. No hay ningún intermedio `money` entre dos
   operaciones y por eso `applicable_surcharge_rate` se declara y se arrastra en `decimal`.
4. **Sin suelo en `$0` y con el signo de la base conservado (ADR 003 §4.1 y ADR 023 §2).** El art.
   161 fija un tipo y el art. 162 ordena liquidar e ingresar el recargo; ninguno de los dos acota la
   cuota a cero. Una base negativa —un dato fuera del dominio del art. 160— devuelve una cuota
   negativa y deja ver el error de quien llama en vez de esconderlo tras un `$0`. El suelo de `$0`
   del ADR 003 §4.1 alcanza a las deducciones en cuota, no al producto de un tipo por una base.
5. **La cuota del recargo no se suma a la cuota del Impuesto.** El art. 162 solo manda liquidar e
   ingresar el recargo «conjuntamente con el Impuesto sobre el Valor Añadido y ajustándose a la
   mismas normas establecidas para la exacción de dicho impuesto»; es una regla de gestión, no una
   regla de cuantía. El módulo devuelve la cuota repercutida y la suma al Impuesto devengado, el
   calendario y el modelo de autoliquidación quedan del llamador (`W4-IVR-09`).
6. **La selección del tipo es una distinción de casos, no una cadena de excepciones.** Los cuatro
   constructores de `IvaRetailSurchargeRateClass` son los cuatro números del art. 161, excluyentes
   entre sí: cada uno es una regla propia y no hay una definición común donde dos ramas puedan
   concurrir, así que no nace ningún `Conflict` que silenciar ni, por tanto, excepción que encadenar
   (AGENTS.md §1.2 prohíbe la condición negativa, no la distinción de casos).

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_regimenes.json`,
ticket `W4-IVR-07`, huella `533028ee3379d089b3749e702d38c2dd3d2d252906ec9d1404d7568f86b66b92`). No
se modifica sin pasar por el Planner.

```catala-metadata
declaration enumeration IvaRetailSurchargeRateClass:
  # Art. 161: tipos del recargo de equivalencia.
  -- General
  -- GoodsUnderTheArticle91OneRate
  -- GoodsUnderTheArticle91TwoRate
  -- ManufacturedTobacco

declaration scope IvaRetailSurchargeRate:
  # Art. 161: tipo del recargo aplicable a la operación.
  input rate_class content IvaRetailSurchargeRateClass
  output surcharge_rate content decimal

declaration scope IvaRetailSurchargeAmount:
  # Arts. 161 y 162: cuota del recargo repercutida y liquidada con el Impuesto.
  input rate_class content IvaRetailSurchargeRateClass
  input vat_taxable_base_of_the_operation content money
  internal applicable_surcharge_rate content decimal
  output surcharge_amount content money
```

## Artículo 160. Base imponible.

`rate_class` entra del llamador con la clase del art. 161 que corresponde a la entrega —número 1.º,
2.º, 3.º o 4.º— y `vat_taxable_base_of_the_operation` entra con la base imponible del Impuesto para
esa misma operación, que el art. 160 hace base del recargo.

###### Artículo 160. Base imponible.

La base imponible del recargo de equivalencia será la misma que resulte para el Impuesto sobre el Valor Añadido.

## Artículo 161. Tipos.

###### Artículo 161. Tipos.

Los tipos del recargo de equivalencia serán los siguientes:

1.º Con carácter general, el 5,2 por ciento.

2.º Para las entregas de bienes a las que resulte aplicable el tipo impositivo establecido en el artículo 91, apartado uno de esta Ley, el 1,4 por ciento.

3.º Para las entregas de bienes a las que sea aplicable el tipo impositivo previsto en el artículo 91, apartado dos de esta Ley, el 0,50 por ciento.

4.º Para las entregas de bienes objeto del Impuesto Especial sobre las Labores del Tabaco, el 1,75 por ciento.

    > Téngase en cuenta que esta última actualización del artículo surte efectos desde el 1 de septiembre de 2012.

    > <small>Se modifica, con efectos desde el 1 de septiembre de 2012, por el art. 23.5 del Real Decreto-ley 20/2012, de 13 de julio. [Ref. BOE-A-2012-9364](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9364).</small>

    > <small>Se modifica por el art. 10.15 de la Ley 13/1996, de 30 de diciembre. [Ref. BOE-A-1996-29117](https://www.boe.es/buscar/doc.php?id=BOE-A-1996-29117)</small>

## Artículo 162. Liquidación e ingreso.

###### Artículo 162. Liquidación e ingreso.

La liquidación y el ingreso del recargo de equivalencia se efectuarán conjuntamente con el Impuesto sobre el Valor Añadido y ajustándose a la mismas normas establecidas para la exacción de dicho impuesto.

## Los preceptos a los que remite el artículo 161

### Artículo 90. Tipo impositivo general.

###### Artículo 90. Tipo impositivo general.

Uno. El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el artículo siguiente.

    > **Atención:** esta última actualización del apartado 1 surte efectos desde el 1 de septiembre de 2012.

### Artículo 91. Tipos impositivos reducidos.

    > <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 1995, por el art. 78.1 de la Ley 41/1994, de 30 de diciembre. [Ref. BOE-A-1994-28967](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28967)</small>

###### Artículo 91. Tipos impositivos reducidos.

Uno. Se aplicará el tipo del 10 por ciento a las operaciones siguientes:

Dos. Se aplicará el tipo del 4 por ciento a las operaciones siguientes:

## La implementación

```catala
scope IvaRetailSurchargeRate:
  # Art. 161: los cuatro números del artículo, con la fracción que cada uno fija. El número 1.º da
  # el tipo general del 5,2 por ciento, el 2.º el 1,4 por ciento de las entregas a las que se aplica
  # el apartado uno del art. 91, el 3.º el 0,50 por ciento de las del apartado dos y el 4.º el 1,75
  # por ciento de las labores del tabaco. Las cuatro fracciones son literales del precepto, se
  # arrastran en `decimal` y no se convierten a `money` (ADR 003 §3.e.2). La clase la declara el
  # llamador porque la tabla de bienes del art. 91 es del núcleo del IVA (ADR 015 §6).
  definition surcharge_rate equals
    match rate_class with pattern
    -- General: 5.2%
    -- GoodsUnderTheArticle91OneRate: 1.4%
    -- GoodsUnderTheArticle91TwoRate: 0.5%
    -- ManufacturedTobacco: 1.75%

scope IvaRetailSurchargeAmount:
  # Art. 161: la misma tabla que publica `IvaRetailSurchargeRate`, para que la cuota se calcule
  # siempre con el tipo que el módulo publica. La fracción es `decimal` y no `money` porque es un
  # tipo y no un importe (ADR 003 §3.e.2).
  definition applicable_surcharge_rate equals
    match rate_class with pattern
    -- General: 5.2%
    -- GoodsUnderTheArticle91OneRate: 1.4%
    -- GoodsUnderTheArticle91TwoRate: 0.5%
    -- ManufacturedTobacco: 1.75%

  # Arts. 161 y 162: la cuota del recargo es el tipo por la base del art. 160. Un solo producto
  # sobre `money` —`$1.00 * (…)`— con un único redondeo al céntimo (ADR 003 §3.d): el tipo se
  # compone con la base en `decimal` y la conversión a `money` ocurre una sola vez, al cerrar la
  # operación. No se acota a `$0`: el art. 161 fija el tipo y el art. 162 solo ordena liquidar e
  # ingresar el recargo con el Impuesto, así que una base negativa conserva su signo y el error de
  # quien llama se ve (ADR 003 §4.1 y ADR 023 §2).
  definition surcharge_amount equals
    $1.00 * (applicable_surcharge_rate * (decimal of vat_taxable_base_of_the_operation))
```
