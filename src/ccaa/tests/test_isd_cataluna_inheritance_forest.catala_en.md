> Using Isd_cataluna_inheritance_forest

# W8-CT-13 · Pruebas de CataloniaIsdInheritanceForest

```catala
#[test]
declaration scope Test_W8CT13_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_AmountZero:
  definition result.land_and_exclusive_buildings equals $0.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_AmountBelow:
  definition result.land_and_exclusive_buildings equals -$0.01
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_AmountAt:
  definition result.land_and_exclusive_buildings equals $0.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_AmountAbove:
  definition result.land_and_exclusive_buildings equals $0.01
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.01
  assertion result.forest_reduction_exact = 0.0095
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_VersionZero:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_VersionZero:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = false

#[test]
declaration scope Test_W8CT13_Coder_VersionBelow:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_VersionBelow:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-13|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = false

#[test]
declaration scope Test_W8CT13_Coder_VersionAt:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_VersionAt:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-14|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_VersionAbove:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_VersionAbove:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-15|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_HousingZero:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_HousingZero:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_HousingBelow:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_HousingBelow:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.4999
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_HousingAt:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_HousingAt:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_HousingAbove:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_HousingAbove:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.5001
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $114.00
  assertion result.forest_reduction_exact = 114.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_FireZero:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_FireZero:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 0
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_FireBelow:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_FireBelow:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 24
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_FireAt:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_FireAt:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 25
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_FireAbove:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_FireAbove:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_Urgent:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_Urgent:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals true
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_Agreement:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_Agreement:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals true
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $95.00
  assertion result.forest_reduction_exact = 95.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_Outside:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_Outside:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals false
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = true

#[test]
declaration scope Test_W8CT13_Coder_Sold:
  output result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Coder_Sold:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.years_since_fire equals 26
  assertion result.forest_reduction = $0.00
  assertion result.forest_reduction_exact = 0.0
  assertion result.version_applicable = true
```
