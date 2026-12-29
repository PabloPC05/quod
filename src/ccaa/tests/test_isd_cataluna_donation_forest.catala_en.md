> Using Isd_cataluna_donation_forest

# W8-CT-27 — Pruebas del Coder

```catala
#[test]
declaration scope Ct27Value0Below:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27Value0Below:
  definition result.land_and_exclusive_buildings equals -$0.01
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.00

#[test]
declaration scope Ct27Value0At:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27Value0At:
  definition result.land_and_exclusive_buildings equals $0.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.00

#[test]
declaration scope Ct27Value0Above:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27Value0Above:
  definition result.land_and_exclusive_buildings equals $0.01
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.01
  assertion result.forest_reduction_exact = 0.0095

#[test]
declaration scope Ct27YearsSinceFire25Below:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27YearsSinceFire25Below:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 24
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27YearsSinceFire25At:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27YearsSinceFire25At:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 25
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27YearsSinceFire25Above:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27YearsSinceFire25Above:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0

#[test]
declaration scope Ct27ManagedFraction0_5Below:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27ManagedFraction0_5Below:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $100.00
  definition result.managed_fraction equals 0.4999
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27ManagedFraction0_5At:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27ManagedFraction0_5At:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $100.00
  definition result.managed_fraction equals 0.5000
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27ManagedFraction0_5Above:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27ManagedFraction0_5Above:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $100.00
  definition result.managed_fraction equals 0.5001
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $190.00
  assertion result.forest_reduction_exact = 190.0

#[test]
declaration scope Ct27Agreement:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27Agreement:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals true
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27Urgent:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27Urgent:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals true
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27NoKinship:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27NoKinship:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals false
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0

#[test]
declaration scope Ct27Retention:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27Retention:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals false
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0

#[test]
declaration scope Ct27July13:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27July13:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-13|
  definition result.years_since_fire equals 26
  assertion result.version_applicable = false
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0

#[test]
declaration scope Ct27July14:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27July14:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 26
  assertion result.version_applicable = true
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0

#[test]
declaration scope Ct27July15:
  output result scope Isd_cataluna_donation_forest.CataloniaIsdDonationForest

scope Ct27July15:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-15|
  definition result.years_since_fire equals 26
  assertion result.version_applicable = true
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
```
