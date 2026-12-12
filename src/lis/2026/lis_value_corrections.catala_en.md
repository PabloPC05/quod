> Module Lis_value_corrections
> Using Fiscal_types

# W4-IS-01 — Correcciones de valor: amortizaciones y pérdidas por deterioro de los elementos patrimoniales

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-01`; artículos: LIS 12, LIS 13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a153e481fe5d4cd2e4eb6af151b5eb2fb2aa3e36e907d06bc2850a384fa62c0d`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LisDepreciationAssetClass:
  # Art. 12.1.a): tipos de elemento de la tabla de coeficientes de amortización lineal.
  -- CivilWorksGeneral
  -- Pavements
  -- MiningInfrastructureAndWorks
  -- HydroelectricPowerPlants
  -- NuclearPowerPlants
  -- CoalPowerPlants
  -- RenewablePowerPlants
  -- OtherPowerPlants
  -- IndustrialBuildings
  -- LandExclusivelyForSlagHeaps
  -- WarehousesAndDeposits
  -- CommercialAdministrativeServiceBuildingsAndDwellings
  -- SubstationsTransmissionAndDistributionNetworks
  -- Cables
  -- OtherInstallations
  -- Machinery
  -- MedicalAndSimilarEquipment
  -- LocomotivesWagonsAndTractionEquipment
  -- ShipsAndAircraft
  -- InternalTransportElements
  -- ExternalTransportElements
  -- Lorries
  -- Furniture
  -- Linen
  -- Glassware
  -- Tools
  -- MouldsMatricesAndModels
  -- OtherFixtures
  -- ElectronicEquipment
  -- DataProcessingEquipment
  -- ComputerSystemsAndPrograms
  -- CinematographicPhonographicVideoAndAudiovisualProductions
  -- OtherElements

declaration scope LisStraightLineDepreciation:
  # Art. 12.1.a): coeficiente lineal máximo y período de años máximo de la tabla.
  input asset_class content LisDepreciationAssetClass
  input asset_value content money
  internal maximum_linear_coefficient content decimal
  internal maximum_amortisation_years content integer
  output maximum_linear_depreciation content money

declaration scope LisConstantPercentageDepreciation:
  # Art. 12.1.b): porcentaje constante sobre el valor pendiente de amortización.
  input amortisation_years content integer
  input asset_is_building_furniture_or_fixtures content boolean
  internal weighting_factor content decimal
  internal constant_percentage content decimal
  output constant_percentage_applicable content boolean
  output constant_amortisation_percentage content decimal

declaration scope LisSumOfDigitsDepreciation:
  # Art. 12.1.c): método de los números dígitos.
  input amortisation_years content integer
  input asset_is_building_furniture_or_fixtures content boolean
  internal sum_of_digits content integer
  output sum_of_digits_applicable content boolean
  output first_year_depreciation_share content decimal

declaration scope LisIntangibleDepreciationLimit:
  # Art. 12.2: límite anual máximo de la veinteava parte del importe.
  input intangible_or_goodwill_amount content money
  output annual_depreciation_limit content money

declaration scope LisFreeDepreciation:
  # Art. 12.3.e): elementos nuevos de valor unitario no superior a 300 euros, hasta 25.000 euros
  # referidos al período impositivo.
  input new_asset_unit_value content money
  input investment_in_new_assets content money
  input tax_period_days content integer
  internal free_depreciation_period_limit content money
  output deductible_free_depreciation content money

declaration scope LisCreditImpairmentDeduction:
  # Art. 13.1: pérdidas por deterioro de los créditos derivadas de las posibles insolvencias.
  input impairment_loss_amount content money
  input due_date content date
  input accrual_date content date
  input debtor_declared_in_insolvency_proceedings content boolean
  input debtor_prosecuted_for_asset_concealment content boolean
  input obligations_claimed_judicially_or_in_litigation content boolean
  input credit_owed_by_public_law_entity content boolean
  input credit_subject_to_arbitral_or_judicial_proceedings content boolean
  input credit_owed_by_related_party content boolean
  input related_party_liquidation_phase_opened content boolean
  input global_estimate_of_insolvency_risk content boolean
  internal six_month_period_elapsed content boolean
  internal circumstance_concurring content boolean
  output deductible_impairment_loss content money
  output non_deductible_impairment_loss content money

declaration scope LisAssetImpairmentDeduction:
  # Art. 13.2: pérdidas por deterioro de los elementos patrimoniales no deducibles.
  input asset_impairment_loss_amount content money
  input relates_to_property_plant_equipment_or_investment_property content boolean
  input relates_to_intangible_assets_including_goodwill content boolean
  input relates_to_equity_instruments content boolean
  input relates_to_debt_securities content boolean
  input article_21_1_a_requirement_met content boolean
  input article_21_1_b_requirement_met content boolean
  input participation_in_non_resident_entity content boolean
  output deductible_asset_impairment_loss content money
  output non_deductible_asset_impairment_loss content money
```
