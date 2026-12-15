> Using Lis_value_corrections

# Tests (Coder) — W4-IS-01 Correcciones de valor: amortizaciones y pérdidas por deterioro de los elementos patrimoniales

Cubre los siete `scope` del ticket con los umbrales del texto legal del artículo 12 y del
artículo 13 de la Ley 27/2014.

| Umbral | Artículo | Tests |
| :--- | :--- | :--- |
| `$0` | arts. 12.1.a), 12.2, 12.3.e), 13.1 y 13.2 | valor del elemento, importe intangible, inversión del período, pérdida del crédito y pérdida del elemento a `$0` y `$0.01` |
| `$300.00` | art. 12.3.e) | valor unitario en `$299.99`, `$300.00` y `$300.01` |
| `$25,000.00` | art. 12.3.e) | tope del período en `$24,999.99`, `$25,000.00` y `$25,000.01` de inversión |
| `5` años | art. 12.1.b) 1.º y 2.º | período de `4`, `5` y `6` años |
| `8` años | art. 12.1.b) 2.º y 3.º | período de `7`, `8` y `9` años |
| `11 %` | art. 12.1.b) | período de `22` años (por encima del suelo) y de `25` años (por debajo, que el suelo eleva a `0.11`) |
| `5 %` | art. 12.2 | la veinteava parte: `$19.99`, `$20.00` y `$20.01` |
| `6` meses | art. 13.1.a) | vencimiento `|2026-01-31|` con devengo en `|2026-07-30|`, `|2026-07-31|` y `|2026-08-01|` |

Los dos umbrales en dinero con céntimos del backlog (`$300.00` y `$25,000.00`) se prueban en
`u - 0.01`, `u` y `u + 0.01`; `$0` se prueba en `$0` y en `$0.01`. Los umbrales de años son enteros,
de modo que su vecindad es la de año en año: `4`, `5` y `6` para el tramo de los 5 años y `7`, `8` y
`9` para el de los 8. El 11 por ciento y el 5 por ciento se prueban sobre la magnitud que el
precepto compara, que es una fracción: el período de la ponderación en el primer caso y el importe
en el segundo.

En los casos en que la operación no es exacta en `decimal` (un período de 7, 22 o 25 años), la
aserción compara contra la misma cadena `decimal` del precepto —`(1.0 / 7.0) * 2.0`— y no contra un
literal redondeado: así el caso discrimina el coeficiente de ponderación del tramo sin depender de
la representación del `decimal`.

Clases de entrada obligatorias: importes negativos en los tres `scope` de dinero con suelo `0`, el
divisor `amortisation_years` a `0` en el porcentaje constante y en los números dígitos, y fechas de
fin de mes en el cómputo de los seis meses del art. 13.1.a), con el recorte al último día del mes
cuando el día equivalente no existe. El cero del divisor ya no se enmascara: el porcentaje constante
no fabrica una cifra con un período fuera de su dominio (nota 4 del módulo y ADR 003 §4.4) y los
casos de frontera del método son `0`, `1` y `2` años, con `2` como primer período de dominio.

Las cuatro combinaciones del «salvo» del art. 13.1, ordinal 2.º —concurso y apertura de la fase de
liquidación— tienen su caso: la exclusión solo cede con los dos hechos a la vez.

## 1. `LisStraightLineDepreciation` — art. 12.1.a), tabla de coeficientes

El coeficiente de la tabla se aplica al valor del elemento. La fila «Maquinaria» lleva un 12 por
ciento y la de «Equipos para procesos de información» un 25 por ciento; el valor del elemento en
`$0` y en `$0.01` cierra el umbral `$0`.

```catala
#[test]
declaration scope Test_LisValueCorrections_StraightLine_Machinery:
  output result scope Lis_value_corrections.LisStraightLineDepreciation

scope Test_LisValueCorrections_StraightLine_Machinery:
  definition result.asset_class equals Machinery
  definition result.asset_value equals $10,000.00
  assertion result.maximum_linear_depreciation = $1,200.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_StraightLine_DataProcessing:
  output result scope Lis_value_corrections.LisStraightLineDepreciation

scope Test_LisValueCorrections_StraightLine_DataProcessing:
  definition result.asset_class equals DataProcessingEquipment
  definition result.asset_value equals $4,000.00
  assertion result.maximum_linear_depreciation = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_StraightLine_ZeroValue:
  output result scope Lis_value_corrections.LisStraightLineDepreciation

scope Test_LisValueCorrections_StraightLine_ZeroValue:
  definition result.asset_class equals IndustrialBuildings
  definition result.asset_value equals $0
  assertion result.maximum_linear_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_StraightLine_OneCentValue:
  output result scope Lis_value_corrections.LisStraightLineDepreciation

scope Test_LisValueCorrections_StraightLine_OneCentValue:
  definition result.asset_class equals Glassware
  definition result.asset_value equals $0.01
  assertion result.maximum_linear_depreciation = $0.01
```

