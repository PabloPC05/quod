> Using Lis_gross_tax
> Using Lis_taxable_base

# Tests (Coder) — Cuota íntegra del IS: art. 30.1 con la base del art. 10 y el tipo del art. 29

Cubre el adaptador `Lis_gross_tax` con casos calculados a mano desde el texto fijado de los arts. 30.1
y 29.1 de la LIS y de la disposición transitoria 44.ª.2
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md`), sobre la `catala-metadata` de este ticket.

Umbrales y clases de borde que se prueban:

| Umbral | Precepto | Puntos probados |
| :--- | :--- | :--- |
| `$0` | art. 30.1 y art. 29.1 | base `$0.00`, base `$0.01` y base `$0.03` (redondeo del céntimo) |
| `$50,000.00` | art. 29.1.a) y DT 44.ª.2.a) | `$49,999.99`, `$50,000.00`, `$50,000.01` |
| `$1,000,000.00` | art. 29.1 | `$999,999.99` (escala) y `$1,000,000.00` (tipo general) |
| `1 año` | art. 29.1, párrafo segundo | período completo de 365 días y período de 180 días |
| `negative_money` | art. 10.1 y art. 26 | base negativa, sin importe de cuota |
| `empty_and_singleton_list` | contrato de `LisTaxableBase` | lista de correcciones vacía y de una corrección |

La cuota esperada de cada caso está escrita al lado de la aritmética, no copiada de una ejecución.

## 1. Escala de micropymes de la DT 44.ª.2 (art. 29.1.a) y 29.1.a) ii))

### `Test_W4IS30_Escala_Base_95K`

Cifra de negocios del período anterior de `$900,000.00` (inferior a 1 millón), sin art. 101, sin nueva
creación y sin patrimonialidad: rige la escala del 19 y el 21 por ciento. Con base `$95,000.00`, los
primeros `$50,000.00` tributan al 19 % (`$9,500.00`) y los `$45,000.00` restantes al 21 % (`$9,450.00`).

```catala
#[test]
declaration scope Test_W4IS30_Escala_Base_95K:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Base_95K:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $18,950.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

### `Test_W4IS30_Escala_Base_Cero`

El art. 30.1 aplica el tipo a una base nula: la cuota es `$0.00` determinada, no una ausencia.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Base_Cero:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Base_Cero:
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $0.00
```

### `Test_W4IS30_Escala_Base_Un_Centimo`

Base `$0.01` al 19 %: `0,0019 €` redondeado a céntimos es `$0.00`; el incremento por debajo del céntimo
desaparece y la cuota sigue siendo determinada.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Base_Un_Centimo:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Base_Un_Centimo:
  definition result.accounting_result equals $0.01
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $0.00
```

### `Test_W4IS30_Escala_Base_Tres_Centimos`

Base `$0.03` al 19 %: `0,0057 €` redondea a `$0.01` (medio céntimo hacia arriba, redondeo nativo de
`money` documentado en `Fiscal_types` §4). Es el punto donde se ve el modo de redondeo.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Base_Tres_Centimos:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Base_Tres_Centimos:
  definition result.accounting_result equals $0.03
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $0.01
```

### `Test_W4IS30_Escala_Frontera_50000_Menos_Un_Centimo`

Base `$49,999.99`: un solo tramo, `49.999,99 × 19 % = 9.499,9981 €`, que redondea a `$9,500.00`.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Frontera_50000_Menos_Un_Centimo:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Frontera_50000_Menos_Un_Centimo:
  definition result.accounting_result equals $49,999.99
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
```

### `Test_W4IS30_Escala_Frontera_50000_Exacto`

Base `$50,000.00`: el segundo tramo tiene amplitud cero, así que la cuota es `$9,500.00`.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Frontera_50000_Exacto:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Frontera_50000_Exacto:
  definition result.accounting_result equals $50,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
```

### `Test_W4IS30_Escala_Frontera_50000_Mas_Un_Centimo`

Base `$50,000.01`: el céntimo del segundo tramo al 21 % es `0,0021 €` y redondea a `$0.00`, de modo que
la cuota sigue siendo `$9,500.00`.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Frontera_50000_Mas_Un_Centimo:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Frontera_50000_Mas_Un_Centimo:
  definition result.accounting_result equals $50,000.01
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
```

### `Test_W4IS30_Escala_Periodo_Corto_180_Dias`

