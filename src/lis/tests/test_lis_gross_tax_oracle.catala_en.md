> Using Lis_gross_tax
> Using Lis_taxable_base

# Tests (Oracle) — W4-IS-30 Cuota íntegra del art. 30.1: la base del art. 10 gravada al tipo del art. 29.1 con la DT 44.ª.2

Oracle ciego del ticket `W4-IS-30` (art. 30.1 de la LIS, compuesto con la base imponible del art. 10
—`W4-IS-07`, `LisTaxableBase`— y el tipo del art. 29.1 con las especialidades de la DT 44.ª.2
—`W4-IS-06`, `LisTaxRate`—). Los valores esperados de este fichero están deducidos **a mano** del
texto fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del
módulo ni de una lectura del código del Coder (`AGENTS.md` §5.2): el módulo `Lis_gross_tax` no está en
esta rama, así que el fichero se escribe sin ejecutarlo y su `clerk test` queda pendiente del cruce
ciego (`AGENTS.md` §5.13).

Texto fijado: `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (BOE-A-2014-12328, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 1636-1638 (art. 30.1), 1640 (art. 30.2, fuera de
alcance), 1544-1588 (art. 29.1), 390-396 (art. 10.1 y 10.3) y 4916-4928 (DT 44.ª.2). La interfaz que
se prueba es la `catala-metadata` congelada del ticket: los doce campos de entrada y las tres salidas
`outcome`, `single_tax_rate_applies` y `scale_applies`.

## 1. El precepto que se prueba y lo que queda fuera

Art. 30.1, párrafo primero (`:1636`), copiado literalmente: «Se entenderá por cuota íntegra la
cantidad resultante de aplicar a la base imponible el tipo de gravamen.» El párrafo segundo (`:1638`)
remite la cuota íntegra a la base minorada o incrementada por las cantidades del art. 105; el ticket
**no modela** esas cantidades y por eso su entrada `entity_applies_article_105` existe: cuando vale
cierto no hay importe (§11).

Art. 30.2 (`:1640`), «Sobre la cuota íntegra se aplicarán las bonificaciones y deducciones que
procedan …, dando lugar a la cuota líquida …, que, en ningún caso, podrá ser negativa», **no se
prueba aquí**: el contrato solo tiene `gross_tax` y ningún caso de este fichero afirma una cuota
líquida. Escribirla sería inventar una salida que la spec congelada no declara.

La cuota íntegra se compone de dos piezas ya fusionadas:

| Pieza | Módulo | Artículo | Cómo entra |
| :--- | :--- | :--- | :--- |
| Base imponible | `Lis_taxable_base.LisTaxableBase` | 10.1 y 10.3 | resultado contable + correcciones − compensación, solo con el agregado certificado completo y el límite del art. 26.1 acreditado |
| Tipo de gravamen | `Lis_tax_rate.LisTaxRate` | 29.1 y DT 44.ª.2 | 25 % general, escala 19/21 %, 23 % del art. 101 y 15 % de nueva creación |

Las cuantías de 2026 son las de la DT 44.ª.2.a) y b) (`:4916-4928`): «Por la parte de base imponible
comprendida entre 0 y 50.000 euros, al tipo del 19 por ciento», «Por la parte de base imponible
restante, al tipo del 21 por ciento» y «Las entidades que cumplan las previsiones previstas en el
artículo 101 de esta ley tributarán al 23 %». El 25 % general y el 15 % de nueva creación son los del
cuerpo del art. 29.1. Los apartados 1, 3 y 4 de la DT 44.ª (2025, 2027 y 2028) no se prueban: los
períodos de este fichero se leen todos como iniciados dentro de 2026, que es la redacción que el
módulo transcribe (ADR 011 §1).

## 2. Cómo se calculan las cifras de este fichero

1. **Base imponible (art. 10.1 y 10.3).** Renta del período = resultado contable + suma de las
   correcciones (`LisTaxAdjustment`, con su signo); base = renta − compensación ya acreditada. Son una
   suma y una resta de `money`, sin producto ni división.
2. **Régimen de tipo.** Manda la cadena de excepciones del contrato de `LisTaxRate`: el 25 % general
   cede ante el 23 % del art. 101; el 23 % cede ante la escala cuando la cifra de negocios del período
   anterior es **inferior** a 1 millón de euros (ADR 003 §1.1: «inferior a N» es `< N`, así que el
   millón exacto ya no entra en la escala); y el 15 % de nueva creación no cede ante ninguno, porque el
   precepto lo reserva para cuando la entidad no deba tributar a un tipo inferior y 15 < 19 < 21 < 23.
3. **Cuota con tipo único.** Un solo producto `tipo × base`, redondeado al céntimo.
4. **Cuota con escala (DT 44.ª.2.a).** El primer tramo es `19 % × min(base, límite)` y el segundo
   `21 % × max(base − límite, 0)`, con el límite igual a `50.000 × días ÷ 365` cuando el período dura
   menos del año y a `$50,000.00` cuando dura el año entero. Cada tramo lo publica y lo suma
   `Fiscal_math.ProgressiveScale`, que redondea **cada producto y cada suma** al céntimo (redondeo
   nativo de `money`, documentado en `Fiscal_math` §4); la cuota no es el redondeo de una suma exacta.
   El corpus solo admite esa lectura: `Fiscal_math` §4.3 dice que una amplitud con céntimos impares
   «se documenta y se fija con un caso en los tests», y eso es exactamente el caso de 90 días con base
   `$20,000.00` de §6, cuya cuota por tramos es `$3,953.43` frente a los `$3,953.42` que daría un
   único redondeo final.
5. **Sin importe donde la ley no da cifra.** Una base negativa no se acota a `$0` (no hay base de un
   céntimo negativo que la ley grave, y el art. 10.1 conserva el signo), así que no publica cuota; y
   los estados de base no determinada publican `Absent`, nunca `$0.00`.

| Estado | Cuándo | `gross_tax` |
| :--- | :--- | :--- |
| `GrossTaxDetermined` | base determinada y positiva o cero, y régimen de tipo resuelto | `Present content …` (puede ser `$0.00`) |
| `TaxableBaseNotDetermined` | agregado de correcciones incompleto o límite del art. 26.1 sin acreditar | `Absent` |
| `TaxableBaseNotPositive` | base imponible negativa (art. 10.1 y art. 26) | `Absent` |
| `Article105AdjustmentNotModeled` | la entidad aplica el art. 105 (reserva de nivelación) | `Absent` |
| `TaxRateRegimeIndeterminate` | ningún régimen de tipo alcanza a la entidad | `Absent` (ver §12) |

Todos los casos llevan las doce entradas del contrato, con `adjustments_certification` y
`loss_offset_limit_certification` acreditadas salvo en los casos de estado sin importe; y todos los
importes son sintéticos y redondos, sin dato personal alguno.

## 3. El umbral `$0`: base cero y base de un céntimo

La base `$0.00` es un hecho posible (art. 10.1: renta nula y sin compensación) y su cuota íntegra es
`$0.00` **determinada**: es una cifra, no la ausencia de cifra, y el contrato lo dice expresamente. La
base `$0.01` sí es positiva, pero su cuota se redondea a cero. No se prueba `-$0.01`: no hay base de un
céntimo negativo que la ley grave, y la base negativa va en §7 con su estado propio.

| # | Base | Aritmética | Cuota |
| :--- | :--- | :--- | :--- |
| 3.1 | `$0.00` | `19 % × 0,00 = 0,00`; segundo tramo sin exceso | `$0.00` |
| 3.2 | `$0.01` | `0,01 × 19 % = 0,0019 → 0,00` | `$0.00` |
| 3.3 | `$0.03` | `0,03 × 19 % = 0,0057 → 0,01` (redondeo al céntimo, que es el caso de redondeo del ticket) | `$0.01` |

```catala
#[test]
declaration scope Test_W4IS30_Base_Zero:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Base_Zero:
  # Art. 30.1 y art. 10.1: base $0.00 con el agregado certificado y sin compensación.
  # -- base = 0,00 + 0,00 (lista vacía) − 0,00 = $0.00
  # -- régimen: cifra de negocios $0.00 < 1 M y entidad no patrimonial → escala 19/21
  # -- cuota = 19 % × 0,00 + 21 % × 0,00 = $0.00, determinada (es una cifra, no un estado sin base)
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $0.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Base_One_Cent:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Base_One_Cent:
  # Art. 30.1 y DT 44.ª.2.a) i): base $0.01 al 19 por ciento.
  # -- base = 0,01
  # -- cuota = 0,01 × 19 % = 0,0019 → $0.00 al céntimo (base positiva, cuota nula pero determinada)
  definition result.accounting_result equals $0.01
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $0.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Rounding_Three_Cents:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Rounding_Three_Cents:
  # Redondeo del céntimo: base $0.03 al 19 por ciento.
  # -- base = 0,03
  # -- cuota = 0,03 × 19 % = 0,0057 → $0.01 (alejándose de cero, redondeo nativo de money)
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $0.01
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

