> Module Iva_deduction_limits
> Using Fiscal_types

# W4-IVA-06 — Limitaciones y exclusiones del derecho a deducir: afectación, vehículos y gastos excluidos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-06`; artículos: LIVA 95, LIVA 96). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8a65da66489cc3419a7591e5b6e7b852fc690d009f3f0c3044b124f01950070c`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaNonAffectationClass:
  # Art. 95.dos, números 1.º a 5.º
  -- UsedAlternatelyInNonBusinessActivities
  -- UsedSimultaneouslyInBusinessAndPrivateNeeds
  -- NotRecordedInOfficialBooksOrRegisters
  -- NotIntegratedInBusinessAssets
  -- UsedForPersonalNeedsOfTheTaxpayerOrStaff

declaration scope IvaAffectationDeduction:
  # Art. 95.uno y 95.dos: bienes que no se afectan directa y exclusivamente.
  input goods_affected_directly_and_exclusively content boolean
  input non_affectation_class content IvaNonAffectationClass
  output deductible_share content decimal

declaration enumeration IvaVehicleClass:
  # Art. 95.tres, regla 2.ª
  -- PassengerCarTrailerMotorcycleOrMoped
  -- OtherInvestmentGood

declaration scope IvaInvestmentGoodsAffectationDeduction:
  # Art. 95.tres: presunción del 50 por 100 y supuestos del 100 por 100.
  input vehicle_class content IvaVehicleClass
  input vehicle_in_full_attribution_list content boolean
  input expected_business_use_share content decimal
  input proven_effective_business_use_share content optional of decimal
  internal presumed_share content decimal
  output applied_business_use_share content decimal
  output regularisation_required content boolean

declaration enumeration IvaNonDeductibleExpenseClass:
  # Art. 96.uno, números 1.º, 3.º, 4.º, 5.º y 6.º
  -- JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  -- FoodBeveragesAndTobacco
  -- ShowsAndRecreationalServices
  -- AttentionToClientsEmployeesOrThirdParties
  -- TravelAccommodationAndRestorationServices

declaration scope IvaNonDeductibleExpenses:
  # Art. 96.uno, 96.dos y 96.tres: exclusiones y restricciones del derecho a
  # deducir.
  input expense_class content IvaNonDeductibleExpenseClass
  input quota_amount content money
  input free_samples_or_low_value_advertising content boolean
  input destined_to_be_delivered_for_consideration content boolean
  input exclusively_industrial_commercial_agrarian_clinical_or_scientific content boolean
  input fiscally_deductible_for_irpf_or_corporate_income_tax content boolean
  internal deduction_allowed content boolean
  output deductible_amount content money
  output prorrata_rule_applies content boolean
```