Período de 180 días: `LisTaxRate` prorratea el límite del primer tramo a `50.000 × 180/365 =
24.657,534246…`, que llega como `$24,657.53`. Con base `$30,000.00`: `24.657,53 × 19 % = 4.684,9307`
(`$4,684.93`) y `5.342,47 × 21 % = 1.121,9187` (`$1,121.92`), en total `$5,806.85`.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Periodo_Corto_180_Dias:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Periodo_Corto_180_Dias:
  definition result.accounting_result equals $30,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 180
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $5,806.85
```

## 2. Tipo único del art. 29.1

### `Test_W4IS30_Tipo_General_25`

Cifra de negocios de `$1,000,000.00`: el millón exacto ya no es «inferior a 1 millón», así que la
entidad tributa al tipo general del 25 %. Con base `$100,000.00` la cuota es `$25,000.00`.

```catala
#[test]
declaration scope Test_W4IS30_Tipo_General_25:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Tipo_General_25:
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $1,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $25,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
```

### `Test_W4IS30_Escala_Frontera_1M_Menos_Un_Centimo`

Cifra de negocios de `$999,999.99`: micropyme, rige la escala aunque el art. 101 también se cumpla. Con
base `$95,000.00` la cuota es la de la escala de la DT 44.ª.2, `$18,950.00`.

```catala
#[test]
declaration scope Test_W4IS30_Escala_Frontera_1M_Menos_Un_Centimo:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Escala_Frontera_1M_Menos_Un_Centimo:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $18,950.00
```

### `Test_W4IS30_Art_101_23_Por_Ciento`

Entidad que cumple el art. 101 con cifra de negocios de `$5,000,000.00` (inferior a 10 millones y
superior al millón, de modo que no rige la escala de micropymes): DT 44.ª.2.b), 23 %. Con base
`$100,000.00` la cuota es `$23,000.00`.

```catala
#[test]
declaration scope Test_W4IS30_Art_101_23_Por_Ciento:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Art_101_23_Por_Ciento:
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $5,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $23,000.00
```

### `Test_W4IS30_Nueva_Creacion_15_Por_Ciento`

Entidad de nueva creación en el primer período en que la base es positiva: 15 %. Con base
`$20,000.00` la cuota es `$3,000.00`.

```catala
#[test]
declaration scope Test_W4IS30_Nueva_Creacion_15_Por_Ciento:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Nueva_Creacion_15_Por_Ciento:
  definition result.accounting_result equals $20,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $3,000.00
```

### `Test_W4IS30_Patrimonial_Tipo_General`

La entidad patrimonial del art. 5.2 queda apartada de la escala: con cifra de negocios de `$900,000.00`
no rige la escala y la cuota es el 25 % de `$100,000.00`, `$25,000.00`. Es el control de que el
adaptador no elige la escala por la cifra de negocios sola.

```catala
#[test]
declaration scope Test_W4IS30_Patrimonial_Tipo_General:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Patrimonial_Tipo_General:
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $25,000.00
  assertion result.scale_applies = false
```

## 3. Estados que no publican cuota

### `Test_W4IS30_Base_Negativa`

Resultado contable de `-$5,000.00` sin correcciones ni compensación: base imponible `-$5,000.00`. El
art. 30.1 no grava esa base y el art. 26 la compensa en períodos siguientes; la cuota no se publica y
no se recorta a cero.

```catala
#[test]
declaration scope Test_W4IS30_Base_Negativa:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Base_Negativa:
  definition result.accounting_result equals -$5,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = TaxableBaseNotPositive
  assertion result.outcome.gross_tax = Absent
```

### `Test_W4IS30_Base_No_Determinada`

Agregado de correcciones declarado incompleto: `LisTaxableBase` no publica importe, el estado es
`TaxableBaseNotDetermined` y la cuota es `Absent`. La ausencia no se sustituye por una base cero.

```catala
#[test]
declaration scope Test_W4IS30_Base_No_Determinada:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Base_No_Determinada:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $1,000.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = TaxableBaseNotDetermined
  assertion result.outcome.gross_tax = Absent
```

### `Test_W4IS30_Compensacion_Sin_Acreditar`

El límite del art. 26.1 no está acreditado: la base no se publica aunque el agregado de correcciones
esté completo, y la cuota es `Absent`.

```catala
#[test]
declaration scope Test_W4IS30_Compensacion_Sin_Acreditar:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Compensacion_Sin_Acreditar:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $10,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = TaxableBaseNotDetermined
  assertion result.outcome.gross_tax = Absent
```

### `Test_W4IS30_Art_105_Fuera_De_Alcance`

La entidad aplica la reserva de nivelación del art. 105: la base de la cuota del art. 30.1, párrafo
segundo, no es la del art. 10 y ningún `scope` publica las cantidades del art. 105. El estado lo
declara y no hay importe.

```catala
#[test]
declaration scope Test_W4IS30_Art_105_Fuera_De_Alcance:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Art_105_Fuera_De_Alcance:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals true
  assertion result.outcome.gross_tax_status = Article105AdjustmentNotModeled
  assertion result.outcome.gross_tax = Absent
```

### `Test_W4IS30_Base_Compensada`

La base del art. 10 ya compensada entra en la cuota: resultado `$95,000.00`, compensación acreditada de
`$10,000.00` y base `$85,000.00`. Con la escala de la DT 44.ª.2: `50.000 × 19 % = 9.500,00` y
`35.000 × 21 % = 7.350,00`, en total `$16,850.00`.

```catala
#[test]
declaration scope Test_W4IS30_Base_Compensada:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Base_Compensada:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $10,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $900,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $16,850.00
```