## 4. El umbral `$50,000.00` de la escala de la DT 44.ª.2

El límite del primer tramo se lee en la DT 44.ª.2.a) i) y ii) (`:4918-4922`): «entre 0 y 50.000
euros, al tipo del 19 por ciento» y «la parte de base imponible restante, al tipo del 21 por ciento».
El límite pertenece al tramo inferior (ADR 003 §1.2), así que en el límite la cuota es la del 19 por
ciento y el tramo alto aporta cero. Los tres puntos de frontera dan la misma cuota, que es la prueba
de que el límite no se grava dos veces; el cuarto caso comprueba que el tramo del 21 por ciento sí
existe.

| # | Base | Tramo 1 (19 %) | Tramo 2 (21 %) | Cuota |
| :--- | :--- | :--- | :--- | :--- |
| 4.1 | `$49,999.99` | `49.999,99 × 19 % = 9.499,9981 → 9.500,00` | exceso 0 | `$9,500.00` |
| 4.2 | `$50,000.00` | `50.000,00 × 19 % = 9.500,00` | exceso 0 | `$9,500.00` |
| 4.3 | `$50,000.01` | `9.500,00` | `0,01 × 21 % = 0,0021 → 0,00` | `$9,500.00` |
| 4.4 | `$60,000.00` | `9.500,00` | `10.000,00 × 21 % = 2.100,00` | `$11,600.00` |