```catala
#[test]
declaration scope Test_LisValueCorrections_StraightLine_NegativeValue:
  output result scope Lis_value_corrections.LisStraightLineDepreciation

scope Test_LisValueCorrections_StraightLine_NegativeValue:
  definition result.asset_class equals Machinery
  definition result.asset_value equals -$1,000.00
  assertion result.maximum_linear_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_StraightLine_LowTableRow:
  output result scope Lis_value_corrections.LisStraightLineDepreciation

scope Test_LisValueCorrections_StraightLine_LowTableRow:
  definition result.asset_class equals CinematographicPhonographicVideoAndAudiovisualProductions
  definition result.asset_value equals $3,000.00
  assertion result.maximum_linear_depreciation = $990.00
```

## 2. `LisConstantPercentageDepreciation` — art. 12.1.b)

Fronteras de los tramos de ponderación: `4`, `5` y `6` años para el umbral de los 5 años, y `7`, `8`
y `9` años para el de los 8. El período de `6` años da `1/6 × 2 = 0.3333…`, que no es exacto, así
que se prueba aquí solo la pertenencia al tramo con el período `5` y `8`, que sí lo son, y con `4` y
`9`, que también.

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_FourYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_FourYears:
  definition result.amortisation_years equals 4
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.375
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_FiveYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_FiveYears:
  definition result.amortisation_years equals 5
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.40
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_SevenYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_SevenYears:
  definition result.amortisation_years equals 7
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = (1.0 / 7.0) * 2.0
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_EightYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_EightYears:
  definition result.amortisation_years equals 8
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.3125
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_NineYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_NineYears:
  definition result.amortisation_years equals 9
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = (1.0 / 9.0) * 2.5
```

El suelo del 11 por ciento: con 22 años el porcentaje ponderado es `2.5 / 22 = 0.1136…`, por encima
del suelo; con 25 años es `2.5 / 25 = 0.10`, que el precepto eleva a `0.11`. Un período de cero años
no es un supuesto que el art. 12.1.b) regule: el divisor se blinda con
`Integer.max of (amortisation_years, 1)` y el caso se queda en `1/1 × 1.5 = 1.5`, sin que el cálculo
pueda tumbar el `scope`.

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_AboveElevenPercent:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_AboveElevenPercent:
  definition result.amortisation_years equals 22
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_amortisation_percentage = (1.0 / 22.0) * 2.5
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_ElevenPercentFloor:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_ElevenPercentFloor:
  definition result.amortisation_years equals 25
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_amortisation_percentage = 0.11
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_ZeroYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_ZeroYears:
  # Art. 12.1.b) con un período de cero años: no hay cociente que calcular, el supuesto no está
  # regulado y el scope no lo enmascara con un período de un año (ADR 003 §4.4 y §3.e.2). No publica
  # un tipo del cero por ciento: declara el método no aplicable.
  definition result.amortisation_years equals 0
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = false
  assertion result.constant_amortisation_percentage = 0.0
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_OneYear:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_OneYear:
  # Art. 12.1.b) con un período de un año: la fórmula literal daría 1,5, que no es una fracción en
  # `[0, 1]` (ADR 003 §3.e.2) y ningún elemento de la tabla del art. 12.1.a) tiene un período máximo
  # inferior a cuatro años. Dato fuera de dominio: el método no es aplicable y no se recorta a cien.
  definition result.amortisation_years equals 1
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = false
  assertion result.constant_amortisation_percentage = 0.0
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_TwoYears:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_TwoYears:
  # Art. 12.1.b): primer período de dominio del método. El coeficiente de ponderación es 1,5 (período
  # inferior a 5 años) y el porcentaje es 1/2 × 1,5 = 0,75, que sí es una fracción en `[0, 1]`.
  definition result.amortisation_years equals 2
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.constant_percentage_applicable = true
  assertion result.constant_amortisation_percentage = 0.75
```

```catala
#[test]
declaration scope Test_LisValueCorrections_ConstantPercentage_BuildingExcluded:
  output result scope Lis_value_corrections.LisConstantPercentageDepreciation

scope Test_LisValueCorrections_ConstantPercentage_BuildingExcluded:
  definition result.amortisation_years equals 20
  definition result.asset_is_building_furniture_or_fixtures equals true
  assertion result.constant_percentage_applicable = false
  assertion result.constant_amortisation_percentage = 0.125
```

