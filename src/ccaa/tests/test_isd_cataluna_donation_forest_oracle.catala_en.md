> Using Isd_cataluna_donation_forest

# W8-CT-27 · ISD 2026 · Cataluña · Donaciones · finca forestal · Oracle

Desde el 14 de julio, el uso residencial no turístico se suma solo por encima del 50 % ordenado. Los 25 años del incendio se prueban sin plan ni convenio. El parentesco hasta tercer grado y la permanencia de diez años son hechos acreditados.

```catala

#[test]
declaration scope Test_W8CT27_earlier_version_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_earlier_version_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-13|
  definition result.years_since_fire equals 25
  assertion (result.version_applicable = false)

#[test]
declaration scope Test_W8CT27_next_day_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_next_day_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-15|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_month_end_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_month_end_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_land_and_exclusive_buildings_0_below_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_land_and_exclusive_buildings_0_below_Oracle:
  definition result.land_and_exclusive_buildings equals -$0.01
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_land_and_exclusive_buildings_0_at_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_land_and_exclusive_buildings_0_at_Oracle:
  definition result.land_and_exclusive_buildings equals $0.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_land_and_exclusive_buildings_0_above_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_land_and_exclusive_buildings_0_above_Oracle:
  definition result.land_and_exclusive_buildings equals $0.01
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $0.01)
  assertion (result.forest_reduction_exact = 0.0095)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_years_since_fire_zero_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_years_since_fire_zero_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 0
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_years_since_fire_below_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_years_since_fire_below_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 24
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_years_since_fire_at_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_years_since_fire_at_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_years_since_fire_above_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_years_since_fire_above_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_managed_fraction_zero_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_managed_fraction_zero_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_managed_fraction_below_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_managed_fraction_below_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.4999
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_managed_fraction_at_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_managed_fraction_at_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.50
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_managed_fraction_above_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_managed_fraction_above_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5001
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $1,140.00)
  assertion (result.forest_reduction_exact = 1140.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_plan_approved_in_time_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_plan_approved_in_time_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_forest_agreement_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_forest_agreement_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals true
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_urgent_zone_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_urgent_zone_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals true
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $950.00)
  assertion (result.forest_reduction_exact = 950.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_eligible_relative_fails_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_eligible_relative_fails_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals false
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT27_retention_met_fails_Oracle:
  result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Test_W8CT27_retention_met_fails_Oracle:
  definition result.land_and_exclusive_buildings equals $1,000.00
  definition result.residential_non_tourist_value equals $200.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals false
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 25
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```
