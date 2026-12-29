> Using Isd_cataluna_inheritance_business

# W8-CT-08 · actividad económica

Los arts. 631-6 y 631-9 exigen al tercero diez años de servicio y cinco de responsabilidad. El parentesco hasta tercer grado y el mantenimiento a cinco años llegan acreditados. El 95 % recae sobre la parte afecta.

```catala
#[test]
declaration scope Test_W8CT08_ThirdDegree_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_ThirdDegree_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $95.00)
  assertion (result.family_business_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT08_FourthDegreeNoService_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_FourthDegreeNoService_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_SpouseOperator_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_SpouseOperator_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $95.00)
  assertion (result.family_business_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT08_PartialUse_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_PartialUse_Oracle:
  definition result.reduction_base equals 100.01
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 0.25
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $23.75)
  assertion (result.family_business_reduction_exact = 23.752375)
```

```catala
#[test]
declaration scope Test_W8CT08_Zero_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Zero_Oracle:
  definition result.reduction_base equals 0.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_NoService_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_NoService_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_ShortService_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_ShortService_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 9
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_ExactTerms_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_ExactTerms_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $95.00)
  assertion (result.family_business_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT08_LongService_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_LongService_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 11
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $95.00)
  assertion (result.family_business_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT08_NoManagement_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_NoManagement_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_ShortManagement_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_ShortManagement_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 4
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_LongManagement_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_LongManagement_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 6
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $95.00)
  assertion (result.family_business_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT08_RetentionMetMissing_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_RetentionMetMissing_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals false
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_EconomicActivityMissing_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_EconomicActivityMissing_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals false
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT08_NecessaryAssetsMissing_Oracle:
  result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_NecessaryAssetsMissing_Oracle:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals false
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```
