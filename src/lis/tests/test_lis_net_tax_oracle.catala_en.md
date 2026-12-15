> Using Lis_net_tax
> Using Lis_taxable_base

# Test (Oracle) — W4-IS-30-LIQ-O Cuota líquida ordinaria del art. 30.2: la cuota íntegra sin bonificaciones ni deducciones y el suelo de cero

Oracle ciego del ticket `W4-IS-30-LIQ-O` (art. 30.2 de la LIS, cuota líquida ordinaria). Los valores
esperados de este fichero están deducidos **a mano** del texto fijado, con la aritmética escrita junto
a cada caso, y **no** proceden de ninguna ejecución del módulo ni de una lectura del código del Coder
(`AGENTS.md` §5.2). La interfaz que se prueba es la `catala-metadata` congelada del ticket, que este
fichero copia sin cambiar un nombre: catorce campos de entrada y una sola salida `outcome` con los
campos `net_tax_status` y `net_tax`.

Texto fijado: `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (BOE-A-2014-12328, `LIS_27_2014`,
ejercicio 2026, commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1` de `sources/MANIFEST.json`), líneas
1640 (art. 30.2), 1636-1638 (art. 30.1), 1644-1650 (art. 30 bis, fuera de alcance), 1546-1556
(art. 29.1), 4916-4928 (DT 44.ª.2), 392 y 396 (art. 10.1 y 10.3), 1478 (art. 26) y 3244 (art. 101).

## 1. El precepto que se prueba

Art. 30.2 (`:1640`), copiado literalmente: «Sobre la cuota íntegra se aplicarán las bonificaciones y
deducciones que procedan previstas en la normativa del Impuesto dando lugar a la cuota líquida del
mismo que, en ningún caso, podrá ser negativa.»

El precepto tiene tres piezas y las tres se leen en el contrato congelado:

1. **El punto de partida es la cuota íntegra del art. 30.1** (`:1636`): «la cantidad resultante de
   aplicar a la base imponible el tipo de gravamen». Por eso el contrato tiene las doce entradas de la
   cuota íntegra, que aquí se componen a mano desde el art. 10 y el art. 29.1 con la DT 44.ª.2.
2. **La minoración son las bonificaciones y deducciones «que procedan».** El contrato no recibe
   importes de bonificaciones ni de deducciones: solo recibe la acreditación
   `net_tax_adjustments_certification`. Cuando consta que no hay ninguna —`NetTaxAdjustmentsCertifiedNil`—
   la minoración es cero y hay cuota líquida; cuando hay alguna, o cuando no consta que no las haya
   —`NetTaxAdjustmentsPresentOrNotCertified`—, la cuota líquida no se publica y el estado lo declara.
3. **El suelo: «en ningún caso, podrá ser negativa».** Es una cota inferior de `$0.00` sobre el
   resultado de la minoración.

Art. 30 bis (`:1644-1650`) añade la tributación mínima: una cuota líquida mínima que acota la cuota
líquida por abajo y que reordena las deducciones (art. 30 bis.2). Ese régimen **no está modelado** en
este ticket y por eso el contrato solo lo declara: la entidad que tributa al art. 30 bis se queda en
`Article30BisNotModeled` y no publica importe (§8.2 y §10.4).

| Estado | Cuándo | `net_tax` |
| :--- | :--- | :--- |
| `NetTaxDetermined` | la cuota íntegra del art. 30.1 está publicada, la acreditación es `NetTaxAdjustmentsCertifiedNil` y la entidad no tributa al art. 30 bis | `Present content …` (nunca por debajo de `$0.00`) |
| `GrossTaxNotDetermined` | la cuota íntegra no se publica (base no determinada o base no positiva) | `Absent` |
| `NetTaxAdjustmentsPresent` | hay bonificaciones o deducciones, o no consta que no las haya | `Absent` |
| `Article30BisNotModeled` | la entidad tributa al art. 30 bis | `Absent` |

## 2. Cómo se calculan las cifras de este fichero

