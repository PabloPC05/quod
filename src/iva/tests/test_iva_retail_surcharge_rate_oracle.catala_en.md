> Using Iva_retail_surcharge_rate

# Tests (Oracle) — W4-IVR-07 Recargo de equivalencia: tipos del artículo 161 y cuota repercutida

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de cada caso. No
procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y
§5.2): si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con
el cierre JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible de este ticket):

- `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
  `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 161 en las líneas 5611-5627, art. 162 en las
  líneas 5629-5631, art. 90 en las líneas 3703-3707 y art. 91 (encabezamiento y nota) en las líneas
  3721-3723.
- `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
  `4e90a689cede4a4fd9acced448678cc731698503`) — RIVA 1624/1992, citado solo porque el Planner lo
  fija como norma del ticket; ningún precepto suyo resuelve un caso de este módulo.

Interfaz que se prueba: la `catala-metadata` congelada en `docs/wave4_backlog/iva_regimenes.json`,
huella `533028ee3379d089b3749e702d38c2dd3d2d252906ec9d1404d7568f86b66b92`, con la enumeración
`IvaRetailSurchargeRateClass` y los *scopes* `IvaRetailSurchargeRate` e `IvaRetailSurchargeAmount`.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 161 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5611-5627`

Las tres notas de consolidación van sangradas y no como cita Markdown, porque fuera de las
directivas `> Module`, `> Using` e `> Include` un `>` inicial es una directiva de módulo en
Catala 1.3.2 y rompe el `typecheck` global.

```text
###### Artículo 161. Tipos.

Los tipos del recargo de equivalencia serán los siguientes:

1.º Con carácter general, el 5,2 por ciento.

2.º Para las entregas de bienes a las que resulte aplicable el tipo impositivo establecido en el artículo 91, apartado uno de esta Ley, el 1,4 por ciento.

3.º Para las entregas de bienes a las que sea aplicable el tipo impositivo previsto en el artículo 91, apartado dos de esta Ley, el 0,50 por ciento.

4.º Para las entregas de bienes objeto del Impuesto Especial sobre las Labores del Tabaco, el 1,75 por ciento.

    > Téngase en cuenta que esta última actualización del artículo surte efectos desde el 1 de septiembre de 2012.

    > <small>Se modifica, con efectos desde el 1 de septiembre de 2012, por el art. 23.5 del Real Decreto-ley 20/2012, de 13 de julio. [Ref. BOE-A-2012-9364](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9364).</small>

    > <small>Se modifica por el art. 10.15 de la Ley 13/1996, de 30 de diciembre. [Ref. BOE-A-1996-29117](https://www.boe.es/buscar/doc.php?id=BOE-A-1996-29117)</small>
```

### Artículo 162 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5629-5631`

```text
###### Artículo 162. Liquidación e ingreso.

La liquidación y el ingreso del recargo de equivalencia se efectuarán conjuntamente con el Impuesto sobre el Valor Añadido y ajustándose a la mismas normas establecidas para la exacción de dicho impuesto.
```

### Artículo 90 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:3703-3707`

```text
###### Artículo 90. Tipo impositivo general.

Uno. El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en el artículo siguiente.

    > **Atención:** esta última actualización del apartado 1 surte efectos desde el 1 de septiembre de 2012.
```

### Artículo 91 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:3721-3723`

```text
    > <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 1995, por el art. 78.1 de la Ley 41/1994, de 30 de diciembre. [Ref. BOE-A-1994-28967](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28967)</small>

###### Artículo 91. Tipos impositivos reducidos.
```

## 1. Cómo se deducen los valores esperados

1. **El tipo es una fracción en `[0, 1]` y no se convierte a `money` (ADR 003 §3.e.2).** El
   art. 161 enumera porcentajes, no importes: «el 5,2 por ciento» es `0.052`, «el 1,4 por ciento» es
   `0.014`, «el 0,50 por ciento» es `0.005` y «el 1,75 por ciento» es `0.0175`. Se escriben como
   `decimal` y no como literal `%`, para que el valor de cada caso se lea exacto al lado de su
   porcentaje del BOE.