```catala
#[test]
declaration scope Test_W4IS30_Scale_49_999_99:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Scale_49_999_99:
  # Frontera inferior del tramo del 19 por ciento: base $49,999.99 (u − 0,01).
  # -- base = 49.999,99; límite del primer tramo = $50,000.00 (período de 365 días)
  # -- cuota = 49.999,99 × 19 % = 9.499,9981 → 9.500,00; segundo tramo sin exceso → $9,500.00
  definition result.accounting_result equals $49,999.99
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Scale_50_000_00:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Scale_50_000_00:
  # Frontera exacta del tramo: base $50,000.00 (u).
  # -- cuota = 50.000,00 × 19 % = 9.500,00; exceso del segundo tramo = 0 → $9,500.00
  definition result.accounting_result equals $50,000.00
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Scale_50_000_01:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Scale_50_000_01:
  # Frontera superior del tramo: base $50,000.01 (u + 0,01).
  # -- cuota = 9.500,00 + (0,01 × 21 % = 0,0021 → 0,00) = $9,500.00 (la cuota no se mueve en el límite)
  definition result.accounting_result equals $50,000.01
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Scale_60_000_00:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Scale_60_000_00:
  # Escala completa por encima del límite: base $60,000.00.
  # -- cuota = 50.000,00 × 19 % + 10.000,00 × 21 % = 9.500,00 + 2.100,00 = $11,600.00
  definition result.accounting_result equals $60,000.00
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $11,600.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

## 5. El umbral `$1,000,000.00` de la cifra de negocios del art. 29.1

El art. 29.1 y la DT 44.ª.2.a) dicen **inferior** a 1 millón de euros: `$999,999.99` usa la escala y
`$1,000,000.00` no (ADR 003 §1.1). Por encima del umbral, el tipo es el 23 por ciento de la DT 44.ª.2.b)
mientras la entidad cumpla el art. 101 (cifra inferior a 10 millones, art. 101.1).

El caso del millón exacto se prueba **dos veces**, porque en el umbral exacto el régimen depende de
la segunda condición y no solo de la cifra: con `entity_is_asset_holding_entity = true` la entidad
está apartada por el párrafo segundo del art. 101.1 y por el último párrafo del art. 29.1, de modo que
`entity_meets_article_101` vale falso y el resultado es el 25 por ciento general (caso 5.2); con la
entidad dentro del art. 101, el mismo millón exacto queda fuera de la escala (que exige ser
«inferior») y tributa al 23 por ciento de la DT 44.ª.2.b) (caso 5.3).

| # | Cifra de negocios | art. 101 | Base | Régimen | Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 5.1 | `$999,999.99` | true | `$999,999.99` | escala 19/21 | `9.500,00 + 949.999,99 × 21 % = 9.500,00 + 199.500,00` → `$209,000.00` |
| 5.2 | `$1,000,000.00` | false (patrimonial) | `$1,000,000.00` | 25 % general | `1.000.000,00 × 25 % = $250,000.00` |
| 5.3 | `$1,000,000.00` | true | `$100,000.00` | 23 % art. 101 | `100.000,00 × 23 % = $23,000.00` |
| 5.4 | `$1,000,000.01` | true | `$100,000.00` | 23 % art. 101 | `100.000,00 × 23 % = $23,000.00` |

```catala
#[test]
declaration scope Test_W4IS30_Turnover_999_999_99_Scale:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Turnover_999_999_99_Scale:
  # Cifra de negocios $999,999.99 «inferior a 1 millón» → escala de la DT 44.ª.2.a).
  # -- base = 999.999,99
  # -- cuota = 50.000,00 × 19 % + 949.999,99 × 21 % = 9.500,00 + 199.499,9979 → 9.500,00 + 199.500,00
  #           = $209,000.00
  definition result.accounting_result equals $999,999.99
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $999,999.99
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $209,000.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Turnover_1_000_000_00_General_Rate:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Turnover_1_000_000_00_General_Rate:
  # Cifra de negocios $1,000,000.00: no es «inferior a 1 millón» → no hay escala.
  # Entidad patrimonial del art. 5.2 → el art. 101.1 párrafo 2.º la aparta del régimen de reducida
  # dimensión y el último párrafo del art. 29.1 de la escala; queda el tipo general.
  # -- base = 1.000.000,00
  # -- cuota = 1.000.000,00 × 25 % = $250,000.00
  definition result.accounting_result equals $1,000,000.00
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $250,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Turnover_1_000_000_00_Article_101:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Turnover_1_000_000_00_Article_101:
  # El millón exacto con la entidad dentro del art. 101 (no patrimonial): no hay escala, porque
  # «inferior a 1 millón» es estricto, y sí hay 23 por ciento de la DT 44.ª.2.b).
  # -- base = 100.000,00
  # -- cuota = 100.000,00 × 23 % = $23,000.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $1,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $23,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Turnover_1_000_000_01_Article_101:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Turnover_1_000_000_01_Article_101:
  # Cifra de negocios $1,000,000.01 > 1 M y < 10 M: entidad del art. 101 → DT 44.ª.2.b) al 23 %.
  # -- base = 100.000,00
  # -- cuota = 100.000,00 × 23 % = $23,000.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $1,000,000.01
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $23,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true
```

## 6. Duración del período: 365, 180 y 90 días (prorrateo del primer tramo)

La DT 44.ª.2.a), párrafo segundo (`:4924`): «Cuando el período impositivo tenga una duración inferior
al año, la parte de la base imponible que tributará al tipo del 19 por ciento será la resultante de
aplicar a 50.000 euros la proporción en la que se hallen el número de días del período impositivo
entre 365 días, o la base imponible del período impositivo cuando esta fuera inferior.» El límite se
compone en `decimal` y se redondea **una sola vez**, al construir el tramo, que es `money`
(ADR 003 §3.d):

| Días | `50.000 × días ÷ 365` | Límite publicado |
| :--- | :--- | :--- |
| 365 | `50.000,00` | `$50,000.00` (tramo entero; el párrafo no llega a aplicarse) |
| 180 | `24.657,5342465…` | `$24,657.53` |
| 90 | `12.328,7671232…` | `$12,328.77` |
| 0 | `0,00` | `$0.00` |

**`zero_divisor`.** El módulo no divide por ninguna entrada: el único divisor de la regla es el 365
del texto, que es una constante del precepto y no un campo del llamador, y lo consume `LisTaxRate`
para publicar el primer tramo. La entrada que sí puede valer cero es `tax_period_days`, y el caso 6.6
la lleva a `0` para fijar que la proporción colapsa a cero sin ninguna división por cero: entonces el
tramo del 19 por ciento tiene amplitud `$0.00` y toda la base cae en el 21 por ciento. Un período de
cero días no existe en el art. 27, así que el caso es la frontera del entero de entrada, no un
supuesto liquidable.

| # | Días | Base | Límite | Aritmética | Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 6.1 | 365 | `$50,000.00` | `$50,000.00` | `50.000,00 × 19 % = 9.500,00` | `$9,500.00` |
| 6.2 | 180 | `$30,000.00` | `$24,657.53` | `24.657,53 × 19 % = 4.684,9307 → 4.684,93` + `5.342,47 × 21 % = 1.121,9187 → 1.121,92` | `$5,806.85` |
| 6.3 | 180 | `$20,000.00` | `$24,657.53` | la base no llega al límite («o la base imponible … cuando esta fuera inferior»): `20.000,00 × 19 % = 3.800,00` | `$3,800.00` |
| 6.4 | 90 | `$10,000.00` | `$12,328.77` | `10.000,00 × 19 % = 1.900,00` | `$1,900.00` |
| 6.5 | 90 | `$20,000.00` | `$12,328.77` | `12.328,77 × 19 % = 2.342,4663 → 2.342,47` + `7.671,23 × 21 % = 1.610,9583 → 1.610,96` | `$3,953.43` |
| 6.6 | 0 | `$100,000.00` | `$0.00` | `0,00 × 19 % = 0,00` + `100.000,00 × 21 % = 21.000,00` | `$21,000.00` |

El caso 6.5 es el único del fichero en que el redondeo por tramos y un único redondeo final difieren:
la suma exacta es `3.953,4246`, que redondeada de una vez daría `$3,953.42`. Se afirma `$3,953.43`
porque es lo que resulta de la regla del corpus (`Fiscal_math` §4: cada producto y cada suma redondean
al céntimo) y porque `Fiscal_math` §4.3 manda fijar con un caso esa desviación de amplitud con
céntimos impares; el valor alternativo se deja escrito aquí para que el cruce ciego distinga una
divergencia de redondeo de un error de escala. Los demás casos del fichero dan el mismo importe por
las dos vías.

```catala
#[test]
declaration scope Test_W4IS30_Period_365_Days:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Period_365_Days:
  # Período de 365 días: el tramo del 19 por ciento es el entero de $50,000.00.
  # -- base = 50.000,00
  # -- cuota = 50.000,00 × 19 % = $9,500.00
  definition result.accounting_result equals $50,000.00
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $9,500.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Period_180_Days:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Period_180_Days:
  # Período de 180 días: límite = 50.000 × 180 ÷ 365 = 24.657,5342465… → $24,657.53.
  # -- base = 30.000,00
  # -- cuota = 24.657,53 × 19 % = 4.684,9307 → 4.684,93
  #          + 5.342,47 × 21 % = 1.121,9187 → 1.121,92  => $5,806.85
  definition result.accounting_result equals $30,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 180
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $5,806.85
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Period_180_Days_Below_Ratio:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Period_180_Days_Below_Ratio:
  # Segundo término de la regla del prorrateo: «o la base imponible del período impositivo cuando
  # esta fuera inferior». Con base $20,000.00 por debajo del límite de $24,657.53, todo tributa al 19 %.
  # -- cuota = 20.000,00 × 19 % = $3,800.00
  definition result.accounting_result equals $20,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 180
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $3,800.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Period_90_Days:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Period_90_Days:
  # Período de 90 días: límite = 50.000 × 90 ÷ 365 = 12.328,7671232… → $12,328.77.
  # -- base = 10.000,00, por debajo del límite → todo al 19 por ciento
  # -- cuota = 10.000,00 × 19 % = $1,900.00
  definition result.accounting_result equals $10,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 90
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $1,900.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Period_90_Days_Two_Brackets:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Period_90_Days_Two_Brackets:
  # Período de 90 días con la base por encima del límite prorrateado ($12,328.77).
  # -- cuota = 12.328,77 × 19 % = 2.342,4663 → 2.342,47
  #          + 7.671,23 × 21 % = 1.610,9583 → 1.610,96  => $3,953.43
  # La suma exacta (3.953,4246) redondeada una sola vez daría $3,953.42: ver §6 del fichero.
  definition result.accounting_result equals $20,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 90
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $3,953.43
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Period_Zero_Days:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Period_Zero_Days:
  # Clase de borde `zero_divisor`: el único divisor de la regla es el 365 del texto, constante y no
  # campo del llamador. La entrada que puede valer cero es `tax_period_days`.
  # -- límite = 50.000 × 0 ÷ 365 = $0.00 → el tramo del 19 por ciento tiene amplitud nula
  # -- base = 100.000,00, íntegra en el tramo del 21 por ciento
  # -- cuota = 0,00 × 19 % + 100.000,00 × 21 % = $21,000.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 0
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $21,000.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

