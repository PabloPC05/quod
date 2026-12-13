> Using Iva_retail_surcharge_subjection

# Tests (Oracle) — W4-IVR-06 Recargo de equivalencia: operaciones sujetas, supuestos de no aplicación y base imponible

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
el razonamiento escrito al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Fuentes fijadas:

1. LIVA: `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
   `0867881142a53c353d9a33b19995bfa3eec1d349`), art. 156 (líneas 5573-5581), art. 157 (5583-5593),
   art. 158 (5595-5601) y art. 160 (5607-5609).
2. RIVA: `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
   `4e90a689cede4a4fd9acced448678cc731698503`), art. 59, apartado 2 (líneas 2280-2322).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`61753bed24e245d20e40698d507da7cde9f42a89beeac51b39cec88b1148db96`. El único *scope* del ticket es
`IvaRetailSurchargeSubjection` —ocho entradas y dos salidas, `surcharge_applies` y
`surcharge_taxable_base`— y todos los escenarios de este fichero se declaran con el prefijo
`Test_Oracle_Iva_Retail_Surcharge_Subjection_`, que es el prefijo de este ticket y de ningún otro.

## 0. Texto de los artículos (cita literal)

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 5573-5581:

```text
###### Artículo 156. Recargo de equivalencia.

El recargo de equivalencia se exigirá en las siguientes operaciones que estén sujetas y no exentas del Impuesto sobre el Valor Añadido:

1.º Las entregas de bienes muebles o semovientes que los empresarios efectúen a comerciantes minoristas que no sean sociedades mercantiles.

2.º Las adquisiciones intracomunitarias o importaciones de bienes realizadas por los comerciantes a que se refiere el número anterior.

3.º Las adquisiciones de bienes realizadas por los citados comerciantes a que se refiere el artículo 84, apartado uno, número 2.º de esta Ley.
```

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 5583-5593:

```text
###### Artículo 157. Supuestos de no aplicación del recargo de equivalencia.

Se exceptúan de lo dispuesto en el artículo anterior las siguientes operaciones:

1.º Las entregas efectuadas a comerciantes que acrediten, en la forma que reglamentariamente se determine, no estar sometidos al régimen especial del recargo de equivalencia.

2.º Las entregas efectuadas por los sujetos pasivos acogidos al régimen especial de la agricultura, ganadería y pesca con sujeción a las normas que regulan dicho régimen especial.

3.º Las entregas, adquisiciones intracomunitarias e importaciones de bienes de cualquier naturaleza que no sean objeto de comercio por el adquirente.

4.º Las operaciones del número anterior relativas a artículos excluidos de la aplicación del régimen especial del recargo de equivalencia.
```

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 5595-5601:

```text
###### Artículo 158. Sujetos pasivos del recargo de equivalencia.

Estarán obligados al pago del recargo de equivalencia:

1.º Los sujetos pasivos del impuesto que efectúen las entregas sometidas al mismo.

2.º Los propios comerciantes sometidos a este régimen especial en las adquisiciones intracomunitarias de bienes e importaciones que efectúen, así como en los supuestos contemplados en el artículo 84, apartado uno, número 2.º de esta Ley.
```

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 5607-5609:

```text
###### Artículo 160. Base imponible.

La base imponible del recargo de equivalencia será la misma que resulte para el Impuesto sobre el Valor Añadido.
```

`sources/liva_37_1992/2026/BOE-A-1992-28925.md`, líneas 2280-2322, la lista del apartado 2 del
art. 59 RIVA (los quince artículos o productos excluidos y las dos excepciones de las letras 5.ª y
6.ª), que la enumeración congelada `IvaRetailSurchargeExcludedProductClass` transcribe:

```text
2\. En ningún caso será de aplicación este régimen especial en relación con los siguientes artículos o productos:

1.º Vehículos accionados a motor para circular por carretera y sus remolques.

2.º Embarcaciones y buques.

3.º Aviones, avionetas, veleros y demás aeronaves.

4.º Accesorios y piezas de recambio de los medios de transporte comprendidos en los números anteriores.

5.º Joyas, alhajas, piedras preciosas, perlas naturales o cultivadas, objetos elaborados total o parcialmente con oro o platino, así como la bisutería fina que contenga piedras preciosas, perlas naturales o los referidos metales, aunque sea en forma de bañado o chapado.

A los efectos de este Impuesto se considerarán piedras preciosas, exclusivamente, el diamante, el rubí, el zafiro, la esmeralda, el aguamarina, el ópalo y la turquesa.

Se exceptúan de lo dispuesto en este número:

a) Los objetos que contengan oro o platino en forma de bañado o chapado con un espesor inferior a 35 micras.

b) Los damasquinados.

6.º Prendas de vestir o de adorno personal confeccionadas con pieles de carácter suntuario.

A estos efectos se consideran de carácter suntuario las pieles sin depilar de armiño, astrakanes, breistchwaz, burunduky, castor, cibelina, cibelina china, cibeta, chinchillas, chinchillonas, garduñas, gato lince, ginetas, glotón, guepardo, jaguar, león, leopardo nevado, lince, lobo, martas, martas Canadá, martas Japón, muflón, nutria de mar, nutria kanchaska, ocelote, osos, panda, pantera, pekan, pisshiki, platipus, tigre, turones, vicuña, visones, zorro azul, zorro blanco, zorro cruzado, zorro plateado y zorro shadow.

Se exceptúan de lo dispuesto en este número los bolsos, carteras y objetos similares así como las prendas confeccionadas exclusivamente con retales o desperdicios, cabezas, patas, colas, recortes, etc., o con pieles corrientes o de imitación.

7.º Los objetos de arte originales, antigüedades y objetos de colección definidos en el artículo 136 de la Ley del Impuesto.

8.º Los bienes que hayan sido utilizados por el sujeto pasivo transmitente o por terceros con anterioridad a su transmisión.

9.º Los aparatos para la avicultura y apicultura, así como sus accesorios.

10.º Los productos petrolíferos cuya fabricación, importación o venta esté sujeta a los Impuestos Especiales.

11.º Maquinaria de uso industrial.

12.º Materiales y artículos para la construcción de edificaciones o urbanizaciones.

13.º Minerales, excepto el carbón.

14.º Hierros, aceros y demás metales y sus aleaciones, no manufacturados.

15.º El oro de inversión definido en el artículo 140 de la Ley del Impuesto.
```

## 1. Contrato de lectura

Los escenarios parten de la situación base que describe el art. 156: una entrega de bienes muebles
efectuada por un empresario a un comerciante minorista que no es sociedad mercantil, sujeta y no exenta
del Impuesto, de un producto que es objeto de comercio del adquirente y que no está en la lista del art.
59.2 RIVA.

| Entrada | Valor base | Precepto |
| :--- | :--- | :--- |
| `operation_class` | `DeliveryToRetailTraderThatIsNotAMerchantCompany` | art. 156.1.º |
| `operation_is_subject_and_not_exempt_from_vat` | `true` | art. 156, párrafo primero |
| `buyer_is_a_retail_trader_that_is_not_a_merchant_company` | `true` | art. 156.1.º, 2.º y 3.º |
| `buyer_accredits_not_being_under_the_retail_surcharge_regime` | `false` | art. 157.1.º |
| `seller_is_under_the_agriculture_regime` | `false` | art. 157.2.º |
| `goods_are_not_the_object_of_the_buyer_trade` | `false` | art. 157.3.º |
| `excluded_product_class` | `Absent` | art. 157.4.º; RIVA 59.2 |
| `vat_taxable_base_of_the_operation` | el importe del caso | art. 160 |

La situación base espera `surcharge_applies = true` y `surcharge_taxable_base` igual a la base del
Impuesto.

### 1.1 La sujeción del art. 156 es una conjunción de tres requisitos

El párrafo primero del art. 156 no enumera por sí solo las operaciones sujetas: exige que sean
operaciones «que estén sujetas y no exentas del Impuesto sobre el Valor Añadido». La enumeración de los
números 1.º a 3.º dice **cuáles** operaciones, y la oración principal añade la condición de que la
operación esté sujeta y no exenta del Impuesto. De ahí que `surcharge_applies` exija, además de la clase
de operación, el booleano `operation_is_subject_and_not_exempt_from_vat`: una operación de la clase 1.ª
exenta del Impuesto no lleva recargo, porque el recargo es un recargo **sobre** una cuota del Impuesto
(art. 161) y sin cuota repercutida no hay nada que recargar.