## 3. `LisSumOfDigitsDepreciation` — art. 12.1.c)

La suma de dígitos de un período de 10 años es 55 y la cuota del primer ejercicio es `10/55`. El
período de 1 año lleva la cuota entera y el período no positivo del llamador queda en `0.0`.

```catala
#[test]
declaration scope Test_LisValueCorrections_SumOfDigits_TenYears:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation

scope Test_LisValueCorrections_SumOfDigits_TenYears:
  definition result.amortisation_years equals 10
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = (10.0 / 55.0)
```

```catala
#[test]
declaration scope Test_LisValueCorrections_SumOfDigits_OneYear:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation

scope Test_LisValueCorrections_SumOfDigits_OneYear:
  definition result.amortisation_years equals 1
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 1.0
```

```catala
#[test]
declaration scope Test_LisValueCorrections_SumOfDigits_ZeroYears:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation

scope Test_LisValueCorrections_SumOfDigits_ZeroYears:
  definition result.amortisation_years equals 0
  definition result.asset_is_building_furniture_or_fixtures equals false
  assertion result.sum_of_digits_applicable = true
  assertion result.first_year_depreciation_share = 0.0
```

```catala
#[test]
declaration scope Test_LisValueCorrections_SumOfDigits_FurnitureExcluded:
  output result scope Lis_value_corrections.LisSumOfDigitsDepreciation

scope Test_LisValueCorrections_SumOfDigits_FurnitureExcluded:
  definition result.amortisation_years equals 5
  definition result.asset_is_building_furniture_or_fixtures equals true
  assertion result.sum_of_digits_applicable = false
  assertion result.first_year_depreciation_share = (5.0 / 15.0)
```

## 4. `LisIntangibleDepreciationLimit` — art. 12.2, la veinteava parte

El 5 por ciento del importe: `$19.99` da `$1.00` por el redondeo de la única conversión a `money`,
`$20.00` da `$1.00` y `$20.01` da `$1.00`. Los importes de `$0` y `$0.01` cierran el umbral `$0`.

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_LowCentBoundary:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_LowCentBoundary:
  definition result.intangible_or_goodwill_amount equals $19.99
  assertion result.annual_depreciation_limit = $1.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_TwentyEuros:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_TwentyEuros:
  definition result.intangible_or_goodwill_amount equals $20.00
  assertion result.annual_depreciation_limit = $1.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_HighCentBoundary:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_HighCentBoundary:
  definition result.intangible_or_goodwill_amount equals $20.01
  assertion result.annual_depreciation_limit = $1.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_ZeroAmount:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_ZeroAmount:
  definition result.intangible_or_goodwill_amount equals $0
  assertion result.annual_depreciation_limit = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_OneCentAmount:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_OneCentAmount:
  definition result.intangible_or_goodwill_amount equals $0.01
  assertion result.annual_depreciation_limit = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_GoodwillAmount:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_GoodwillAmount:
  definition result.intangible_or_goodwill_amount equals $100,000.00
  assertion result.annual_depreciation_limit = $5,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_Intangible_NegativeAmount:
  output result scope Lis_value_corrections.LisIntangibleDepreciationLimit

scope Test_LisValueCorrections_Intangible_NegativeAmount:
  definition result.intangible_or_goodwill_amount equals -$5,000.00
  assertion result.annual_depreciation_limit = $0.00
```

## 5. `LisFreeDepreciation` — art. 12.3.e)

Frontera del valor unitario en `$299.99`, `$300.00` y `$300.01`, y del tope en `$24,999.99`,
`$25,000.00` y `$25,000.01`. El período completo de 365 días deja el tope en 25.000 euros; un período
de 180 días lo prorratea a `$12,328.77`.

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_UnitValueBelow:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_UnitValueBelow:
  definition result.new_asset_unit_value equals $299.99
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $10,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_UnitValueExact:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_UnitValueExact:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $10,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_UnitValueAbove:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_UnitValueAbove:
  definition result.new_asset_unit_value equals $300.01
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_LimitBelow:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_LimitBelow:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $24,999.99
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $24,999.99
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_LimitExact:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_LimitExact:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $25,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $25,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_LimitAbove:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_LimitAbove:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $25,000.01
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $25,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_ShortPeriod:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_ShortPeriod:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $25,000.00
  definition result.tax_period_days equals 180
  assertion result.deductible_free_depreciation = $12,328.77
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_ZeroDays:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_ZeroDays:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $10,000.00
  definition result.tax_period_days equals 0
  assertion result.deductible_free_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_LongPeriod:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_LongPeriod:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $30,000.00
  definition result.tax_period_days equals 400
  assertion result.deductible_free_depreciation = $25,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_ZeroInvestment:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_ZeroInvestment:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $0
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_OneCentInvestment:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_OneCentInvestment:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals $0.01
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.01
```

