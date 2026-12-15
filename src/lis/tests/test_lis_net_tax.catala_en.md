> Using Lis_net_tax
> Using Lis_taxable_base

# Tests (Coder) — Cuota líquida ordinaria del IS: art. 30.2 en el caso acreditado nulo

Cubre el `scope` `LisNetTax` con casos calculados a mano desde el texto fijado del art. 30.2 de la LIS
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md`, línea 1640) y del art. 30 bis (líneas 1644 a 1650),
sobre la `catala-metadata` de este ticket.

El art. 30.2 no tiene umbrales propios: los umbrales son los de la cuota íntegra que encadena. Lo que sí
se prueba aquí es su **frontera de estado**, que es donde el módulo puede inventar:

| Frontera | Precepto | Puntos probados |
| :--- | :--- | :--- |
| Caso nulo frente a ajustes | art. 30.2 | acreditación nula (con cifra) y ajustes presentes o no acreditados (sin cifra) |
| Cuota íntegra determinada frente a no determinada | arts. 30.1 y 30.2 | base negativa, base no determinada, compensación sin acreditar y art. 105 |
| `$0` | art. 30.2 y art. 30.1 | cuota líquida determinada de `$0.00`, y `$0.00` por redondeo de `$0.01` de base |
| Art. 30 bis | art. 30 bis | caso nulo con tributación mínima: sin cifra |
| `empty_and_singleton_list` | contrato de `LisTaxableBase` | lista de correcciones vacía y de una corrección |

La cuota esperada de cada caso está escrita al lado de la aritmética de la cuota íntegra, no copiada de
una ejecución.

## 1. Caso acreditado nulo: la líquida es la íntegra

### `Test_W4IS30LIQ_Escala_Base_95K`

Cifra de negocios del período anterior de `$900,000.00`: rige la escala de la DT 44.ª.2. Base
`$95,000.00`: `50.000 × 19 % = 9.500,00` y `45.000 × 21 % = 9.450,00`, cuota íntegra `$18,950.00`. Sin
bonificaciones ni deducciones acreditadas, la líquida del art. 30.2 es la misma cifra.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Escala_Base_95K:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Escala_Base_95K:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxDetermined
  assertion result.outcome.net_tax = Present content $18,950.00
```

### `Test_W4IS30LIQ_Base_Compensada`

Resultado `$95,000.00` con compensación acreditada de `$10,000.00`: base `$85,000.00`,
`50.000 × 19 % = 9.500,00` y `35.000 × 21 % = 7.350,00`, íntegra `$16,850.00` y líquida idéntica. Es la
lista de correcciones con un elemento y la única corrección es un importe de `$0.00`: el caso prueba que
la lista de correcciones no cambia la líquida.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Base_Compensada:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Base_Compensada:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $0.00 }]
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxDetermined
  assertion result.outcome.net_tax = Present content $16,850.00
```

### `Test_W4IS30LIQ_Tipo_General_25`

Cifra de negocios de `$1,000,000.00`: no es micropyme, rige el tipo general del art. 29.1. Base
`$100,000.00` al 25 por ciento: íntegra `$25,000.00`, líquida `$25,000.00`.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Tipo_General_25:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Tipo_General_25:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxDetermined
  assertion result.outcome.net_tax = Present content $25,000.00
```

## 2. Frontera del cero: líquida determinada de `$0.00` frente a ausencia

### `Test_W4IS30LIQ_Base_Cero`

Base `$0.00` con el caso nulo acreditado: la líquida del art. 30.2 es `$0.00` determinada, no una
ausencia.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Base_Cero:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Base_Cero:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxDetermined
  assertion result.outcome.net_tax = Present content $0.00
```

### `Test_W4IS30LIQ_Base_Un_Centimo`

Base `$0.01` al 19 por ciento: `0,0019 €` redondea a `$0.00`; la líquida es `$0.00` determinada y el
módulo no la convierte en ausencia.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Base_Un_Centimo:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Base_Un_Centimo:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxDetermined
  assertion result.outcome.net_tax = Present content $0.00
```

### `Test_W4IS30LIQ_Base_Tres_Centimos`

Base `$0.03` al 19 por ciento: `0,0057 €` redondea a `$0.01`. La líquida copia la íntegra sin volver a
redondear.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Base_Tres_Centimos:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Base_Tres_Centimos:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxDetermined
  assertion result.outcome.net_tax = Present content $0.01
```

## 3. Art. 30.2 con ajustes: sin cifra

### `Test_W4IS30LIQ_Bonificaciones_Presentes`

La acreditación declara que procede alguna bonificación o deducción (o que su ausencia no consta): la
cuota líquida exige aplicarlas y ningún módulo las modela. La íntegra sigue siendo `$18,950.00`, pero la
líquida es `Absent`.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Bonificaciones_Presentes:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Bonificaciones_Presentes:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsPresentOrNotCertified
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = NetTaxAdjustmentsPresent
  assertion result.outcome.net_tax = Absent
```

### `Test_W4IS30LIQ_Art_30_Bis`

Caso nulo acreditado, pero la entidad está obligada a la tributación mínima del art. 30 bis: la líquida
ordinaria no es la cuota líquida del ejercicio y el estado lo declara sin cifra.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Art_30_Bis:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Art_30_Bis:
  definition result.accounting_result equals $95,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $25,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals true
  assertion result.outcome.net_tax_status = Article30BisNotModeled
  assertion result.outcome.net_tax = Absent
```

## 4. Cuota íntegra no determinada: los cuatro estados del art. 30.1 no dan líquida

### `Test_W4IS30LIQ_Base_Negativa`

Resultado contable de `-$5,000.00` sin correcciones ni compensación: base `-$5,000.00`. El art. 30.1 no
grava esa base y el art. 26 la compensa en períodos siguientes. La cuota líquida es `Absent` y el estado
no es el de una base desconocida: la ausencia llega con el nombre del art. 30.1.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Base_Negativa:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Base_Negativa:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent
```

### `Test_W4IS30LIQ_Base_No_Determinada`

Agregado de correcciones declarado incompleto: la base no se publica y la líquida es `Absent`. Aunque la
acreditación del caso nulo sea cierta, no hay cuota íntegra sobre la que operar.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Base_No_Determinada:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Base_No_Determinada:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent
```

### `Test_W4IS30LIQ_Compensacion_Sin_Acreditar`

Límite del art. 26.1 sin acreditar: la base no se publica y la líquida es `Absent`.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Compensacion_Sin_Acreditar:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Compensacion_Sin_Acreditar:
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
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent
```

### `Test_W4IS30LIQ_Art_105_Fuera_De_Alcance`

La entidad aplica la reserva de nivelación del art. 105: la cuota íntegra del art. 30.1, párrafo segundo,
no es la que este módulo puede encadenar y la líquida es `Absent` aunque el caso nulo esté acreditado.

```catala
#[test]
declaration scope Test_W4IS30LIQ_Art_105_Fuera_De_Alcance:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQ_Art_105_Fuera_De_Alcance:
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
  definition result.entity_applies_article_105 equals true
  definition result.net_tax_adjustments_certification equals NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent
```