Los números 2.º y 3.º remiten al sujeto del número 1.º con la fórmula «los comerciantes a que se refiere
el número anterior» y «los citados comerciantes». Es la misma condición subjetiva —comerciante minorista
que no sea sociedad mercantil—, y por eso la entrada
`buyer_is_a_retail_trader_that_is_not_a_merchant_company` condiciona las tres clases y no solo la
primera. El art. 158, que cierra la lectura, confirma que en las adquisiciones intracomunitarias,
importaciones e inversión del sujeto pasivo el obligado es «[l]os propios comerciantes sometidos a este
régimen especial».

Las cuatro variantes de `IvaRetailSurchargeOperationClass` son las tres del art. 156 con el número 2.º
desdoblado, porque el texto enumera dos hechos distintos —«adquisiciones intracomunitarias o
importaciones»— que la enumeración recoge por separado y que se prueban por separado (§4.1).

### 1.2 Los cuatro supuestos del art. 157, encadenados en el orden del precepto

El art. 157 empieza con «Se exceptúan de lo dispuesto en el artículo anterior las siguientes
operaciones»: cada uno de sus cuatro números es una excepción a la regla general del art. 156, no una
condición más de ella. Ninguno se modela aquí como condición negativa de la regla general: los cuatro
son hechos del llamador y la salida es un booleano, así que la comprobación es que **cada uno de los
cuatro, por separado, deja `surcharge_applies` en `false`** desde la situación base que lo pondría en
`true`, y que **los cuatro a la vez** también, sin que la concurrencia de excepciones produzca un
`Conflict` (dos excepciones legales que concurren no se anulan entre sí: `AGENTS.md` §1.2).

- **157.1.º** — entregas a comerciantes que acrediten no estar sometidos al régimen. Prevalece sobre el
  número 1.º del art. 156: la entrega se hizo a un comerciante minorista que no es sociedad mercantil,
  pero ese comerciante acredita no estar en el régimen, y entonces no hay recargo.
- **157.2.º** — entregas efectuadas por sujetos pasivos acogidos al régimen especial de la agricultura,
  ganadería y pesca. Es una condición del **vendedor**, y por eso la entrada se llama
  `seller_is_under_the_agriculture_regime`.
- **157.3.º** — bienes «que no sean objeto de comercio por el adquirente». Es el reverso del ámbito del
  art. 148 y del art. 59.1 RIVA: el régimen especial existe para quien comercializa al por menor lo que
  compra; un bien que el adquirente no comercializa queda fuera.
- **157.4.º** — «[l]as operaciones del número anterior relativas a artículos excluidos de la aplicación
  del régimen especial». El número anterior es el 3.º, y remite a la lista del art. 59.2 RIVA, que abre
  con «En ningún caso será de aplicación este régimen especial en relación con los siguientes artículos
  o productos». La lectura que este fichero ejercita es la del RIVA —el producto excluido decae el
  recargo por sí mismo— y la tensión con la letra del 157.4.º queda registrada como duda D-3 (§6).

### 1.3 La base del art. 160 es la del Impuesto, sin reconstruirla

«La base imponible del recargo de equivalencia será la misma que resulte para el Impuesto sobre el Valor
Añadido». El *scope* recibe `vat_taxable_base_of_the_operation` del núcleo del IVA (ADR 015 §6: la base
es del núcleo, `consumes` con `from: null`, y el régimen especial no la reconstruye) y la devuelve tal
cual. Consecuencias que se prueban aquí, y solo estas:

1. **No hay aritmética, luego no hay redondeo.** La única operación del precepto es una identidad, así
   que la regla de redondeo único (ADR 003 §3.d) no se activa en este ticket y ningún valor esperado
   depende de un céntimo de redondeo. La cuota y sus tipos son del ticket `W4-IVR-07` (art. 161).
2. **La base conserva su signo.** Art. 160 no admite minoración alguna y el suelo de `$0` del ADR 003
   §4.1 opera sobre deducciones en cuota y sobre cada sumando de una base, no sobre la base del Impuesto,
   que es un importe legal recibido: un importe negativo llega negativo a la salida (ADR 023 §2).