2. **Un solo redondeo (ADR 003 §3.d.1 y §3.c.1).** La cuota del recargo es «un solo producto» sobre
   la base del art. 160 —que el art. 160 fija igual a la del Impuesto—: la base y el tipo se
   componen y la conversión a `money` ocurre una sola vez, al cerrar el producto. Cada caso escribe
   el producto exacto con sus cuatro o seis decimales y el céntimo al que se cierra.
3. **El céntimo se alcanza alejándose de cero, mitad al alza (ADR 003 §3.d.1 y
   `src/core/fiscal_types.catala_en.md` §4.2):** `$1.00 × 0.005 = $0.005` cierra en `$0.01` y
   `-$1.00 × 0.005 = -$0.005` cierra en `-$0.01`. Sobre esta regla —y no sobre una regla de la
   AEAT, que `sources/` no contiene para estos artículos— se apoya el empate de §5.3.
4. **Art. 161: los cuatro tipos se seleccionan por la clase de la operación y nada más.** El
   apartado 1.º es el tipo «con carácter general», es decir, el cierre del sistema para toda entrega
   que no caiga en los apartados 2.º a 4.º; el 2.º y el 3.º se remiten al apartado del art. 91
   aplicable a la entrega; el 4.º nombra las labores del tabaco. Ningún apartado del art. 161
   contiene escala, tramo, límite ni cuota íntegra acumulada, y la clase entra del llamador porque
   decidir qué bienes están en cada apartado del art. 91 es del núcleo del Impuesto (ADR 015 §6,
   `consumes` con `from: null` y `status: "pending"`).
5. **La base entra del llamador (ADR 015 §6).** El art. 160 hace base del recargo «la misma que
   resulte para el Impuesto sobre el Valor Añadido»; reconstruirla aquí duplicaría el núcleo, así
   que `vat_taxable_base_of_the_operation` es un dato y no se recalcula.
6. **`applicable_surcharge_rate` no se aserta.** Es un campo `internal` de la spec congelada y
   Catala no lo expone fuera del `scope`: no se puede definir ni leer desde un test. Su valor se
   comprueba de forma indirecta por dos vías, el tipo publicado por `IvaRetailSurchargeRate` (§2) y
   la cuota de `IvaRetailSurchargeAmount` (§3 a §6), que solo cuadra con la fracción correcta.

## 2. `IvaRetailSurchargeRate` — los cuatro tipos del art. 161

Un caso por valor de la enumeración congelada. El tipo se publica como fracción; el porcentaje del
BOE va en el comentario de cada caso.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeRate_General:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_IvaRetailSurchargeRate_General:
  # Art. 161.1.º: «Con carácter general, el 5,2 por ciento» → 5,2 / 100 = 0,052.
  definition result.rate_class equals General
  assertion result.surcharge_rate = 0.052

#[test]
declaration scope Test_IvaRetailSurchargeRate_Goods_Under_Article_91_One:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_IvaRetailSurchargeRate_Goods_Under_Article_91_One:
  # Art. 161.2.º: «… apartado uno de esta Ley, el 1,4 por ciento» → 1,4 / 100 = 0,014.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  assertion result.surcharge_rate = 0.014

#[test]
declaration scope Test_IvaRetailSurchargeRate_Goods_Under_Article_91_Two:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_IvaRetailSurchargeRate_Goods_Under_Article_91_Two:
  # Art. 161.3.º: «… apartado dos de esta Ley, el 0,50 por ciento» → 0,50 / 100 = 0,005.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  assertion result.surcharge_rate = 0.005

#[test]
declaration scope Test_IvaRetailSurchargeRate_Manufactured_Tobacco:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_IvaRetailSurchargeRate_Manufactured_Tobacco:
  # Art. 161.4.º: «Labores del Tabaco, el 1,75 por ciento» → 1,75 / 100 = 0,0175.
  definition result.rate_class equals ManufacturedTobacco
  assertion result.surcharge_rate = 0.0175