1. **Base imponible (art. 10.1 y 10.3).** `:392`: la base es «el importe de la renta obtenida en el
   período impositivo minorada por la compensación de bases imponibles negativas de períodos
   impositivos anteriores»; `:396`: en estimación directa la base «se calculará, corrigiendo, mediante
   la aplicación de los preceptos establecidos en esta Ley, el resultado contable». Es decir,
   base = resultado contable + suma de las correcciones (`LisTaxAdjustment`, con su signo) −
   compensación ya acreditada. Son una suma y una resta de `money`, sin producto ni división.
2. **Tipos de gravamen de 2026.** El art. 29.1 (`:1546-1556`) fija el 25 por ciento general y una
   escala de 17/20 por ciento, y el 15 por ciento de las entidades de nueva creación; la DT 44.ª.2
   desplaza esas cuantías para los períodos que se inicien dentro de 2026: escala 19/21 por ciento
   (`:4920-4922`), 23 por ciento para las entidades del art. 101 (`:4928`). Los tipos que usan los
   casos de este fichero son, por tanto, **25 % general, escala 19 % / 21 % y 23 % del art. 101**; el
   15 por ciento de nueva creación no se usa (todos los casos son entidades ya existentes) y las
   cuantías de 2025, 2027 y 2028 (apartados 1, 3 y 4 de la DT 44.ª) no se usan tampoco.
3. **Cuota íntegra con tipo único.** Un producto `tipo × base`, redondeado al céntimo.
4. **Cuota íntegra con escala.** Primer tramo `19 % × min(base, $50,000.00)` y segundo tramo
   `21 % × max(base − $50,000.00, 0)`, con el límite de `50.000 × días ÷ 365` cuando el período dura
   menos del año; todos los casos de este fichero tienen `tax_period_days = 365`, así que el límite es
   el tramo entero. **Las bases de este fichero están elegidas para que cada tramo sea exacto al
   céntimo**, de modo que el importe es el mismo se redondee tramo a tramo o se redondee una sola vez
   al final: este fichero no prueba amplitudes de tramo con céntimos impares, que ya fija el test de
   Oracle de la cuota íntegra.
5. **Cuota líquida.** Con las tres condiciones de §1 se cumple `net_tax = cuota íntegra`, y el suelo
   del art. 30.2 no llega a actuar: siempre que el art. 30.1 publica cuota, la base es no negativa y
   los tipos son positivos, así que la cuota íntegra es `≥ $0.00`. **Ningún caso de este fichero puede
   dar una cuota líquida negativa**, porque una cuota líquida negativa solo nace de minorar con
   bonificaciones y deducciones, que el contrato no recibe como importe (§10.1).
6. **Sin importe donde la ley no da cifra.** Los tres estados de bloqueo publican `Absent`, nunca
   `$0.00`: `$0.00` es una cifra (hay base y no hay nada que minorar), y un bloqueo es la ausencia de
   cifra.

| Caso | Estado | `net_tax` |
| :--- | :--- | :--- |
| 3.1 escala 120.000,00 | `NetTaxDetermined` | `$24,200.00` |
| 4.1 escala 50.000,00 | `NetTaxDetermined` | `$9,500.00` |
| 4.2 escala 50.000,01 | `NetTaxDetermined` | `$9,500.00` |
| 5.1 general 200.000,00 | `NetTaxDetermined` | `$50,000.00` |
| 6.1 escala 0,00 | `NetTaxDetermined` | `$0.00` |
| 6.2 escala 0,03 | `NetTaxDetermined` | `$0.01` |
| 7.1 escala 150.000,00 | `NetTaxDetermined` | `$30,500.00` |
| 8.1 ajustes presentes | `NetTaxAdjustmentsPresent` | `Absent` |
| 8.2 art. 30 bis | `Article30BisNotModeled` | `Absent` |
| 9.1 base negativa | `GrossTaxNotDetermined` | `Absent` |
| 9.2 agregado incompleto | `GrossTaxNotDetermined` | `Absent` |
| 9.3 límite del art. 26.1 sin acreditar | `GrossTaxNotDetermined` | `Absent` |

Todos los importes son sintéticos y redondos; no hay dato personal alguno.

## 3. El caso acreditado nulo con la escala de micropymes por encima de 50.000,00

