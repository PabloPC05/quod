> Using Iva_retail_surcharge_subjection

# Tests (Coder) — W4-IVR-06. Recargo de equivalencia: operaciones sujetas (art. 156), supuestos de no aplicación (art. 157) y base imponible (art. 160, LIVA)

El módulo no calcula ninguna cuota: publica si el recargo se exige (`surcharge_applies`) y con qué
base (`surcharge_taxable_base`). Los casos se agrupan en tres bloques: la regla general del art. 156
con sus tres números, los cuatro supuestos del art. 157 —cada uno solo y también encadenados, que es
lo que la cadena de `exception` tiene que resolver— y la frontera del umbral `$0` del ticket con la
clase de entrada `negative_money`.

El único umbral en dinero del ticket es `$0` (art. 160: una base nula no genera cuota del recargo).
Se prueba donde se mueve, en la base publicada: `$0.00` y `$0.01`, y el punto inferior del umbral
—`-$0.01`— no es una base liquidable, de modo que la frontera inferior la cubre el literal negativo
de `negative_money`, `-$1,000.00`, con el que además se comprueba que una base negativa conserva su
signo (ADR 023 §2).

| Bloque | Casos | Qué fija |
| :--- | :--- | :--- |
| Art. 156, números 1.º a 3.º | 1, 2, 3 | Las cuatro clases de operación comparten la condición del art. 156: sujeta y no exenta, adquirente comerciante minorista que no es sociedad mercantil. |
| Art. 156, párrafo primero | 5, 6 | Ni una operación exenta ni un adquirente que es sociedad mercantil soportan el recargo. |
| Art. 157, números 1.º a 4.º | 7, 8, 9, 10, 11 | Cada supuesto de no aplicación deja `surcharge_applies` en `false`, también cuando concurren dos. |
| Art. 160, umbral `$0` | 12, 13, 14, 15 | La base se publica sin acotar y con su signo; sin recargo es `$0.00`. |

## 1. Art. 156 — las tres operaciones y la condición del adquirente

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Entrega_A_Minorista_156_1:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Entrega_A_Minorista_156_1:
  # Art. 156.1.º: «Las entregas de bienes muebles o semovientes que los empresarios efectúen a
  # comerciantes minoristas que no sean sociedades mercantiles», sujeta y no exenta del Impuesto.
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
declaration scope Test_W4IVR06_Coder_Adquisicion_Intracomunitaria_156_2:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Adquisicion_Intracomunitaria_156_2:
  # Art. 156.2.º: «Las adquisiciones intracomunitarias o importaciones de bienes realizadas por los
  # comerciantes a que se refiere el número anterior». El adquirente tiene que ser el mismo
  # comerciante minorista del número 1.º (decisión 1 del módulo).
  definition result.operation_class equals IntraCommunityAcquisitionByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $2,500.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $2,500.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Importacion_156_2:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Importacion_156_2:
  # Art. 156.2.º, segunda mitad: «… o importaciones de bienes realizadas por los comerciantes a que
  # se refiere el número anterior».
  definition result.operation_class equals ImportationByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $400.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $400.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Inversion_Sujeto_Pasivo_156_3:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Inversion_Sujeto_Pasivo_156_3:
  # Art. 156.3.º: «Las adquisiciones de bienes realizadas por los citados comerciantes a que se
  # refiere el artículo 84, apartado uno, número 2.º de esta Ley».
  definition result.operation_class equals AcquisitionUnderReverseChargeByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $2,500.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $2,500.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Operacion_Exenta_156:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Operacion_Exenta_156:
  # Art. 156, párrafo primero: el recargo se exige en las operaciones «que estén sujetas y no
  # exentas del Impuesto sobre el Valor Añadido». Con la operación exenta no hay recargo y, sin
  # recargo, la base publicada es `$0.00` (decisión 6 del módulo).
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals false
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Adquirente_Sociedad_Mercantil_156_1:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Adquirente_Sociedad_Mercantil_156_1:
  # Art. 156.1.º: la entrega se exige «a comerciantes minoristas que no sean sociedades
  # mercantiles». Si el adquirente es sociedad mercantil, el número 1.º no lo alcanza y los números
  # 2.º y 3.º remiten a ese mismo adquirente, así que no hay recargo.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals false
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

## 2. Art. 157 — los cuatro supuestos de no aplicación

