> Module Iva_investment_goods_regularisation
> Using Fiscal_types

# W4-IVA-11 — Regularización de deducciones por bienes de inversión: años, concepto de bien de inversión y cuantía

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-11`; artículos: LIVA 107, LIVA 108, LIVA 109). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7c3ad2d2f43c6597793045dec42239cfc90c3f0b4194e73b3b667f9fd6f300df`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaNonInvestmentGoodClass:
  # Art. 108.dos, números 1.º a 5.º
  -- AccessoryOrSparePartForRepair
  -- RepairWorkOnOtherInvestmentGoods
  -- PackagingEvenIfReusable
  -- WorkClothing
  -- OtherGoodUnderTheLegacyThreshold

declaration enumeration IvaRegularisationLiquidationPeriod:
  # Art. 107.siete
  -- LastPeriodOfTheNaturalYear
  -- SameYearAsQuotasSupported

declaration scope IvaInvestmentGoodConcept:
  # Art. 108.uno y 108.dos: concepto de bien de inversión.
  input asset_is_corporeal_movable_semoviente_or_immovable content boolean
  input normally_used_more_than_one_year_as_working_means content boolean
  input non_investment_good_class content optional of IvaNonInvestmentGoodClass
  input other_good_value_below_the_applicable_threshold content boolean
  output is_investment_good content boolean

declaration scope IvaInvestmentGoodsRegularisationYears:
  # Art. 107.uno, párrafo segundo, y 107.tres: años de regularización.
  input is_land_or_building content boolean
  input acquisition_year content integer
  input effective_use_or_entry_into_service_year content optional of integer
  internal first_regularisation_year content integer
  internal regularisation_year_count content integer
  output regularisation_years content integer
  output regularisation_first_year content integer
  output regularisation_last_year content integer

declaration scope IvaInvestmentGoodsRegularisationTrigger:
  # Art. 107.uno, párrafo tercero, y 107.dos: cuándo procede regularizar.
  input definitive_deduction_percentage content integer
  input percentage_applied_in_repurcusion_year content integer
  input exclusively_granting_operations_in_acquisition_year content boolean
  input exclusively_non_granting_operations_in_acquisition_year content boolean
  input situation_modified_in_a_later_year content boolean
  internal percentage_difference content integer
  output regularisation_applies content boolean
  output difference_exceeds_ten_points content boolean

declaration scope IvaInvestmentGoodsRegularisationAmount:
  # Art. 109 con el art. 107.siete: cuantía del ingreso o de la deducción
  # complementarios y periodo de liquidación en que se efectúa.
  input investment_goods_quotas_amount content money
  input definitive_deduction_percentage content integer
  input percentage_applied_in_repurcusion_year content integer
  input is_land_or_building content boolean
  input quotas_supported_after_acquisition_or_entry_into_service content boolean
  internal deduction_that_would_proceed_amount content decimal
  internal deduction_actually_practised_amount content decimal
  internal difference_amount content decimal
  internal divisor content integer
  output regularisation_amount content money
  output regularisation_amount_is_complementary_income content boolean
  output regularisation_period_of_liquidation content IvaRegularisationLiquidationPeriod

declaration scope IvaInvestmentGoodsRegularisationExclusion:
  # Art. 107.cinco y 107.seis: subrogación y pérdida o inutilización definitiva.
  input operation_under_article_7_one content boolean
  input definitive_loss_or_unusability_duly_justified content boolean
  output regularisation_required content boolean
```