La acreditación `NetTaxAdjustmentsCertifiedNil` afirma que no hay bonificaciones ni deducciones que
aplicar: la cuota líquida es la cuota íntegra. La entidad tiene una cifra de negocios del período
anterior de `$500,000.00`, que es «inferior a 1 millón de euros» (`:1546`), así que rige la escala de
la DT 44.ª.2.a) con el tramo partido en `$50,000.00` (`:4920-4922`).

`base = 120.000,00 + 0,00 (lista vacía) − 0,00 = 120.000,00`

| Tramo | Aritmética | Importe |
| :--- | :--- | :--- |
| 0 a 50.000,00 al 19 % | `50.000,00 × 19 % = 9.500,00` | `$9,500.00` |
| resto al 21 % | `70.000,00 × 21 % = 14.700,00` | `$14,700.00` |
| cuota íntegra | `9.500,00 + 14.700,00` | `$24,200.00` |

Cuota líquida = `24.200,00 − 0,00 = $24,200.00` (positiva: el suelo del art. 30.2 no actúa).

```catala
#[test]
declaration scope Test_W4IS30LIQO_Scale_Micropyme_Over_50k:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Scale_Micropyme_Over_50k:
  # Art. 30.2 con acreditación nula: no hay bonificaciones ni deducciones que aplicar.
  # -- base = 120.000,00 + 0,00 (lista vacía) − 0,00 = $120,000.00
  # -- cifra de negocios $500,000.00 < 1 M → escala de la DT 44.ª.2.a) (19 % / 21 %)
  # -- cuota íntegra = 50.000,00 × 19 % + 70.000,00 × 21 % = 9.500,00 + 14.700,00 = $24,200.00
  # -- cuota líquida = 24.200,00 − 0,00 = $24,200.00 (no negativa: el suelo no actúa)
  definition result.accounting_result equals $120,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $24,200.00
```

## 4. La frontera del tramo: base de 50.000,00 y de 50.000,01

El límite del primer tramo se lee en la DT 44.ª.2.a) i) y ii) (`:4920-4922`): «entre 0 y 50.000
euros, al tipo del 19 por ciento» y «la parte de base imponible restante, al tipo del 21 por ciento».
El límite pertenece al tramo inferior, así que en el límite exacto el segundo tramo aporta cero y los
dos puntos de frontera dan la misma cuota líquida que la base del límite.

| # | Base | Tramo 1 (19 %) | Tramo 2 (21 %) | Cuota íntegra = líquida |
| :--- | :--- | :--- | :--- | :--- |
| 4.1 | `$50,000.00` | `50.000,00 × 19 % = 9.500,00` | exceso 0 | `$9,500.00` |
| 4.2 | `$50,000.01` | `50.000,00 × 19 % = 9.500,00` (`50.000,01 × 19 % = 9.500,0019 → 9.500,00`) | `0,01 × 21 % = 0,0021 → 0,00` | `$9,500.00` |

```catala
#[test]
declaration scope Test_W4IS30LIQO_Scale_At_50_000:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Scale_At_50_000:
  # Frontera exacta del tramo de la DT 44.ª.2.a) i): base $50,000.00.
  # -- base = 50.000,00
  # -- cuota íntegra = 50.000,00 × 19 % = 9.500,00; segundo tramo sin exceso → $9,500.00
  # -- cuota líquida = $9,500.00
  definition result.accounting_result equals $50,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $9,500.00

#[test]
declaration scope Test_W4IS30LIQO_Scale_Over_50_000_By_One_Cent:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Scale_Over_50_000_By_One_Cent:
  # Un céntimo por encima del límite del tramo: base $50,000.01.
  # -- base = 50.000,01
  # -- cuota íntegra = 50.000,00 × 19 % (= 9.500,00) + 0,01 × 21 % (= 0,0021 → 0,00) = $9,500.00
  # -- la cuota no cambia en el céntimo siguiente al límite; cuota líquida = $9,500.00
  definition result.accounting_result equals $50,000.01
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $9,500.00
```

## 5. El tipo general del art. 29.1 con cifra de negocios de al menos 1.000.000,00

La escala exige una cifra de negocios del período anterior **inferior** a 1 millón de euros
(`:1546`), así que el millón exacto ya no entra en ella. La entidad es patrimonial (art. 5.2), lo que
la aparta del régimen del art. 101 (`:3244`), de modo que tampoco rige el 23 por ciento de la DT
44.ª.2.b); queda el tipo general del art. 29.1.