3. **Una base nula no cambia la sujeción.** Que la base sea `$0.00` significa que la operación no genera
   cuota del recargo, no que la operación no esté sujeta: la sujeción la fija el art. 156 con la clase de
   operación, la condición subjetiva y la no exención, y ninguna de las tres mira el importe. La
   comparación con el umbral `$0` del ticket es por tanto de la base, no de la sujeción.
4. **La base no se declara cuando el recargo no se aplica.** El art. 160 describe la base «del recargo de
   equivalencia»; si el art. 157 excluye la operación, el texto no dice cuál es el valor de la salida y
   la spec congelada tampoco. Este fichero no fija ahí ningún valor esperado (duda D-1, §6) y solo
   contrasta `surcharge_applies`.

### 1.4 Lo que este ticket no tiene

No hay escala de impuesto ni tramos: la escala del recargo es la del art. 161 (tipos del 1,4 y del 0,50
por ciento), que es del ticket `W4-IVR-07`. No hay porcentajes que prorrateen, ni cuotas de titularidad,
ni divisores que blindar (`zero_divisor_fields: []` en el backlog), ni fechas de ningún tipo: la
comprobación de la columna «cuota íntegra» del cuadro del BOE no aplica a este *scope*.

## 2. Cálculo a mano de cada valor esperado

La salida `surcharge_applies` es booleana y se deduce de la conjunción del §1.1 menos las excepciones del
§1.2; la salida `surcharge_taxable_base` es la base del Impuesto del art. 160, copiada sin operar.

### 2.1 Sujeción por clase de operación

| Clase de operación | Precepto | Condición subjetiva | Sujeta y no exenta | Esperado |
| :--- | :--- | :--- | :--- | :--- |
| `DeliveryToRetailTraderThatIsNotAMerchantCompany` | art. 156.1.º | `true` | `true` | `surcharge_applies = true` |
| `IntraCommunityAcquisitionByRetailTrader` | art. 156.2.º | `true` | `true` | `true` |
| `ImportationByRetailTrader` | art. 156.2.º | `true` | `true` | `true` |
| `AcquisitionUnderReverseChargeByRetailTrader` | art. 156.3.º | `true` | `true` | `true` |
| cualquiera | art. 156, párrafo primero | `true` | `false` | `false` (no hay cuota que recargar) |
| cualquiera | art. 156.1.º a 3.º | `false` | `true` | `false` (no es «comerciante minorista que no sea sociedad mercantil») |

### 2.2 Base del art. 160 en los escenarios que sí están sujetos

| Base del Impuesto | Cadena del art. 160 | `surcharge_taxable_base` |
| ---: | :--- | ---: |
| 1.000,00 | base del recargo = base del Impuesto; sin operar | $1,000.00 |
| 0,00 | ídem | $0.00 |
| 0,01 | ídem | $0.01 |
| −0,01 | ídem; el signo se conserva (ADR 023 §2) | -$0.01 |
| −1.234,56 | ídem; el signo se conserva (ADR 023 §2) | -$1,234.56 |
| 2.500,50 | ídem | $2,500.50 |
| 750,25 | ídem | $750.25 |
| 3.000,00 | ídem | $3,000.00 |
| 85.000,00 | ídem; la base **no** se minora ni se recalcula | $85,000.00 |

Ninguna fila lleva producto ni división: el valor esperado es el importe de entrada, y por eso la
coincidencia al céntimo es exacta y no depende de redondeo alguno.

## 3. Fronteras y clases de entrada

### 3.1 Los umbrales del ticket

El backlog declara un solo umbral, `$0`, con su artículo: art. 160. `check_boundaries.py` exige para
`$0` los literales `$0` y `$0.01` —el punto inferior sería un importe negativo— y este fichero añade los
dos negativos del art. 160 y del ADR 023 §2.

| Umbral | `u - 0.01` | `u` | `u + 0.01` |
| :--- | :--- | :--- | :--- |
| $0 (art. 160) | -$0.01 → sujeta, base -$0.01 (§4.1, caso `delivery_base_minus_0_01`) | $0.00 → sujeta, base $0.00 (§4.1) | $0.01 → sujeta, base $0.01 (§4.1) |

