> Using Iva_agriculture_compensation

# Tests (Coder) — W4-IVR-04. Régimen especial de la agricultura, ganadería y pesca: compensación a tanto alzado, reintegro y deducción (arts. 130, 131 y 134 LIVA)

Los umbrales del ticket son dos porcentajes —el 12 y el 10,5 por ciento del art. 130.cinco— y un
importe, `$0`. Los porcentajes no son magnitudes con céntimos: el art. 130.cinco los asigna como
fracción fija a cada clase de explotación, así que su frontera se prueba donde se mueve, en el
producto sobre el precio de venta. Con la fracción `f` de la clase, la cuota `u - 0.01`, `u` y
`u + 0.01` se alcanza con los precios de esta tabla, y cada caso fija a la vez que la compensación
redondea una sola vez al céntimo:

| Clase (art. 130.cinco) | Cuota `u - 0.01` | Cuota `u` | Cuota `u + 0.01` |
| :--- | :--- | :--- | :--- |
| 12 % (número 1.º) | `$99.92` → `$11.99` | `$100.00` → `$12.00` | `$100.08` → `$12.01` |
| 10,5 % (número 2.º) | `$99.95` → `$10.49` | `$100.00` → `$10.50` | `$100.05` → `$10.51` |

El umbral `$0` se prueba en `$0.00` y en `$0.01` por partida doble: sin derecho a la compensación
(art. 130.dos, párrafo final, con el apartado tres) la compensación es `$0.00`, y con derecho un
precio de `$0.00` da `$0.00` mientras que el céntimo de precio da `0,0012` euros, que redondeado al
céntimo es `$0.00`. En el `scope` del reintegro, una compensación satisfecha de `$0.00` es deducible
por `$0.00` y el céntimo se deduce entero, `$0.01`.

La clase de entrada obligatoria del ticket, `negative_money`, se cubre con un precio de
`-$1,234.56`: el art. 130.cinco no acota la base ni el resultado a `$0` y el signo se conserva
(decisión 4 del módulo y ADR 003 §4.1). Un pago de compensación negativo se acota en `$0.00` en la
deducción del art. 134.uno, que es una deducción en cuota (decisión 7).

Los importes esperados están calculados a mano desde los arts. 130, 131 y 134 y el redondeo de
`money` de `src/core/fiscal_types.catala_en.md` §4 (mitad hacia arriba en valor absoluto), sin
ejecutar el módulo.

## 1. Art. 130.cinco.1.º — el 12 por 100 de las explotaciones agrícolas o forestales

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Doce_Por_Ciento_Frontera_Inferior:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Doce_Por_Ciento_Frontera_Inferior:
  # Art. 130.cinco.1.º con el párrafo primero: «El 12 por 100, en las entregas de productos
  # naturales obtenidos en explotaciones agrícolas o forestales». Un precio de `$99.92` da
  # `11,9904` euros de compensación, que redondeado al céntimo es `$11.99`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $99.92
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $11.99
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Doce_Por_Ciento_Frontera_Exacta:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Doce_Por_Ciento_Frontera_Exacta:
  # Art. 130.cinco.1.º: el 12 por 100 exacto de un precio de `$100.00` es `$12.00`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $12.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Doce_Por_Ciento_Frontera_Superior:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Doce_Por_Ciento_Frontera_Superior:
  # Art. 130.cinco.1.º: un precio de `$100.08` da `12,0096` euros, que redondeado al céntimo es
  # `$12.01`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.08
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $12.01
```

## 2. Art. 130.cinco.2.º — el 10,5 por 100 de las explotaciones ganaderas o pesqueras

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Diez_Con_Cinco_Frontera_Inferior:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Diez_Con_Cinco_Frontera_Inferior:
  # Art. 130.cinco.2.º: «El 10,5 por 100, en las entregas de productos naturales obtenidos en
  # explotaciones ganaderas o pesqueras». Un precio de `$99.95` da `10,49475` euros, que redondeado
  # al céntimo es `$10.49`.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $99.95
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $10.49
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Diez_Con_Cinco_Frontera_Exacta:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Diez_Con_Cinco_Frontera_Exacta:
  # Art. 130.cinco.2.º: el 10,5 por 100 exacto de un precio de `$100.00` es `$10.50`.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $10.50
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Diez_Con_Cinco_Frontera_Superior:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Diez_Con_Cinco_Frontera_Superior:
  # Art. 130.cinco.2.º: un precio de `$100.05` da `10,50525` euros, que redondeado al céntimo es
  # `$10.51`.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.05
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $10.51
```

