> Using Iva_retail_surcharge_rate

# Tests (Coder) — W4-IVR-07. Recargo de equivalencia: tipos del artículo 161 y cuota repercutida (arts. 161 y 162 LIVA)

Los umbrales del ticket son cuatro porcentajes —5,2 %, 1,4 %, 0,50 % y 1,75 %— y un importe, `$0`.
Los porcentajes no son magnitudes con céntimos: el art. 161 asigna una fracción fija a cada número,
así que su frontera se prueba donde se mueve, en el producto del art. 162, con la cuota `u - 0.01`,
`u` y `u + 0.01` del tramo. Con la fracción `f` de cada número, esas tres cuotas se alcanzan con las
bases de la tabla, y cada caso fija a la vez que la cuota redondea una sola vez al céntimo
(ADR 003 §3.d):

| Tipo | Cuota `u - 0.01` | Cuota `u` | Cuota `u + 0.01` |
| :--- | :--- | :--- | :--- |
| 5,2 % (art. 161.1.º) | `$99.80` → `$5.19` | `$100.00` → `$5.20` | `$100.20` → `$5.21` |
| 1,4 % (art. 161.2.º) | `$999.50` → `$13.99` | `$1,000.00` → `$14.00` | `$1,000.50` → `$14.01` |
| 0,50 % (art. 161.3.º) | `$998.00` → `$4.99` | `$1,000.00` → `$5.00` | `$1,002.00` → `$5.01` |
| 1,75 % (art. 161.4.º) | `$999.50` → `$17.49` | `$1,000.00` → `$17.50` | `$1,000.50` → `$17.51` |

El umbral `$0` se prueba en `$0.00` y en `$0.01`: con el 5,2 por ciento, el céntimo de base da
`0,00052` euros, que redondeado al céntimo es `$0.00`, de modo que el primer céntimo de base no
genera recargo. La clase de entrada obligatoria del ticket, `negative_money`, se cubre con una base
de `-$1,000.00`: ni el art. 161 ni el art. 162 acotan la cuota a `$0` y el signo se conserva
(ADR 003 §4.1 y ADR 023 §2).

Los importes esperados están calculados a mano desde los arts. 161 y 162 y el redondeo de `money`
de `src/core/fiscal_types.catala_en.md` §4 (mitad hacia arriba en valor absoluto), sin ejecutar el
módulo.

## 1. Art. 161 — la fracción del tipo de cada número

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Tipo_General_5_2:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_W4IVR07_Coder_Tipo_General_5_2:
  # Art. 161.1.º: «Con carácter general, el 5,2 por ciento».
  definition result.rate_class equals General
  assertion result.surcharge_rate = 5.2%
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Tipo_Articulo_91_Uno_1_4:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_W4IVR07_Coder_Tipo_Articulo_91_Uno_1_4:
  # Art. 161.2.º: «Para las entregas de bienes a las que resulte aplicable el tipo impositivo
  # establecido en el artículo 91, apartado uno de esta Ley, el 1,4 por ciento».
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  assertion result.surcharge_rate = 1.4%
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Tipo_Articulo_91_Dos_0_50:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_W4IVR07_Coder_Tipo_Articulo_91_Dos_0_50:
  # Art. 161.3.º: «Para las entregas de bienes a las que sea aplicable el tipo impositivo previsto
  # en el artículo 91, apartado dos de esta Ley, el 0,50 por ciento».
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  assertion result.surcharge_rate = 0.5%
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Tipo_Labores_Tabaco_1_75:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate

scope Test_W4IVR07_Coder_Tipo_Labores_Tabaco_1_75:
  # Art. 161.4.º: «Para las entregas de bienes objeto del Impuesto Especial sobre las Labores del
  # Tabaco, el 1,75 por ciento».
  definition result.rate_class equals ManufacturedTobacco
  assertion result.surcharge_rate = 1.75%