```

### 2.1 Por qué no hay `u-0.01` ni `u+0.01` del tipo

Los cuatro umbrales del ticket —5,2 %, 1,4 %, 0,50 % y 1,75 %— no son importes ni edades, sino los
valores **exactos** que el art. 161 asigna a cada clase, y la enumeración congelada es cerrada: no
existe una clase «5,1 por ciento» ni «5,3 por ciento» a la que el módulo pueda responder, porque el
precepto no tiene tramos que se puedan acercar. Un caso con una fracción inventada no probaría el
art. 161, probaría una clase que la ley no crea. La frontera continua de este ticket está en el
céntimo de cuota que cada tipo produce sobre la base, y se prueba en §5 con los tres literales
`$u-0.01`, `$u` y `$u+0.01` de cada tipo. Los porcentajes se asertan además en su valor exacto, que
es la única lectura que el BOE admite.

## 3. `IvaRetailSurchargeAmount` — la cuota del art. 161 sobre una base redonda

Cuota = base × tipo, con el producto exacto escrito al lado. Base de `$1,000.00`, el mismo importe
para las cuatro clases, de modo que la única variable sea el tipo.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_General:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_General:
  # 1.000,00 × 0,052 = 52,00 exactos: no hay fracción de céntimo que redondear.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $52.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_One:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_One:
  # 1.000,00 × 0,014 = 14,00 exactos.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $14.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_Two:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_Two:
  # 1.000,00 × 0,005 = 5,00 exactos: el 0,5 por ciento con dos decimales en fracción.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $5.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco:
  # 1.000,00 × 0,0175 = 17,50 exactos.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $17.50
```

## 4. `IvaRetailSurchargeAmount` — una base con fracción de céntimo

La base del art. 160 es la del Impuesto y llega con céntimos, no con euros redondos. `$123.45` es
el caso que obliga a redondear una sola vez en cada tipo.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_General_Fractional_Base:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_General_Fractional_Base:
  # 123,45 × 0,052 = 6,4194 → 6,42 al céntimo más próximo.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $6.42

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_One_Fractional_Base:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_One_Fractional_Base:
  # 123,45 × 0,014 = 1,7283 → 1,73 al céntimo más próximo.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $1.73

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_Two_Fractional_Base:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Goods_Under_Article_91_Two_Fractional_Base:
  # 123,45 × 0,005 = 0,61725 → 0,62 al céntimo más próximo.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $0.62

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Fractional_Base:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Fractional_Base:
  # 123,45 × 0,0175 = 2,160375 → 2,16 al céntimo más próximo.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $2.16
```

## 5. Las fronteras de cada tipo: de `$0.00` a `$0.01` de cuota

El único punto donde un céntimo más de base cambia la cuota es el paso de `$0.00` a `$0.01`, y el
punto exacto depende del tipo. Para cada uno se toma el umbral `u` —la base más pequeña cuya cuota
ya es un céntimo— y se prueban los tres literales `$u-0.01`, `$u` y `$u+0.01`. La base `$0.00` y la
base `$0.01` cierran el tramo inferior.

### 5.1 Base `$0.00` y base `$0.01` del umbral `$0`

Regla de fronteras de la casa: `$0` se prueba en `$0` y en `$0.01`; el punto inferior sería un
importe negativo, que no es una base liquidable y se reserva para §6.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_Zero_Base_General:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Zero_Base_General:
  # 0,00 × 0,052 = 0,00: sin base no hay recargo que repercutir.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Zero_Base_Manufactured_Tobacco:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Zero_Base_Manufactured_Tobacco:
  # 0,00 × 0,0175 = 0,00: el tipo más alto tampoco genera cuota sobre base nula.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_One_Cent_Base_General:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_One_Cent_Base_General:
  # 0,01 × 0,052 = 0,00052 → 0,00 al céntimo más próximo.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.01
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_One_Cent_Base_Manufactured_Tobacco:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_One_Cent_Base_Manufactured_Tobacco:
  # 0,01 × 0,0175 = 0,000175 → 0,00: el céntimo de base no llega a medio céntimo de cuota.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.01
  assertion result.surcharge_amount = $0.00
```

### 5.2 Art. 161.1.º (5,2 %): umbral `$0.10`

`0,10 × 0,052 = 0,0052`, el primer céntimo; `0,09 × 0,052 = 0,00468` se queda por debajo y
`0,11 × 0,052 = 0,00572` por encima.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_General_Threshold_Below:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_General_Threshold_Below:
  # $0.09 × 0,052 = 0,00468 → $0.00.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.09
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_General_Threshold:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_General_Threshold:
  # $0.10 × 0,052 = 0,0052 → $0.01.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.10
  assertion result.surcharge_amount = $0.01