## 7. Base imponible negativa: `negative_money` sin importe de cuota

El art. 10.1 conserva el signo de la base y el art. 26 habla de «bases imponibles negativas»: una base
negativa no se acota a `$0` (ADR 003 §4.1). El art. 30.1 no da cuota para una base negativa y el
contrato tiene para eso el estado `TaxableBaseNotPositive`, que no publica importe. El caso lleva un
literal negativo en el resultado contable y otro en la corrección, para que la clase `negative_money`
se vea en las dos posiciones.

`base = -50.000,00 + (-10.000,00) − 0,00 = -60.000,00` → sin cuota: `gross_tax = Absent`.

```catala
#[test]
declaration scope Test_W4IS30_Negative_Base:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Negative_Base:
  # Art. 10.1 y art. 26: base negativa. No hay cuota íntegra que publicar.
  # -- base = -50.000,00 + (-10.000,00) − 0,00 = -$60,000.00 (el signo se conserva)
  definition result.accounting_result equals -$50,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$10,000.00 }]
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.TaxableBaseNotPositive
  assertion result.outcome.gross_tax = Absent
```

## 8. Lista de correcciones vacía y de un solo elemento

El art. 10.3 corrige el resultado contable «mediante la aplicación de los preceptos establecidos en
esta Ley»: si no hay ninguna corrección que aplicar, la lista llega vacía; si hay una, llega de un
elemento. Los dos extremos dan la misma base cuando el resultado contable y la corrección se
compensan, y la cuota es la misma: `100.000,00 × 19 % + 50.000,00 × 21 % = 9.500,00 + 10.500,00 =
$20,000.00`.