```

## 2. Frontera del 5,2 por ciento (art. 161.1.º) — `$5.19`, `$5.20` y `$5.21`

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_5_2_Menos_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_5_2_Menos_Un_Centimo:
  # Frontera `u - 0.01` del 5,2 por ciento: 99,80 × 0,052 = 5,1896, que redondeado al céntimo es
  # 5,19.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $99.80
  assertion result.surcharge_amount = $5.19
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_5_2_Exacta:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_5_2_Exacta:
  # Frontera `u` del 5,2 por ciento: 100,00 × 0,052 = 5,20 exacto.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $100.00
  assertion result.surcharge_amount = $5.20
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_5_2_Mas_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_5_2_Mas_Un_Centimo:
  # Frontera `u + 0.01` del 5,2 por ciento: 100,20 × 0,052 = 5,2104, que redondeado al céntimo es
  # 5,21.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $100.20
  assertion result.surcharge_amount = $5.21
```

## 3. Frontera del 1,4 por ciento (art. 161.2.º) — `$13.99`, `$14.00` y `$14.01`

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_1_4_Menos_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_1_4_Menos_Un_Centimo:
  # Frontera `u - 0.01` del 1,4 por ciento: 999,50 × 0,014 = 13,993, que redondeado al céntimo es
  # 13,99.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $999.50
  assertion result.surcharge_amount = $13.99
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_1_4_Exacta:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_1_4_Exacta:
  # Frontera `u` del 1,4 por ciento: 1.000,00 × 0,014 = 14,00 exacto.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $14.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_1_4_Mas_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_1_4_Mas_Un_Centimo:
  # Frontera `u + 0.01` del 1,4 por ciento: 1.000,50 × 0,014 = 14,007, que redondeado al céntimo es
  # 14,01.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $1,000.50
  assertion result.surcharge_amount = $14.01
```

## 4. Frontera del 0,50 por ciento (art. 161.3.º) — `$4.99`, `$5.00` y `$5.01`

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_0_50_Menos_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_0_50_Menos_Un_Centimo:
  # Frontera `u - 0.01` del 0,50 por ciento: 998,00 × 0,005 = 4,99 exacto. El 0,50 por ciento es
  # `0.005` exacto en fracción y no necesita ningún redondeo previo.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $998.00
  assertion result.surcharge_amount = $4.99
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_0_50_Exacta:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_0_50_Exacta:
  # Frontera `u` del 0,50 por ciento: 1.000,00 × 0,005 = 5,00 exacto.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $5.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_0_50_Mas_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_0_50_Mas_Un_Centimo:
  # Frontera `u + 0.01` del 0,50 por ciento: 1.002,00 × 0,005 = 5,01 exacto.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $1,002.00
  assertion result.surcharge_amount = $5.01
```

## 5. Frontera del 1,75 por ciento (art. 161.4.º) — `$17.49`, `$17.50` y `$17.51`

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_1_75_Menos_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_1_75_Menos_Un_Centimo:
  # Frontera `u - 0.01` del 1,75 por ciento: 999,50 × 0,0175 = 17,49125, que redondeado al céntimo
  # es 17,49.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $999.50
  assertion result.surcharge_amount = $17.49
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_1_75_Exacta:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_1_75_Exacta:
  # Frontera `u` del 1,75 por ciento: 1.000,00 × 0,0175 = 17,50 exacto.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $1,000.00
  assertion result.surcharge_amount = $17.50
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Frontera_1_75_Mas_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Frontera_1_75_Mas_Un_Centimo:
  # Frontera `u + 0.01` del 1,75 por ciento: 1.000,50 × 0,0175 = 17,50875, que redondeado al
  # céntimo es 17,51.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $1,000.50
  assertion result.surcharge_amount = $17.51
```

## 6. Umbral `$0` de la base imponible

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Base_Cero:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Base_Cero:
  # Umbral `$0` de la base con el tipo general: 0,00 × 0,052 = 0,00.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Base_Un_Centimo:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Base_Un_Centimo:
  # Umbral `$0` de la base en `$0.01` con el tipo general: 0,01 × 0,052 = 0,00052, que redondeado
  # al céntimo es 0,00.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $0.01
  assertion result.surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Base_Un_Centimo_Tabaco:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Base_Un_Centimo_Tabaco:
  # Umbral `$0` de la base en `$0.01` con el tipo más alto del artículo, el 1,75 por ciento del
  # número 4.º: 0,01 × 0,0175 = 0,000175, que redondeado al céntimo sigue siendo 0,00.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.01
  assertion result.surcharge_amount = $0.00
```

