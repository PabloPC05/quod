> Using Isd_cataluna_inheritance_forest

# W8-CT-13 · finca forestal

Desde el 14 de julio de 2026 los arts. 631-20 y 631-21 permiten incluir la construcción residencial no turística solo por encima del 50 %. Antes del corte se verifica únicamente la vigencia. El parentesco y el mantenimiento decenal se reciben acreditados.

```catala
#[test]
declaration scope Test_W8CT13_PreviousVersion_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_PreviousVersion_Oracle:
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
  assertion (result.version_applicable = false)
```

```catala
#[test]
declaration scope Test_W8CT13_FirstDay_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_FirstDay_Oracle:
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
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_DayAfter_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_DayAfter_Oracle:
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
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Agreement_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Agreement_Oracle:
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
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_UrgentZone_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_UrgentZone_Oracle:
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
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Fire0_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Fire0_Oracle:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $0.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals false
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 0
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Fire24_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Fire24_Oracle:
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
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Fire25_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Fire25_Oracle:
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
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Fire26_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Fire26_Oracle:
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
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_ManagedNone_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_ManagedNone_Oracle:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.0
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_ManagedBelowHalf_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_ManagedBelowHalf_Oracle:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.4999
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_ManagedHalf_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_ManagedHalf_Oracle:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.5
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $95.00)
  assertion (result.forest_reduction_exact = 95.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_ManagedOverHalf_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_ManagedOverHalf_Oracle:
  definition result.land_and_exclusive_buildings equals $100.00
  definition result.residential_non_tourist_value equals $20.00
  definition result.managed_fraction equals 0.5001
  definition result.eligible_relative equals true
  definition result.plan_approved_in_time equals true
  definition result.forest_agreement equals false
  definition result.urgent_zone equals false
  definition result.retention_met equals true
  definition result.accrual_date equals |2026-07-31|
  definition result.years_since_fire equals 26
  assertion (result.forest_reduction = $114.00)
  assertion (result.forest_reduction_exact = 114.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_FourthDegree_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_FourthDegree_Oracle:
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
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_EarlyDisposal_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_EarlyDisposal_Oracle:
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
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Negative_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Negative_Oracle:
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
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Zero_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Zero_Oracle:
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
  assertion (result.forest_reduction = $0.00)
  assertion (result.forest_reduction_exact = 0.0)
  assertion (result.version_applicable = true)
```

```catala
#[test]
declaration scope Test_W8CT13_Cent_Oracle:
  result scope Isd_cataluna_inheritance_forest.CataloniaIsdInheritanceForest

scope Test_W8CT13_Cent_Oracle:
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
  assertion (result.forest_reduction = $0.01)
  assertion (result.forest_reduction_exact = 0.0095)
  assertion (result.version_applicable = true)
```