## 3. Art. 130.cinco, párrafos segundo y tercero — la base de la compensación

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Base_Sin_Tributos_Ni_Gastos_Accesorios:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Base_Sin_Tributos_Ni_Gastos_Accesorios:
  # Art. 130.cinco, párrafo segundo: «no se computarán los tributos indirectos que graven las
  # citadas operaciones, ni los gastos accesorios o complementarios a las mismas cargados
  # separadamente al adquirente». La base es `$1,000.00 - $50.00 - $50.00 = $900.00` y el 12 por
  # 100 de la clase agrícola da `$108.00`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $50.00
  definition result.separately_charged_accessory_expenses equals $50.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $108.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Base_Sin_Tributos_Con_Clase_Ganadera:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Base_Sin_Tributos_Con_Clase_Ganadera:
  # Art. 130.cinco, párrafo segundo con el número 2.º: la misma base de `$900.00` al 10,5 por 100
  # da `$94.50`.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $50.00
  definition result.separately_charged_accessory_expenses equals $50.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $94.50
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Sin_Contraprestacion_Dineraria_Valor_De_Mercado:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Sin_Contraprestacion_Dineraria_Valor_De_Mercado:
  # Art. 130.cinco, párrafo tercero: «En las operaciones realizadas sin contraprestación dineraria,
  # los referidos porcentajes se aplicarán sobre el valor de mercado de los productos entregados o
  # de los servicios prestados». Los `$1,000.00` que el llamador trae como precio no se computan y
  # la compensación sale del valor de mercado de `$500.00`: `$60.00` al 12 por 100.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $50.00
  definition result.separately_charged_accessory_expenses equals $50.00
  definition result.operation_without_monetary_consideration equals true
  definition result.market_value_of_the_products_or_services equals $500.00
  assertion result.compensation_amount = $60.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Base_Negativa_Conserva_El_Signo:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Base_Negativa_Conserva_El_Signo:
  # Clase de entrada obligatoria `negative_money` (art. 130.cinco y ADR 003 §4.1): el precepto no
  # acota la base ni el resultado a `$0`, así que un precio de `-$1,234.56` da una compensación
  # negativa de `-148,1472` euros, que redondeada al céntimo es `-$148.15`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals -$1,234.56
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = -$148.15
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Gastos_Accesorios_Mayores_Que_El_Precio:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Gastos_Accesorios_Mayores_Que_El_Precio:
  # Art. 130.cinco, párrafo segundo, llevado al extremo: `$1,000.00` de precio menos `$1,234.56` de
  # gastos accesorios deja una base de `-$234.56` y una compensación de `-$28.15`
  # (`-28,1472` redondeado al céntimo). La base conserva su signo (decisión 4 y ADR 003 §4.1).
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $1,234.56
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = -$28.15
```

## 4. Art. 130.dos, tres y cuatro — el umbral `$0` del derecho a la compensación

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Sin_Derecho_A_La_Compensacion:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Sin_Derecho_A_La_Compensacion:
  # Art. 130.dos, párrafo final, con el apartado tres y con las excepciones a) y b) de su número
  # 1.º, y art. 130.cuatro: sin operación con derecho a la compensación no se percibe nada, aunque
  # el precio sea de `$1,000.00`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals false
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Precio_Cero:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Precio_Cero:
  # Umbral `$0` en `$0.00`: con derecho y un precio de `$0.00` no hay base y la compensación es
  # `$0.00`.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Precio_De_Un_Centimo:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_W4IVR04_Coder_Precio_De_Un_Centimo:
  # Umbral `$0` en `$0.01`: el 12 por 100 de un céntimo es `0,0012` euros, que redondeado al
  # céntimo sigue siendo `$0.00`. La frontera inferior del art. 130.cinco no genera compensación.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.01
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00
```