#[test]
declaration scope Test_IvaRetailSurchargeAmount_General_Threshold_Above:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_General_Threshold_Above:
  # $0.11 × 0,052 = 0,00572 → $0.01.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.11
  assertion result.surcharge_amount = $0.01
```

### 5.3 Art. 161.2.º (1,4 %): umbral `$0.36`

`0,36 × 0,014 = 0,00504`, el primer céntimo; `0,35 × 0,014 = 0,0049` y `0,37 × 0,014 = 0,00518`.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_Article_91_One_Threshold_Below:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Article_91_One_Threshold_Below:
  # $0.35 × 0,014 = 0,0049 → $0.00.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $0.35
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Article_91_One_Threshold:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Article_91_One_Threshold:
  # $0.36 × 0,014 = 0,00504 → $0.01.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $0.36
  assertion result.surcharge_amount = $0.01

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Article_91_One_Threshold_Above:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Article_91_One_Threshold_Above:
  # $0.37 × 0,014 = 0,00518 → $0.01.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $0.37
  assertion result.surcharge_amount = $0.01
```

### 5.4 Art. 161.3.º (0,50 %): umbral `$1.00` y el empate exacto

`1,00 × 0,005 = 0,005` cae **justo** en medio céntimo: es el único empate de los cuatro tipos. El
BOE no dice cómo se resuelve —el art. 161 solo da el porcentaje—, y la convención de la casa lo
cierra alejándose de cero, mitad al alza (ADR 003 §3.d.1; `src/core/fiscal_types.catala_en.md`
§4.2), de modo que la cuota es `$0.01`. `0,99 × 0,005 = 0,00495` y `1,01 × 0,005 = 0,00505` rodean
el umbral.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_Article_91_Two_Threshold_Below:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Article_91_Two_Threshold_Below:
  # $0.99 × 0,005 = 0,00495 → $0.00.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $0.99
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Article_91_Two_Threshold_Tie:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Article_91_Two_Threshold_Tie:
  # $1.00 × 0,005 = 0,005 exactos → $0.01 (mitad al alza, fiscal_types §4.2).
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $1.00
  assertion result.surcharge_amount = $0.01

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Article_91_Two_Threshold_Above:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Article_91_Two_Threshold_Above:
  # $1.01 × 0,005 = 0,00505 → $0.01.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $1.01
  assertion result.surcharge_amount = $0.01
```

### 5.5 Art. 161.4.º (1,75 %): umbral `$0.29`

`0,29 × 0,0175 = 0,005075`, el primer céntimo; `0,28 × 0,0175 = 0,0049` y `0,30 × 0,0175 = 0,00525`.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Threshold_Below:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Threshold_Below:
  # $0.28 × 0,0175 = 0,0049 → $0.00.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.28
  assertion result.surcharge_amount = $0.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Threshold:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Threshold:
  # $0.29 × 0,0175 = 0,005075 → $0.01.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.29
  assertion result.surcharge_amount = $0.01

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Threshold_Above:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Manufactured_Tobacco_Threshold_Above:
  # $0.30 × 0,0175 = 0,00525 → $0.01.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.30
  assertion result.surcharge_amount = $0.01
```

## 6. `IvaRetailSurchargeAmount` — la clase de entrada `negative_money`

`negative_money` es la única clase de borde que declara el ticket, y llega por la base: el art. 160
toma la base del Impuesto, y el Impuesto la admite negativa en las rectificaciones de una operación
ya repercutida. Ni el art. 161 ni el art. 162 contienen cláusula de no negatividad —no dicen «no
podrá ser negativo», ni «sin que pueda resultar negativa», ni «en todo caso será cero»—, y ADR 003
§4.1 manda acotar solo donde la ley lo dice; su suelo `$0` está limitado por su propio texto a las
deducciones **en cuota**, que minoran una cuota ya devengada, y este recargo no lo es: es una cuota
repercutida al adquirente. Por tanto la base negativa **conserva su signo** (ADR 023 §2) y la cuota
sale con el mismo signo, redondeando alejándose de cero.