```catala
#[test]
declaration scope Test_W4IS30_Empty_Adjustments_List:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Empty_Adjustments_List:
  # Lista de correcciones vacía: sin corrección que aplicar al resultado contable.
  # -- base = 100.000,00 + 0,00 (lista vacía) − 0,00 = $100,000.00
  # -- cuota = 50.000,00 × 19 % + 50.000,00 × 21 % = 9.500,00 + 10.500,00 = $20,000.00
  definition result.accounting_result equals $100,000.00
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $20,000.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Singleton_Adjustment_List:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Singleton_Adjustment_List:
  # Lista de correcciones de un solo elemento: corrección positiva de $20,000.00 (art. 10.3).
  # -- base = 80.000,00 + 20.000,00 − 0,00 = $100,000.00
  # -- cuota = 9.500,00 + 10.500,00 = $20,000.00 (la misma que con la lista vacía)
  definition result.accounting_result equals $80,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $20,000.00 }]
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
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $20,000.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

## 9. Los regímenes de tipo del art. 29.1 con la DT 44.ª.2

Los cinco supuestos del art. 29.1, cada uno con su base, y la prelación entre ellos:

| # | Supuesto | Entradas | Tipo | Base | Cuota |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 9.1 | General | cifra `$10,000,000.00` (no inferior a 10 M → fuera del art. 101) | 25 % | `$100,000.00` | `100.000,00 × 25 % = $25,000.00` |
| 9.2 | Art. 101 | cifra `$2,000,000.00`, art. 101 true | 23 % | `$100,000.00` | `100.000,00 × 23 % = $23,000.00` |
| 9.3 | Nueva creación, ordinal 1 | cifra `$500,000.00`, art. 101 true, nueva creación, ordinal 1 | 15 % | `$40,000.00` | `40.000,00 × 15 % = $6,000.00` |
| 9.4 | Nueva creación, ordinal 2 | ídem, ordinal 2 | 15 % | `$10,000.00` | `10.000,00 × 15 % = $1,500.00` |
| 9.5 | Nueva creación, ordinal 3 | ídem, ordinal 3 (ya no es «el siguiente») | escala 19/21 | `$40,000.00` | `40.000,00 × 19 % = $7,600.00` |
| 9.6 | Patrimonial del art. 5.2 | cifra `$500,000.00`, art. 101 false, patrimonial | 25 % | `$40,000.00` | `40.000,00 × 25 % = $10,000.00` |
| 9.7 | Escala frente al art. 101 | cifra `$800,000.00`, art. 101 true | escala 19/21 | `$100,000.00` | `9.500,00 + 10.500,00 = $20,000.00` |

El 15 por ciento gana a la escala y al 23 por ciento porque el párrafo séptimo del art. 29.1 lo reserva
para cuando la entidad no deba tributar a un tipo inferior y 15 < 19 < 21 < 23; y la escala gana al 23
por ciento porque el apartado a) de la DT 44.ª.2 es la regla especial dentro de las entidades que
cumplen el art. 101 (su cifra es inferior a 10 millones por definición). El caso 9.7 es el que fija esa
prelación; el 9.5 fija que la escala vuelve cuando la entidad deja de ser «de nueva creación» a estos
efectos; y el 9.6 fija que la entidad patrimonial se queda en el 25 por ciento aunque su cifra esté por
debajo del millón (último párrafo del art. 29.1).

```catala
#[test]
declaration scope Test_W4IS30_Rate_General_25_Percent:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Rate_General_25_Percent:
  # Art. 29.1, párrafo primero: tipo general del 25 por ciento.
  # -- cifra de negocios $10,000,000.00: no es inferior a 10 millones → no cumple el art. 101
  # -- base = 100.000,00; cuota = 100.000,00 × 25 % = $25,000.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $10,000,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $25,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Rate_Article_101_23_Percent:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Rate_Article_101_23_Percent:
  # DT 44.ª.2.b): las entidades del art. 101 tributan al 23 por ciento en 2026.
  # -- cifra de negocios $2,000,000.00 (entre 1 y 10 millones), art. 101 true
  # -- base = 100.000,00; cuota = 100.000,00 × 23 % = $23,000.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $2,000,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $23,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Rate_New_Creation_15_Ordinal_1:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Rate_New_Creation_15_Ordinal_1:
  # Art. 29.1, párrafo séptimo: 15 por ciento en el primer período con base positiva.
  # -- cifra $500,000.00 con art. 101 true: sin el 15 % regiría la escala del 19 y el 21 por ciento
  # -- 15 < 19 → el tipo de nueva creación prevalece («excepto si … deban tributar a un tipo inferior»)
  # -- base = 40.000,00; cuota = 40.000,00 × 15 % = $6,000.00
  definition result.accounting_result equals $40,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 1
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $6,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Rate_New_Creation_15_Ordinal_2:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Rate_New_Creation_15_Ordinal_2:
  # Art. 29.1, párrafo séptimo: el 15 por ciento alcanza también al período siguiente (ordinal 2).
  # -- base = 10.000,00; cuota = 10.000,00 × 15 % = $1,500.00
  definition result.accounting_result equals $10,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 2
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $1,500.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Rate_New_Creation_Ordinal_3_Scale:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Rate_New_Creation_Ordinal_3_Scale:
  # Art. 29.1, párrafo séptimo: el 15 por ciento solo rige «en el primer período impositivo en que
  # la base imponible resulte positiva y en el siguiente». En el ordinal 3 vuelve la escala.
  # -- base = 40.000,00 (por debajo del límite de $50,000.00) → todo al 19 por ciento
  # -- cuota = 40.000,00 × 19 % = $7,600.00
  definition result.accounting_result equals $40,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals true
  definition result.positive_base_period_ordinal_as_new_entity equals 3
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $7,600.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false