`base = 200.000,00 + 0,00 − 0,00 = 200.000,00`; `cuota íntegra = 200.000,00 × 25 % = $50,000.00`.

```catala
#[test]
declaration scope Test_W4IS30LIQO_General_Rate_25_Percent:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_General_Rate_25_Percent:
  # Art. 29.1, párrafo primero: tipo general del 25 por ciento.
  # -- cifra de negocios $1,000,000.00: no es «inferior a 1 millón» → no hay escala de la DT 44.ª.2
  # -- entidad patrimonial (art. 5.2) → fuera del art. 101 → tampoco el 23 por ciento de la DT 44.ª.2.b)
  # -- base = 200.000,00; cuota íntegra = 200.000,00 × 25 % = $50,000.00
  # -- acreditación nula: cuota líquida = 50.000,00 − 0,00 = $50,000.00
  definition result.accounting_result equals $200,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $1,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $50,000.00
```

## 6. El umbral del céntimo: base de 0,00 y base de 0,03

La base `$0.00` es un hecho posible (renta nula, sin correcciones y sin compensación): su cuota
íntegra es `$0.00` **determinada**, y la cuota líquida es `$0.00` porque no hay nada que minorar. Es
una cifra, no un bloqueo, y el contrato lo distingue del `Absent` de §8 y §9.

La base `$0.03` es positiva y su cuota se redondea al céntimo: `0,03 × 19 % = 0,0057`, que redondeado
al céntimo más próximo es `$0.01`. La cuota líquida hereda el céntimo.

| # | Base | Aritmética | Cuota íntegra = líquida |
| :--- | :--- | :--- | :--- |
| 6.1 | `$0.00` | `19 % × 0,00 = 0,00`; segundo tramo sin exceso | `$0.00` |
| 6.2 | `$0.03` | `0,03 × 19 % = 0,0057 → 0,01`; segundo tramo sin exceso | `$0.01` |

```catala
#[test]
declaration scope Test_W4IS30LIQO_Base_Zero:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Base_Zero:
  # Base $0.00: la cuota líquida es una cifra (cero), no un estado sin importe.
  # -- base = 0,00 + 0,00 (lista vacía) − 0,00 = $0.00
  # -- cuota íntegra = 19 % × 0,00 + 21 % × 0,00 = $0.00
  # -- cuota líquida = 0,00 − 0,00 = $0.00 (y no negativa)
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $0.00

#[test]
declaration scope Test_W4IS30LIQO_Base_Three_Cents:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Base_Three_Cents:
  # Redondeo al céntimo: base $0.03 al 19 por ciento.
  # -- base = 0,03
  # -- cuota íntegra = 0,03 × 19 % = 0,0057 → $0.01
  # -- cuota líquida = 0,01 − 0,00 = $0.01
  definition result.accounting_result equals $0.03
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $0.01
```

## 7. La composición completa: corrección negativa y compensación acreditadas

El art. 10.3 corrige el resultado contable con las correcciones de la ley y el art. 10.1 minora la
renta por la compensación de bases imponibles negativas, cuyo importe llega ya acotado por el límite
del art. 26.1 y acreditado por su dueño. Con la acreditación nula de bonificaciones y deducciones, la
cuota líquida es la cuota íntegra de la base resultante.

`base = 200.000,00 + (−30.000,00) − 20.000,00 = 150.000,00`

| Tramo | Aritmética | Importe |
| :--- | :--- | :--- |
| 0 a 50.000,00 al 19 % | `50.000,00 × 19 % = 9.500,00` | `$9,500.00` |
| resto al 21 % | `100.000,00 × 21 % = 21.000,00` | `$21,000.00` |
| cuota íntegra = líquida | `9.500,00 + 21.000,00` | `$30,500.00` |

```catala
#[test]
declaration scope Test_W4IS30LIQO_Scale_With_Correction_And_Offset:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Scale_With_Correction_And_Offset:
  # Art. 10.1 y 10.3: corrección negativa de $30,000.00 y compensación acreditada de $20,000.00.
  # -- base = 200.000,00 − 30.000,00 − 20.000,00 = $150,000.00
  # -- cuota íntegra = 50.000,00 × 19 % + 100.000,00 × 21 % = 9.500,00 + 21.000,00 = $30,500.00
  # -- acreditación nula: cuota líquida = $30,500.00
  definition result.accounting_result equals $200,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$30,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $20,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $800,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxDetermined
  assertion result.outcome.net_tax = Present content $30,500.00
```