## 7. Clase `negative_money` — la base conserva su signo

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Base_Negativa:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Base_Negativa:
  # Clase `negative_money`: ni el art. 161 ni el art. 162 acotan la cuota a `$0`, así que una base
  # fuera del dominio del art. 160 conserva el signo y el error de quien llama se ve
  # (ADR 003 §4.1 y ADR 023 §2). −1.000,00 × 0,052 = −52,00 exacto.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals -$1,000.00
  assertion result.surcharge_amount = -$52.00
```

## 8. Redondeo único en los cuatro tipos

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Redondeo_Unico_5_2:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Redondeo_Unico_5_2:
  # Redondeo único (ADR 003 §3.d): 123,45 × 0,052 = 6,4194, que se convierte a `money` una sola vez
  # y da 6,42.
  definition result.rate_class equals General
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $6.42
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Redondeo_Unico_1_4:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Redondeo_Unico_1_4:
  # Redondeo único (ADR 003 §3.d): 123,45 × 0,014 = 1,7283, que se convierte a `money` una sola vez
  # y da 1,73.
  definition result.rate_class equals GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $1.73
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Redondeo_Unico_0_50:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Redondeo_Unico_0_50:
  # Redondeo único (ADR 003 §3.d): 123,45 × 0,005 = 0,61725, que se convierte a `money` una sola
  # vez y da 0,62.
  definition result.rate_class equals GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $0.62
```

```catala
#[test]
declaration scope Test_W4IVR07_Coder_Redondeo_Unico_1_75:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount

scope Test_W4IVR07_Coder_Redondeo_Unico_1_75:
  # Redondeo único (ADR 003 §3.d): 123,45 × 0,0175 = 2,160375, que se convierte a `money` una sola
  # vez y da 2,16.
  definition result.rate_class equals ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $123.45
  assertion result.surcharge_amount = $2.16
```


```catala
#[test]
declaration scope Test_W4IVR07_Generated_0:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate
scope Test_W4IVR07_Generated_0:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.General
  assertion result.surcharge_rate = 0.0520
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_1:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_1:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.General
  definition result.vat_taxable_base_of_the_operation equals -$100.00
  assertion result.surcharge_amount = -$5.20
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_2:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_2:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.General
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_3:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_3:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.General
  definition result.vat_taxable_base_of_the_operation equals $100.00
  assertion result.surcharge_amount = $5.20
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_4:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate
scope Test_W4IVR07_Generated_4:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91OneRate
  assertion result.surcharge_rate = 0.0140
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_5:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_5:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals -$100.00
  assertion result.surcharge_amount = -$1.40
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_6:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_6:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_7:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_7:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91OneRate
  definition result.vat_taxable_base_of_the_operation equals $100.00
  assertion result.surcharge_amount = $1.40
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_8:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate
scope Test_W4IVR07_Generated_8:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91TwoRate
  assertion result.surcharge_rate = 0.0050
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_9:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_9:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals -$100.00
  assertion result.surcharge_amount = -$0.50
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_10:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_10:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_11:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_11:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.GoodsUnderTheArticle91TwoRate
  definition result.vat_taxable_base_of_the_operation equals $100.00
  assertion result.surcharge_amount = $0.50
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_12:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeRate
scope Test_W4IVR07_Generated_12:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.ManufacturedTobacco
  assertion result.surcharge_rate = 0.0175
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_13:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_13:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals -$100.00
  assertion result.surcharge_amount = -$1.75
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_14:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_14:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $0.00
  assertion result.surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4IVR07_Generated_15:
  output result scope Iva_retail_surcharge_rate.IvaRetailSurchargeAmount
scope Test_W4IVR07_Generated_15:
  definition result.rate_class equals Iva_retail_surcharge_rate.IvaRetailSurchargeRateClass.ManufacturedTobacco
  definition result.vat_taxable_base_of_the_operation equals $100.00
  assertion result.surcharge_amount = $1.75
```