#[test]
declaration scope Test_W4IS30_Asset_Holding_Entity_Out_Of_Scale:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Asset_Holding_Entity_Out_Of_Scale:
  # Último párrafo del art. 29.1: los tipos del 20, del 17 y del 15 por ciento —y, por la remisión
  # de la DT 44.ª.2, el 19, el 21 y el 23— no alcanzan a la entidad patrimonial del art. 5.2.
  # -- cifra $500,000.00 < 1 M, pero patrimonial → ni escala ni art. 101; queda el tipo general
  # -- base = 40.000,00; cuota = 40.000,00 × 25 % = $10,000.00
  definition result.accounting_result equals $40,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $500,000.00
  definition result.entity_meets_article_101 equals false
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals true
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $10,000.00
  assertion result.scale_applies = false
  assertion result.single_tax_rate_applies = true

#[test]
declaration scope Test_W4IS30_Scale_Beats_Article_101:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Scale_Beats_Article_101:
  # Prelación DT 44.ª.2.a) sobre DT 44.ª.2.b): una entidad con cifra de negocios inferior a 1 millón
  # cumple también el art. 101 (es inferior a 10 millones), y rige la escala porque es la regla especial.
  # -- cifra $800,000.00, art. 101 true → escala del 19 y el 21 por ciento
  # -- base = 100.000,00; cuota = 9.500,00 + 10.500,00 = $20,000.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $800,000.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $20,000.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