### 3.2 Las clases de entrada declaradas

El ticket declara una sola clase, `negative_money` (`edge_classes_strict: true`).

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada) | `vat_taxable_base_of_the_operation` a `-$0.01` y a `-$1,234.56`: la base del art. 160 conserva su signo y la sujeción no cambia |
| `zero_divisor` (no declarada) | no aplica: el *scope* no divide por ningún campo y `zero_divisor_fields` está vacío en el backlog |
| `empty_and_singleton_list` (no declarada) | no aplica: ninguna entrada del ticket es una lista (`excluded_product_class` es un `optional` de enumeración, no una lista) |
| `boundary_dates` (no declarada) | no aplica: ninguna entrada del ticket es una fecha |

## 4. Casos

Cada caso es un escenario independiente: se fijan las ocho entradas y se contrastan las dos salidas.

### 4.1 Art. 156 — operaciones sujetas, y la base del art. 160

```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_1000_00:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_1000_00:
  # Art. 156, párrafo primero y número 1.º: entrega de bienes muebles por un empresario a un
  # comerciante minorista que no es sociedad mercantil, sujeta y no exenta del Impuesto.
  # Art. 160: la base del recargo es la del Impuesto, 1.000,00, sin operar.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_85000_00:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_85000_00:
  # Art. 160: la base del recargo es la del Impuesto, no una fracción ni una base minorada. Un
  # importe grande descarta cualquier reconstrucción o recálculo de la base dentro del *scope*.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $85,000.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $85,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_0_00:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_0_00:
  # Frontera u del umbral $0 del art. 160: una base nula no genera cuota del recargo, pero la
  # sujeción la fijan el art. 156 y la clase de operación, no el importe. Sigue sujeta con base 0,00.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_0_01:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_0_01:
  # Frontera u + 0.01 del umbral $0: un céntimo de base, misma sujeción y base copiada del art. 160.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $0.01
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_minus_0_01:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_minus_0_01:
  # Frontera u - 0.01 del umbral $0, que en dinero es un importe negativo (ADR 003 §4.1): la base
  # del art. 160 es un importe legal recibido y conserva su signo (ADR 023 §2). La sujeción no
  # depende del importe, así que sigue sujeta.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals -$0.01
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = -$0.01
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_negative_1234_56:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_base_negative_1234_56:
  # Clase de entrada negative_money: un importe negativo literal grande tampoco se acota al suelo
  # $0, porque el suelo del ADR 003 §4.1 no alcanza a la base del Impuesto que copia el art. 160.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals -$1,234.56
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = -$1,234.56
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_acquisition_2500_50:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_acquisition_2500_50:
  # Art. 156.2.º: adquisición intracomunitaria de bienes realizada por el comerciante minorista del
  # número anterior. Art. 158.2.º: el obligado es ese mismo comerciante. Art. 160: base 2.500,50.
  definition result.operation_class equals IntraCommunityAcquisitionByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $2,500.50
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $2,500.50
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_importation_750_25:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_importation_750_25:
  # Art. 156.2.º, segundo hecho de la enumeración: importación de bienes por el comerciante
  # minorista. Art. 160: base 750,25, copiada sin operar.
  definition result.operation_class equals ImportationByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $750.25
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $750.25
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_reverse_charge_3000_00:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_reverse_charge_3000_00:
  # Art. 156.3.º: adquisición por los citados comerciantes del supuesto del art. 84.uno.2.º. La
  # sujeción del recargo es independiente de quién sea el sujeto pasivo del Impuesto (art. 158.2.º).
  definition result.operation_class equals AcquisitionUnderReverseChargeByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $3,000.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_not_subject_or_exempt:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_not_subject_or_exempt:
  # Art. 156, párrafo primero: el recargo se exige en las operaciones «que estén sujetas y no exentas
  # del Impuesto». Si la entrega de la clase 1.ª está exenta, no hay recargo que exigir.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals false
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_not_subject:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_not_subject:
  # La condición de no exención del párrafo primero del art. 156 no distingue entre los tres números.
  definition result.operation_class equals IntraCommunityAcquisitionByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals false
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $2,500.50
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_buyer_is_merchant_company:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_buyer_is_merchant_company:
  # Art. 156.1.º: las entregas sometidas son las que se efectúan «a comerciantes minoristas que no
  # sean sociedades mercantiles». Un adquirente que sí es sociedad mercantil queda fuera del recargo.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals false
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_buyer_not_retail_trader:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_buyer_not_retail_trader:
  # Art. 156.2.º remite a «los comerciantes a que se refiere el número anterior»: la adquisición
  # intracomunitaria solo lleva recargo si el adquirente es el comerciante minorista del número 1.º.
  definition result.operation_class equals IntraCommunityAcquisitionByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals false
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $2,500.50
  assertion result.surcharge_applies = false
```