```catala
#[test]
declaration scope Test_IvaRetailSurchargeAmount_Negative_Base_General:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Negative_Base_General:
  # −1.000,00 × 0,052 = −52,00 exactos: la rectificación conserva el signo de la base.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals -$1,000.00
  assertion result.surcharge_amount = -$52.00

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Negative_Base_Article_91_One:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Negative_Base_Article_91_One:
  # −123,45 × 0,014 = −1,7283 → −1,73 alejándose de cero.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals -$123.45
  assertion result.surcharge_amount = -$1.73

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Negative_Base_Article_91_Two_Tie:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Negative_Base_Article_91_Two_Tie:
  # −1,00 × 0,005 = −0,005 exactos → −0,01 (mitad al alza en valor absoluto, fiscal_types §4.2).
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals -$1.00
  assertion result.surcharge_amount = -$0.01

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Negative_Base_Manufactured_Tobacco:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Negative_Base_Manufactured_Tobacco:
  # −1.000,00 × 0,0175 = −17,50 exactos.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals -$1,000.00
  assertion result.surcharge_amount = -$17.50

#[test]
declaration scope Test_IvaRetailSurchargeAmount_Negative_Cent_Base_General:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_IvaRetailSurchargeAmount_Negative_Cent_Base_General:
  # −0,10 × 0,052 = −0,0052 → −0,01: el céntimo de base ya supera medio céntimo en valor absoluto.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals -$0.10
  assertion result.surcharge_amount = -$0.01
```

## 7. Lo que este ticket no prueba (y por qué)

1. **No hay escala ni columna «cuota íntegra».** El art. 161 es una lista de cuatro porcentajes
   asignados a clases de entregas; no tiene tramos, límites ni cuota acumulada que contrastar con el
   cuadro del BOE, así que la regla del ADR 003 §1.2 —el límite pertenece al tramo inferior y la
   «cuota íntegra» cierra la comprobación— no tiene objeto aquí. La cuota del recargo es un producto
   único sobre la base del art. 160, no una escala.
2. **No hay cadena de excepciones que probar.** El art. 161 no tiene un apartado que prevalezca
   sobre otro con `label`/`exception`: sus cuatro apartados describen clases **excluyentes** de
   entrega, y cuál concurre lo declara el llamador al elegir el constructor de la enumeración (ADR
   015 §6). El art. 161.1.º no es una excepción de los demás, es el tipo «con carácter general» que
   cierra el sistema. Por eso este fichero no prueba ningún orden de prelación: no hay ninguno que
   el módulo resuelva. La duda de si las labores del tabaco que además cayeran en el art. 91.uno
   o .dos deben llevar el 1,75 por ciento del apartado 4.º se deja en el cierre, porque el módulo no
   la decide.
3. **No hay divisor ni prorrateo.** El tipo es una constante y la base entra ya calculada: no hay
   cociente, ni titularidad, ni fracción en `[0, 1]` que acotar, así que no procede la evidencia
   `zero_divisor` ni la acotación del ADR 003 §3.e.2 más allá de que el tipo sea una fracción.
4. **No hay fecha que probar.** Ninguno de los dos *scopes* declarados recibe una fecha ni un
   período: el art. 162 manda liquidar e ingresar el recargo «conjuntamente con el Impuesto» y
   «ajustándose a la mismas normas establecidas para la exacción de dicho impuesto», pero el
   calendario, el modelo y el plazo son del llamador. Por eso este fichero no puede aportar la
   evidencia `boundary_dates` —no hay campo donde ponerla— y el ticket no la declara entre sus
   clases de entrada.
5. **Las listas de bienes del art. 91 no se prueban.** Qué entrega cae en el apartado uno y cuál en
   el dos lo fija el núcleo del Impuesto —el ticket `W4-IVR-07` consume la clase con `from: null` y
   `status: "pending"` (ADR 015 §6)—, y la tabla del art. 91 no forma parte del texto fijado de este
   ticket.
6. **El `internal` `applicable_surcharge_rate` no se aserta** (§1.6): Catala no lo expone fuera del
   `scope`, de modo que su valor se comprueba por el tipo publicado en §2 y por la cuota de §3 a §6.