## 10. La compensación de bases imponibles negativas, ya acreditada

El art. 10.1 minora la renta por «la compensación de bases imponibles negativas de períodos
impositivos anteriores». El importe llega ya acotado por el límite del art. 26.1, que aplica su dueño
(`W4-IS-05`): este módulo solo lo resta. `base = 100.000,00 − 30.000,00 = 70.000,00`;
`9.500,00 + 20.000,00 × 21 % = 9.500,00 + 4.200,00 = $13,700.00`.

```catala
#[test]
declaration scope Test_W4IS30_Loss_Offset_Applies:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Loss_Offset_Applies:
  # Art. 10.1: compensación ya acreditada con el límite del art. 26.1 aplicado por su dueño.
  # -- base = 100.000,00 − 30.000,00 = $70,000.00
  # -- cuota = 50.000,00 × 19 % + 20.000,00 × 21 % = 9.500,00 + 4.200,00 = $13,700.00
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $30,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.GrossTaxDetermined
  assertion result.outcome.gross_tax = Present content $13,700.00
  assertion result.scale_applies = true
  assertion result.single_tax_rate_applies = false
```

## 11. Estados sin importe: base no determinada y art. 105 fuera de alcance

El contrato publica la cuota solo cuando hay base certificada y el régimen de tipo está resuelto. Un
agregado de correcciones que el llamador declara incompleto (ADR 038 §17.2) y una compensación sin el
límite del art. 26.1 acreditado llevan al mismo estado `TaxableBaseNotDetermined` con `gross_tax =
Absent`: es un hecho que falta, no un `$0.00`. La reserva de nivelación del art. 105 es el supuesto del
párrafo segundo del art. 30.1 y **no está modelada**, así que la entidad que la aplica declara
`Article105AdjustmentNotModeled` y tampoco publica importe.