### 4.2 Art. 157 — los cuatro supuestos de no aplicación

```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_buyer_accredits_not_under_regime:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_buyer_accredits_not_under_regime:
  # Art. 157.1.º, primera excepción, que prevalece sobre el número 1.º del art. 156: la entrega se
  # hizo a un comerciante minorista que no es sociedad mercantil, pero acredita no estar sometido al
  # régimen especial, así que el recargo no se exige.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals true
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_buyer_accredits_not_under_regime:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_intracommunity_buyer_accredits_not_under_regime:
  # Art. 157.1.º sobre la adquisición intracomunitaria. El mismo hecho —el adquirente acredita no
  # estar sometido al régimen— descarta también la condición subjetiva del art. 156.2.º, que remite a
  # los comerciantes del número 1.º, sometidos al régimen especial.
  definition result.operation_class equals IntraCommunityAcquisitionByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals true
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $2,500.50
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_seller_agriculture_regime:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_seller_agriculture_regime:
  # Art. 157.2.º: las entregas efectuadas por sujetos pasivos acogidos al régimen especial de la
  # agricultura, ganadería y pesca no llevan recargo. La condición es del vendedor, no del adquirente.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals true
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_goods_not_object_of_trade:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_goods_not_object_of_trade:
  # Art. 157.3.º: quedan exceptuadas las entregas, adquisiciones intracomunitarias e importaciones
  # «de bienes de cualquier naturaleza que no sean objeto de comercio por el adquirente». El bien
  # entra en el patrimonio del comerciante, pero no para venderlo al por menor.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals true
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_vessels:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_vessels:
  # Art. 157.4.º con el número 2.º del art. 59.2 RIVA: las embarcaciones y buques no están nunca
  # sometidos al régimen especial. El bien sí es objeto de comercio del adquirente, para que el caso
  # discrimine la exclusión por producto de la del art. 157.3.º.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Present content VesselsAndShips
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_investment_gold:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_investment_gold:
  # Art. 157.4.º con el número 15.º del art. 59.2 RIVA: «El oro de inversión definido en el artículo
  # 140 de la Ley del Impuesto» está excluido del régimen especial.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Present content InvestmentGold
  definition result.vat_taxable_base_of_the_operation equals $3,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_luxury_fur:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_luxury_fur:
  # Art. 157.4.º con el número 6.º del art. 59.2 RIVA: prendas confeccionadas con pieles de carácter
  # suntuario. Las excepciones de la letra 6.ª (retales, pieles corrientes o de imitación) son hechos
  # del llamador que deciden la variante, no un matiz que el *scope* tenga que resolver.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Present content LuxuryFurGarments
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_motor_vehicles_not_object_of_trade:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_excluded_motor_vehicles_not_object_of_trade:
  # Art. 157.4.º en su lectura literal: son las operaciones del número anterior (las del 157.3.º) las
  # que quedan exceptuadas cuando recaen sobre artículos excluidos. Aquí concurren los dos hechos —el
  # bien no es objeto de comercio y es un vehículo del número 1.º del art. 59.2 RIVA— y la operación
  # no lleva recargo por ninguna de las dos vías.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals true
  definition result.excluded_product_class equals Present content MotorVehiclesAndTrailers
  definition result.vat_taxable_base_of_the_operation equals $12,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_all_four_exceptions:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_all_four_exceptions:
  # Los cuatro supuestos del art. 157 a la vez sobre una operación que sería la de la regla general
  # del art. 156.1.º. Las excepciones legales concurren: ninguna anula a otra y el resultado es el
  # mismo que el de cada una por separado, sin conflicto (AGENTS.md §1.2).
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals true
  definition result.seller_is_under_the_agriculture_regime equals true
  definition result.goods_are_not_the_object_of_the_buyer_trade equals true
  definition result.excluded_product_class equals Present content IndustrialMachinery
  definition result.vat_taxable_base_of_the_operation equals $5,000.00
  assertion result.surcharge_applies = false
```
```catala
#[test]
declaration scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_exception_over_zero_base:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_Oracle_Iva_Retail_Surcharge_Subjection_delivery_exception_over_zero_base:
  # La excepción del art. 157.1.º no depende del importe: con base nula la operación sigue sin llevar
  # recargo porque el adquirente acredita no estar sometido al régimen, y no porque la base sea 0,00.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals true
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_applies = false
```

