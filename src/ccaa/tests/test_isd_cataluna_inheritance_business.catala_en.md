> Using Isd_cataluna_inheritance_business

# W8-CT-08 · Pruebas de CataloniaIsdInheritanceBusiness

```catala
#[test]
declaration scope Test_W8CT08_Coder_ServiceZero:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_ServiceZero:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT08_Coder_ServiceBelow:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_ServiceBelow:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 9
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT08_Coder_ServiceAt:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_ServiceAt:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT08_Coder_ServiceAbove:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_ServiceAbove:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 11
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT08_Coder_DirectionZero:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_DirectionZero:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT08_Coder_DirectionBelow:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_DirectionBelow:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 4
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT08_Coder_DirectionAt:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_DirectionAt:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT08_Coder_DirectionAbove:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_DirectionAbove:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 6
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT08_Coder_Spouse:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_Spouse:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals true
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT08_Coder_Relative:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_Relative:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT08_Coder_SingleRounding:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_SingleRounding:
  definition result.reduction_base equals 0.01
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 0.5
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00475

#[test]
declaration scope Test_W8CT08_Coder_WithoutEconomicActivity:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_WithoutEconomicActivity:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals false
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT08_Coder_WithoutNecessaryAssets:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_WithoutNecessaryAssets:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT08_Coder_WithoutRetentionMet:
  output result scope Isd_cataluna_inheritance_business.CataloniaIsdInheritanceBusiness

scope Test_W8CT08_Coder_WithoutRetentionMet:
  definition result.reduction_base equals 100.0
  definition result.economic_activity equals true
  definition result.business_use_fraction equals 1.0
  definition result.surviving_spouse_operator equals false
  definition result.retention_met equals false
  definition result.eligible_relative equals true
  definition result.service_years equals 0
  definition result.management_years equals 0
  definition result.necessary_assets equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```