```catala
#[test]
declaration scope Test_W4IS30_Adjustments_Not_Certified:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Adjustments_Not_Certified:
  # El agregado de correcciones no está certificado completo: la aritmética sería posible, pero no
  # hay base publicable y por tanto no hay cuota íntegra.
  # -- adjustments_certification = AdjustmentsCertifiedIncomplete → TaxableBaseNotDetermined
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals [
    Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$10,000.00 }]
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $10,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.TaxableBaseNotDetermined
  assertion result.outcome.gross_tax = Absent

#[test]
declaration scope Test_W4IS30_Loss_Offset_Limit_Not_Certified:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Loss_Offset_Limit_Not_Certified:
  # El agregado sí está certificado, pero la compensación no acredita el límite del art. 26.1: la
  # base no lo recalcula ni lo presume (ADR 038 §17.2) → TaxableBaseNotDetermined y sin cuota.
  definition result.accounting_result equals $100,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals Lis_taxable_base.LisAdjustmentsCertification.AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $10,000.00
  definition result.loss_offset_limit_certification equals Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  definition result.net_turnover_previous_period equals $0.00
  definition result.entity_meets_article_101 equals true
  definition result.entity_is_newly_created equals false
  definition result.positive_base_period_ordinal_as_new_entity equals 0
  definition result.entity_is_asset_holding_entity equals false
  definition result.tax_period_days equals 365
  definition result.entity_applies_article_105 equals false
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.TaxableBaseNotDetermined
  assertion result.outcome.gross_tax = Absent

#[test]
declaration scope Test_W4IS30_Article_105_Not_Modeled:
  output result scope Lis_gross_tax.LisGrossTax

scope Test_W4IS30_Article_105_Not_Modeled:
  # Art. 30.1, párrafo segundo: la cuota íntegra de la entidad que aplica el art. 105 (reserva de
  # nivelación) exige las cantidades de ese artículo, que no están modeladas. La base sería determinada
  # y positiva (100.000,00) y aun así no hay cuota: el estado lo declara.
  definition result.accounting_result equals $100,000.00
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
  definition result.entity_applies_article_105 equals true
  assertion result.outcome.gross_tax_status = Lis_gross_tax.LisGrossTaxStatus.Article105AdjustmentNotModeled
  assertion result.outcome.gross_tax = Absent
```

## 12. Lo que este fichero no afirma, y por qué

1. **`TaxRateRegimeIndeterminate` no tiene caso.** Es un estado del contrato congelado, pero ningún
   valor de las doce entradas lo alcanza a través de `LisTaxRate`, que siempre publica un régimen:
   `single_tax_rate_applies` vale cierto por defecto y solo pasa a falso cuando rige la escala, cuyo
   `scale_applies` es entonces cierto. Para llegar al estado haría falta un régimen de tipo que no
   existe, y el fichero no lo inventa (`AGENTS.md` §1.1 y §1.2). Queda como duda del cierre.
2. **Los booleanos de régimen en los estados sin importe.** En los casos 11.1 a 11.3 solo se afirma el
   estado y `gross_tax = Absent`; la spec congelada no dice qué publican `scale_applies` y
   `single_tax_rate_applies` cuando no hay base, y el fichero no lo presume. En los casos con cuota sí
   se afirman los dos, porque son la prueba de qué mecanismo rige.
3. **Ninguna cuota líquida.** El art. 30.2 queda fuera: no hay bonificaciones ni deducciones en ningún
   caso, y no se escribe la salida que el contrato no declara.
4. **Ningún pago fraccionado ni deuda tributaria.** El art. 40 usa esta cuota íntegra como dato del
   llamador (`W4-IS-08`) y no se recalcula aquí.
5. **Las cuantías de 2025, 2027 y 2028 de la DT 44.ª** (apartados 1, 3 y 4) no se usan: todos los
   casos se leen como períodos iniciados dentro de 2026 (ADR 011 §1).