```catala
#[test]
declaration scope Test_LisValueCorrections_FreeDepreciation_NegativeInvestment:
  output result scope Lis_value_corrections.LisFreeDepreciation

scope Test_LisValueCorrections_FreeDepreciation_NegativeInvestment:
  definition result.new_asset_unit_value equals $300.00
  definition result.investment_in_new_assets equals -$1,000.00
  definition result.tax_period_days equals 365
  assertion result.deductible_free_depreciation = $0.00
```

## 6. `LisCreditImpairmentDeduction` — art. 13.1

Frontera de los seis meses del art. 13.1.a) con un vencimiento de fin de mes (`|2026-01-31|`): el
plazo vence el `|2026-07-31|` y ese día se cuenta entero, así que ni el devengo del día anterior ni el
del propio día del vencimiento abren la deducción: «haya transcurrido» exige el día siguiente
(`|2026-08-01|`), con el operador estricto de ADR 011 §11 y ADR 003 §2.1. El vencimiento del
`|2026-08-31|` no tiene día equivalente en febrero y el plazo se recorta al `|2027-02-28|` (ADR 003
§2.2), que tampoco ha transcurrido ese mismo día.

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_SixMonthsBefore:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_SixMonthsBefore:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-07-30|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_SixMonthsExact:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_SixMonthsExact:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-07-31|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  # El día del aniversario es el último día del plazo de seis meses y se cuenta entero: la
  # deducción no nace hasta el día siguiente (ADR 011 §11).
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_SixMonthsAfter:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_SixMonthsAfter:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $1,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_MonthEndClamp:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_MonthEndClamp:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-08-31|
  definition result.accrual_date equals |2027-02-28|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  # El plazo recortado al último día de febrero vence ese día y no ha transcurrido hasta el
  # siguiente (art. 5.1 CC, último inciso; ADR 003 §2.2 y ADR 011 §11).
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_MonthEndClampBefore:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_MonthEndClampBefore:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-08-31|
  definition result.accrual_date equals |2027-02-27|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

Las otras tres circunstancias del art. 13.1 (letras b, c y d) abren la deducción sin necesidad del
plazo cuando el devengo es anterior a los seis meses.

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_InsolvencyProceedings:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_InsolvencyProceedings:
  definition result.impairment_loss_amount equals $2,500.00
  definition result.due_date equals |2026-06-30|
  definition result.accrual_date equals |2026-07-01|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $2,500.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_AssetConcealment:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_AssetConcealment:
  definition result.impairment_loss_amount equals $2,500.00
  definition result.due_date equals |2026-06-30|
  definition result.accrual_date equals |2026-07-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals true
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $2,500.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_JudicialClaim:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_JudicialClaim:
  definition result.impairment_loss_amount equals $2,500.00
  definition result.due_date equals |2026-06-30|
  definition result.accrual_date equals |2026-07-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals true
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $2,500.00
  assertion result.non_deductible_impairment_loss = $0.00