## 8. Bonificaciones y deducciones presentes, y art. 30 bis: sin importe

El art. 30.2 minora la cuota íntegra con las bonificaciones y deducciones «que procedan». El contrato
no recibe sus importes, solo la acreditación, así que hay dos estados de bloqueo y ninguno publica
cifra:

- **`NetTaxAdjustmentsPresent`** cuando la acreditación es `NetTaxAdjustmentsPresentOrNotCertified`.
  La cuota íntegra sí se conoce (caso 8.1: `9.500,00 + 10.500,00 = $20,000.00`), pero la cuota líquida
  exige restar unas bonificaciones que no llegan como importe: se declara el estado y no se escribe
  `$0.00`, porque `$0.00` afirmaría que la minoración es nula, que es justo lo que no consta.
- **`Article30BisNotModeled`** cuando la entidad tributa al art. 30 bis (`:1644-1650`). El régimen
  mínimo acota la cuota líquida por abajo y reordena las deducciones; fuera de alcance, no hay cifra.
  El caso 8.2 lleva la acreditación nula y una base determinada y positiva para que el único bloqueo
  declarado sea el del art. 30 bis.

```catala
#[test]
declaration scope Test_W4IS30LIQO_Net_Adjustments_Present:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Net_Adjustments_Present:
  # Art. 30.2: hay bonificaciones y deducciones (o no consta que no las haya) → sin cuota líquida.
  # -- base = 100.000,00; la cuota íntegra sería 50.000,00 × 19 % + 50.000,00 × 21 %
  #           = 9.500,00 + 10.500,00 = $20,000.00
  # -- la minoración no llega como importe: el estado lo declara y no hay cifra que publicar
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsPresentOrNotCertified
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.NetTaxAdjustmentsPresent
  assertion result.outcome.net_tax = Absent

#[test]
declaration scope Test_W4IS30LIQO_Article_30_Bis_Not_Modeled:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Article_30_Bis_Not_Modeled:
  # Art. 30 bis: la entidad está obligada a la tributación mínima, que no está modelada.
  # -- base = 100.000,00 y acreditación nula: sin el art. 30 bis habría cuota líquida
  # -- con la tributación mínima fuera de alcance no hay cifra que publicar
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals true
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.Article30BisNotModeled
  assertion result.outcome.net_tax = Absent
```

## 9. La cuota íntegra que no se publica: base negativa y datos sin acreditar

Sin cuota íntegra del art. 30.1 no hay punto de partida para el art. 30.2, y el estado lo dice:
`GrossTaxNotDetermined`, con `net_tax = Absent`. Los tres casos tienen el único bloqueo en la cuota
íntegra, con la acreditación nula y sin art. 30 bis, para que no haya duda de qué condición se está
probando.

- **9.1 base negativa.** El art. 10.1 conserva el signo de la renta y el art. 26 (`:1478`) habla de
  «bases imponibles negativas»; el art. 30.1 no da cuota para una base negativa. El caso lleva el
  resultado contable negativo y la lista de correcciones vacía: `base = -50.000,00 + 0,00 − 0,00 =
  -50.000,00`.
- **9.2 agregado de correcciones declarado incompleto.** Si la acreditación del agregado es
  `AdjustmentsCertifiedIncomplete`, la base no es publicable aunque la aritmética se pueda escribir
  (`100.000,00 − 10.000,00 − 10.000,00 = 80.000,00`).
- **9.3 compensación sin el límite del art. 26.1 acreditado.** La base sería `100.000,00 − 10.000,00 =
  90.000,00`, pero la compensación no acredita su límite y este módulo no lo recalcula ni lo presume.

