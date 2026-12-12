> Module Iva_retail_surcharge_subjection

# W4-IVR-06 — Recargo de equivalencia: operaciones sujetas, supuestos de no aplicación y base imponible

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-06`; artículos: LIVA 156, LIVA 157, LIVA 160). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `61753bed24e245d20e40698d507da7cde9f42a89beeac51b39cec88b1148db96`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaRetailSurchargeOperationClass:
  # Art. 156: operaciones en las que se exige el recargo de equivalencia.
  -- DeliveryToRetailTraderThatIsNotAMerchantCompany
  -- IntraCommunityAcquisitionByRetailTrader
  -- ImportationByRetailTrader
  -- AcquisitionUnderReverseChargeByRetailTrader

declaration enumeration IvaRetailSurchargeExcludedProductClass:
  # RIVA 59.2: artículos y productos nunca sometidos al recargo de equivalencia.
  -- MotorVehiclesAndTrailers
  -- VesselsAndShips
  -- Aircraft
  -- VehicleAccessoriesAndSpareParts
  -- JewelleryPreciousStonesAndPreciousMetals
  -- LuxuryFurGarments
  -- OriginalArtworksAntiquesAndCollectables
  -- PreviouslyUsedGoods
  -- PoultryAndBeekeepingEquipment
  -- HydrocarbonProductsSubjectToExciseDuties
  -- IndustrialMachinery
  -- ConstructionMaterials
  -- MineralsExceptCoal
  -- UnmanufacturedIronSteelAndOtherMetals
  -- InvestmentGold

declaration scope IvaRetailSurchargeSubjection:
  # Arts. 156, 157 y 160: sujeción, supuestos de no aplicación y base imponible.
  input operation_class content IvaRetailSurchargeOperationClass
  input operation_is_subject_and_not_exempt_from_vat content boolean
  input buyer_is_a_retail_trader_that_is_not_a_merchant_company content boolean
  input buyer_accredits_not_being_under_the_retail_surcharge_regime content boolean
  input seller_is_under_the_agriculture_regime content boolean
  input goods_are_not_the_object_of_the_buyer_trade content boolean
  input excluded_product_class content optional of IvaRetailSurchargeExcludedProductClass
  input vat_taxable_base_of_the_operation content money
  output surcharge_applies content boolean
  output surcharge_taxable_base content money
```