```

Las tres exclusiones del párrafo final del art. 13.1, con sus dos «excepto» y «salvo».

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_PublicLawEntity:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_PublicLawEntity:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals true
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_PublicLawEntityInProceedings:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_PublicLawEntityInProceedings:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals true
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals true
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $1,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_RelatedPartyNoInsolvency:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_RelatedPartyNoInsolvency:
  # Art. 13.1, ordinal 2.º, combinación (concurso = false, apertura de la fase de liquidación =
  # false): concurre la circunstancia a) —el plazo de seis meses ha transcurrido— y la exclusión del
  # crédito vinculado no cede, porque el «salvo» pide el concurso y la apertura.
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_RelatedPartyLiquidationWithoutInsolvency:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_RelatedPartyLiquidationWithoutInsolvency:
  # Art. 13.1, ordinal 2.º, combinación (concurso = false, apertura de la fase de liquidación =
  # true): el «salvo» exige los DOS hechos —«salvo que estén en situación de concurso y se haya
  # producido la apertura de la fase de liquidación por el juez»—, así que con la apertura sola la
  # exclusión no cede y el crédito vinculado sigue sin ser deducible, aunque hayan pasado los seis
  # meses. Es el caso que el módulo no cubría y que la conjunción del texto resuelve.
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals true
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_RelatedParty:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_RelatedParty:
  # Art. 13.1, ordinal 2.º, combinación (concurso = true, apertura de la fase de liquidación =
  # false): el concurso abre la deducción por la circunstancia b) y la exclusión la cierra.
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-07-31|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_RelatedPartyLiquidation:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_RelatedPartyLiquidation:
  # Art. 13.1, ordinal 2.º, combinación (concurso = true, apertura de la fase de liquidación =
  # true): el «salvo» se cumple, la exclusión cede y la pérdida es deducible por la circunstancia b).
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-07-31|
  definition result.debtor_declared_in_insolvency_proceedings equals true
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals true
  definition result.related_party_liquidation_phase_opened equals true
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $1,000.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_GlobalEstimate:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_GlobalEstimate:
  definition result.impairment_loss_amount equals $1,000.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals true
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_ZeroLoss:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_ZeroLoss:
  definition result.impairment_loss_amount equals $0
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-07-31|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_OneCentLoss:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_OneCentLoss:
  definition result.impairment_loss_amount equals $0.01
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-08-01|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.01
  assertion result.non_deductible_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_CreditImpairment_NegativeLoss:
  output result scope Lis_value_corrections.LisCreditImpairmentDeduction

scope Test_LisValueCorrections_CreditImpairment_NegativeLoss:
  definition result.impairment_loss_amount equals -$500.00
  definition result.due_date equals |2026-01-31|
  definition result.accrual_date equals |2026-07-31|
  definition result.debtor_declared_in_insolvency_proceedings equals false
  definition result.debtor_prosecuted_for_asset_concealment equals false
  definition result.obligations_claimed_judicially_or_in_litigation equals false
  definition result.credit_owed_by_public_law_entity equals false
  definition result.credit_subject_to_arbitral_or_judicial_proceedings equals false
  definition result.credit_owed_by_related_party equals false
  definition result.related_party_liquidation_phase_opened equals false
  definition result.global_estimate_of_insolvency_risk equals false
  assertion result.deductible_impairment_loss = $0.00
  assertion result.non_deductible_impairment_loss = $0.00
```

## 7. `LisAssetImpairmentDeduction` — art. 13.2

Las letras a) y c) excluyen por clase de elemento; la letra b) por requisitos del art. 21.1, con la
1.ª en negativo (el requisito del art. 21.1.a) no se cumple) y la 2.ª en positivo (el del
art. 21.1.b) sí se cumple cuando la participación es en una entidad no residente).

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_PropertyPlantEquipment:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_PropertyPlantEquipment:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals true
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_Goodwill:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_Goodwill:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals true
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_DebtSecurities:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_DebtSecurities:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals true
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_ResidentEquityRequirementNotMet:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_ResidentEquityRequirementNotMet:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_EquityRequirementMet:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_EquityRequirementMet:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $1,000.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_NonResidentRequirementMet:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_NonResidentRequirementMet:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals true
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_NonResidentRequirementNotMet:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_NonResidentRequirementNotMet:
  definition result.asset_impairment_loss_amount equals $1,000.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals true
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals false
  definition result.article_21_1_b_requirement_met equals false
  definition result.participation_in_non_resident_entity equals true
  assertion result.deductible_asset_impairment_loss = $1,000.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_ZeroLoss:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_ZeroLoss:
  definition result.asset_impairment_loss_amount equals $0
  definition result.relates_to_property_plant_equipment_or_investment_property equals true
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_OneCentLoss:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_OneCentLoss:
  definition result.asset_impairment_loss_amount equals $0.01
  definition result.relates_to_property_plant_equipment_or_investment_property equals false
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.01
  assertion result.non_deductible_asset_impairment_loss = $0.00
```

```catala
#[test]
declaration scope Test_LisValueCorrections_AssetImpairment_NegativeLoss:
  output result scope Lis_value_corrections.LisAssetImpairmentDeduction

scope Test_LisValueCorrections_AssetImpairment_NegativeLoss:
  definition result.asset_impairment_loss_amount equals -$750.00
  definition result.relates_to_property_plant_equipment_or_investment_property equals true
  definition result.relates_to_intangible_assets_including_goodwill equals false
  definition result.relates_to_equity_instruments equals false
  definition result.relates_to_debt_securities equals false
  definition result.article_21_1_a_requirement_met equals true
  definition result.article_21_1_b_requirement_met equals true
  definition result.participation_in_non_resident_entity equals false
  assertion result.deductible_asset_impairment_loss = $0.00
  assertion result.non_deductible_asset_impairment_loss = $0.00
```