```catala
#[test]
declaration scope Test_W4IS30LIQO_Negative_Base:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Negative_Base:
  # Art. 10.1 y art. 26: base imponible negativa, sin correcciones.
  # -- base = -50.000,00 + 0,00 (lista vacía) − 0,00 = -$50,000.00
  # -- sin cuota íntegra no hay cuota líquida: ni una cifra ni un suelo de cero
  definition result.accounting_result equals -$50,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent

#[test]
declaration scope Test_W4IS30LIQO_Adjustments_Aggregate_Incomplete:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Adjustments_Aggregate_Incomplete:
  # El agregado de correcciones no está certificado completo: la base no es publicable.
  # -- ajustes = [−10.000,00]; compensación = 10.000,00 → la base sería 100.000,00 − 10.000,00
  #    − 10.000,00 = 80.000,00, pero no se publica
  # -- sin cuota íntegra no hay cuota líquida
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$10,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $10,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent

#[test]
declaration scope Test_W4IS30LIQO_Loss_Offset_Limit_Not_Certified:
  output result scope Lis_net_tax.LisNetTax

scope Test_W4IS30LIQO_Loss_Offset_Limit_Not_Certified:
  # El agregado está certificado, pero la compensación no acredita el límite del art. 26.1:
  # la base no se recalcula ni se presume y la cuota íntegra queda sin publicar.
  # -- base que se escribiría: 100.000,00 − 10.000,00 = 90.000,00 (no publicable)
  # -- sin cuota íntegra no hay cuota líquida
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $10,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  definition result.net_tax_adjustments_certification equals Lis_net_tax.LisNetTaxAdjustmentsCertification.NetTaxAdjustmentsCertifiedNil
  definition result.entity_subject_to_article_30_bis equals false
  assertion result.outcome.net_tax_status = Lis_net_tax.LisNetTaxStatus.GrossTaxNotDetermined
  assertion result.outcome.net_tax = Absent
```

## 10. Lo que este fichero no afirma, y por qué

1. **Ningún caso ejerce el suelo «en ningún caso podrá ser negativa».** Con las entradas modeladas,
   una cuota líquida negativa es imposible: cuando el art. 30.1 publica cuota, la base es no negativa
   y los tipos son positivos, así que la cuota íntegra es `≥ $0.00`; y cuando la base es negativa no
   hay cuota íntegra que minorar (§9.1). La minoración que podría hundir la cuota por debajo de cero
   son las bonificaciones y deducciones, que el contrato no recibe como importe. Los casos con cifra
   (§3 a §7) afirman, por tanto, una cuota líquida que coincide con la cuota íntegra y que es no
   negativa, pero el suelo queda como cota no ejercitada. Queda como duda del cierre si el contrato
   quiere un caso en que la cota muerda: no se puede escribir sin inventar una entrada que la spec
   congelada no declara (`AGENTS.md` §1.1 y §1.2).
2. **No se prueba la prelación entre dos bloqueos simultáneos.** ¿Qué publica la entidad que tributa
   al art. 30 bis y además no acredita que no haya deducciones, o cuyo agregado de correcciones está
   incompleto? La spec congelada enumera los cuatro estados pero no ordena sus condiciones, así que
   todos los casos de bloqueo de este fichero llevan **un solo** bloqueo activo (§8.1, §8.2, §9.1 a
   §9.3) y el fichero no presume el orden. Queda como duda del cierre.
3. **El art. 30 bis no se modela.** Solo se declara el estado. Ni el porcentaje del 15 por ciento, ni
   las reglas de su apartado 2, ni la cuota líquida mínima de las cooperativas (`:1644-1650`) se
   prueban aquí: pertenecen a un ticket propio.
4. **`LisAdjustmentsCertification` y `LisLossOffsetLimitCertification` se usan, no se prueban.** Son
   del contrato de la base imponible (`Lis_taxable_base`); aquí solo se comprueba que su falta
   impide publicar la cuota líquida (§9.2 y §9.3).
5. **No se prueban las cuantías de 2025, 2027 y 2028 de la DT 44.ª** (apartados 1, 3 y 4): todos los
   casos se leen como períodos iniciados dentro de 2026, que es la redacción fijada. Tampoco el 15 por
   ciento de las entidades de nueva creación del art. 29.1: todos los casos son entidades ya
   existentes (`entity_is_newly_created = false`, ordinal `0`).
6. **Ningún pago fraccionado ni deuda tributaria.** El art. 40 y el art. 41 consumen esta cuota como
   dato del llamador y no se recalculan aquí.