```catala
#[test]
declaration scope Test_W4IVR06_Coder_No_Aplicacion_Acreditacion_157_1:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_No_Aplicacion_Acreditacion_157_1:
  # Art. 157.1.º: «Las entregas efectuadas a comerciantes que acrediten, en la forma que
  # reglamentariamente se determine, no estar sometidos al régimen especial del recargo de
  # equivalencia».
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals true
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_No_Aplicacion_Regimen_Agrario_157_2:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_No_Aplicacion_Regimen_Agrario_157_2:
  # Art. 157.2.º: «Las entregas efectuadas por los sujetos pasivos acogidos al régimen especial de
  # la agricultura, ganadería y pesca con sujeción a las normas que regulan dicho régimen especial».
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals true
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_No_Aplicacion_Fuera_De_Comercio_157_3:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_No_Aplicacion_Fuera_De_Comercio_157_3:
  # Art. 157.3.º: «Las entregas, adquisiciones intracomunitarias e importaciones de bienes de
  # cualquier naturaleza que no sean objeto de comercio por el adquirente».
  definition result.operation_class equals IntraCommunityAcquisitionByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals true
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_No_Aplicacion_Articulo_Excluido_157_4:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_No_Aplicacion_Articulo_Excluido_157_4:
  # Art. 157.4.º: «Las operaciones del número anterior relativas a artículos excluidos de la
  # aplicación del régimen especial del recargo de equivalencia»; el artículo de la lista del
  # art. 59.2 del RIVA entra en la variante `InvestmentGold`. La cadena de excepciones tiene que
  # resolver el número 4.º después del 3.º (decisión 2 del módulo).
  definition result.operation_class equals AcquisitionUnderReverseChargeByRetailTrader
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals true
  definition result.excluded_product_class equals Present content InvestmentGold
  definition result.vat_taxable_base_of_the_operation equals $3,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Articulo_Excluido_Y_Acreditacion_157_1_157_4:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Articulo_Excluido_Y_Acreditacion_157_1_157_4:
  # Los números 1.º y 4.º del art. 157 concurren: «Se exceptúan» las dos operaciones, así que el
  # recargo no se exige y la cadena de `exception` del módulo tiene que devolver `false` sin
  # conflicto por el orden de los números.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals true
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals true
  definition result.excluded_product_class equals Present content PreviouslyUsedGoods
  definition result.vat_taxable_base_of_the_operation equals $800.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Articulo_No_Excluido_157_4:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Articulo_No_Excluido_157_4:
  # Art. 157.4.º con el art. 59.2 del RIVA: `Absent` significa que el artículo no está en la lista
  # del Reglamento, así que el supuesto del número 4.º no concurre y el recargo del art. 156 se
  # mantiene.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals $99.99
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = $99.99
```

## 3. Art. 160 — la base imponible y la frontera del umbral `$0`

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Base_Cero_160:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Base_Cero_160:
  # Umbral `$0` del ticket en el punto `$0.00`: el art. 160 hace que la base del recargo sea la del
  # Impuesto, de modo que una base nula se publica nula y el recargo sigue exigiéndose —la sujeción
  # del art. 156 no depende del importe—.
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
declaration scope Test_W4IVR06_Coder_Base_Un_Centimo_160:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Base_Un_Centimo_160:
  # Umbral `$0` del ticket en el punto `$0.01`: el céntimo íntegro llega a la base del recargo, que
  # es la del Impuesto y no se acota ni se trunca.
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
declaration scope Test_W4IVR06_Coder_Base_Negativa_160:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Base_Negativa_160:
  # Clase de entrada `negative_money`: el art. 160 no acota la base a `$0` y el módulo conserva el
  # signo de la magnitud que entrega el núcleo (ADR 023 §2 y decisión 5 del módulo). Es el punto
  # `-$0.01` del umbral `$0` en su forma legible, y el suelo `$0` de ADR 003 §4.1 no se aplica
  # porque no hay ninguna deducción en cuota.
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals true
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals -$1,000.00
  assertion result.surcharge_applies = true
  assertion result.surcharge_taxable_base = -$1,000.00
```

```catala
#[test]
declaration scope Test_W4IVR06_Coder_Base_Negativa_Sin_Recargo_160:
  output result scope Iva_retail_surcharge_subjection.IvaRetailSurchargeSubjection

scope Test_W4IVR06_Coder_Base_Negativa_Sin_Recargo_160:
  # Art. 157 con el art. 160: con la operación exenta del Impuesto no hay recargo y el módulo no
  # publica la base negativa del Impuesto, sino `$0.00`, porque sin recargo no hay base del recargo
  # (decisión 6 del módulo).
  definition result.operation_class equals DeliveryToRetailTraderThatIsNotAMerchantCompany
  definition result.operation_is_subject_and_not_exempt_from_vat equals false
  definition result.buyer_is_a_retail_trader_that_is_not_a_merchant_company equals true
  definition result.buyer_accredits_not_being_under_the_retail_surcharge_regime equals false
  definition result.seller_is_under_the_agriculture_regime equals false
  definition result.goods_are_not_the_object_of_the_buyer_trade equals false
  definition result.excluded_product_class equals Absent
  definition result.vat_taxable_base_of_the_operation equals -$1,000.00
  assertion result.surcharge_applies = false
  assertion result.surcharge_taxable_base = $0.00
```

Todos los importes esperados están calculados a mano desde los arts. 156, 157 y 160 —la base del
recargo es la del Impuesto y el módulo no la transforma— sin ejecutar el módulo.