## 5. Art. 131 — obligado al reintegro de la compensación

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Reintegro_Entrega_Exportada:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Reintegro_Entrega_Exportada:
  # Art. 131.1.º: «La Hacienda Pública por las entregas de bienes que sean objeto de exportación o
  # de expedición o transporte a otro Estado miembro».
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals true
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $1,050.00
  assertion result.refund_obligor = PublicTreasury
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Reintegro_Servicios_Fuera_Del_Territorio:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Reintegro_Servicios_Fuera_Del_Territorio:
  # Art. 131.1.º, segunda mitad: «y por los servicios comprendidos en el régimen especial prestados
  # a destinatarios establecidos fuera del territorio de aplicación del Impuesto».
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals true
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $1,050.00
  assertion result.refund_obligor = PublicTreasury
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Reintegro_Entrega_Interior:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Reintegro_Entrega_Interior:
  # Art. 131.2.º: «El adquirente de los bienes que sean objeto de entregas distintas de las
  # mencionadas en el número anterior y el destinatario de los servicios comprendidos en el régimen
  # especial establecido en el territorio de aplicación del impuesto».
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $1,050.00
  assertion result.refund_obligor = AcquirerOrRecipient
```

## 6. Art. 134 — deducción de la compensación satisfecha y excepción del recargo de equivalencia

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Deduccion_Ordinaria:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Deduccion_Ordinaria:
  # Art. 134.uno: «Los sujetos pasivos que hayan satisfecho las compensaciones a que se refiere el
  # artículo 130 de esta Ley podrán deducir su importe de las cuotas devengadas». Fuera del recargo
  # de equivalencia se deduce la compensación satisfecha entera.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $1,050.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $1,050.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Deduccion_Exceptuada_Por_Recargo_De_Equivalencia:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Deduccion_Exceptuada_Por_Recargo_De_Equivalencia:
  # Art. 134.dos: «Se exceptúan de lo dispuesto en el apartado anterior los sujetos pasivos a
  # quienes sea aplicable el régimen especial del recargo de equivalencia en relación con las
  # adquisiciones de los productos naturales destinados a su comercialización al amparo de dicho
  # régimen especial». Concurren los dos hechos y la deducción es `$0.00`.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $1,050.00
  assertion result.deduction_excluded = true
  assertion result.deductible_compensation = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Solo_Recargo_De_Equivalencia_Sin_Productos_Naturales:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Solo_Recargo_De_Equivalencia_Sin_Productos_Naturales:
  # Art. 134.dos: la excepción exige la relación «en relación con las adquisiciones de los productos
  # naturales destinados a su comercialización al amparo de dicho régimen especial». Estar en el
  # recargo de equivalencia no basta si la adquisición no es de esos productos (decisión 8).
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $1,050.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $1,050.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Productos_Naturales_Sin_Recargo_De_Equivalencia:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Productos_Naturales_Sin_Recargo_De_Equivalencia:
  # Art. 134.dos: tampoco basta con que la adquisición sea de productos naturales para revenderlos
  # si el sujeto pasivo no está en el régimen especial del recargo de equivalencia (decisión 8).
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $1,050.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $1,050.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Deduccion_Compensacion_Cero:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Deduccion_Compensacion_Cero:
  # Umbral `$0` en `$0.00`: sin compensación satisfecha la deducción del art. 134.uno es `$0.00`.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $0.00
  assertion result.deductible_compensation = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Deduccion_Compensacion_Un_Centimo:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Deduccion_Compensacion_Un_Centimo:
  # Umbral `$0` en `$0.01`: el céntimo satisfecho se deduce entero, sin redondeo que lo pierda.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $0.01
  assertion result.deductible_compensation = $0.01
```

```catala
#[test]
declaration scope Test_W4IVR04_Coder_Deduccion_Acotada_En_Cero:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_W4IVR04_Coder_Deduccion_Acotada_En_Cero:
  # Art. 134.uno con ADR 003 §4.1: la deducción es en cuota, así que un pago de compensación
  # negativo se acota en `$0.00` y no resta de las cuotas devengadas (decisión 7).
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals -$500.00
  assertion result.deductible_compensation = $0.00
```