## 5. Recuento de la cobertura

| Requisito | Casos |
| :--- | :--- |
| Las cuatro clases de operación del art. 156 | `delivery_base_1000_00`, `intracommunity_acquisition_2500_50`, `importation_750_25`, `reverse_charge_3000_00` |
| La no exención del párrafo primero del art. 156 | `delivery_not_subject_or_exempt`, `intracommunity_not_subject` |
| La condición subjetiva del art. 156.1.º a 3.º | `delivery_buyer_is_merchant_company`, `intracommunity_buyer_not_retail_trader` |
| Los cuatro supuestos del art. 157, uno a uno | `delivery_buyer_accredits_not_under_regime` (1.º), `delivery_seller_agriculture_regime` (2.º), `delivery_goods_not_object_of_trade` (3.º), `delivery_excluded_vessels` (4.º) |
| La concurrencia de excepciones | `delivery_all_four_exceptions`, `delivery_excluded_motor_vehicles_not_object_of_trade` |
| La base del art. 160, identidad | los nueve escenarios sujetos |
| Fronteras de `$0` (`-$0.01`, `$0.00`, `$0.01`) | `delivery_base_minus_0_01`, `delivery_base_0_00`, `delivery_base_0_01` |
| `negative_money` | `delivery_base_minus_0_01`, `delivery_base_negative_1234_56` |
| Escala y cuota íntegra del BOE | no aplica: la escala del recargo es el art. 161 (`W4-IVR-07`) |

## 6. Dudas que este fichero no resuelve

- **D-1. La base cuando el recargo no se aplica.** El art. 160 define la base «del recargo de
  equivalencia». Si la operación está exceptuada por el art. 157, el texto no dice qué valor toma la
  salida `surcharge_taxable_base` y la `catala-metadata` congelada tampoco. Dos lecturas son
  defendibles: devolver la base del Impuesto, porque el art. 160 no condiciona la identidad a la
  sujeción, o devolver `$0.00`, porque no hay base de un recargo inexistente. Este fichero no fija
  valor esperado en esos escenarios y lo escala a la auditoría.
- **D-2. El alcance subjetivo de los números 2.º y 3.º del art. 156.** La entrada
  `buyer_is_a_retail_trader_that_is_not_a_merchant_company` es única para las cuatro clases, y el
  art. 156.1.º solo la enuncia para las entregas; los números 2.º y 3.º la alcanzan por la remisión a
  «los comerciantes a que se refiere el número anterior» y a «los citados comerciantes». Este fichero
  la exige en las cuatro clases (§4.1, `intracommunity_buyer_not_retail_trader`).
- **D-3. El art. 157.4.º frente al art. 59.2 RIVA.** La letra del 157.4.º exceptúa «las operaciones
  del número anterior» —las del 157.3.º, bienes que no son objeto de comercio del adquirente— relativas
  a artículos excluidos, mientras que el RIVA 59.2 abre con «En ningún caso será de aplicación este
  régimen especial en relación con los siguientes artículos o productos». La spec congelada recoge la
  lista como `excluded_product_class` sin la conjunción del 157.3.º, y este fichero ejercita la lectura
  del RIVA (`delivery_excluded_vessels`, `delivery_excluded_investment_gold`,
  `delivery_excluded_luxury_fur`, con el bien siendo objeto de comercio).
