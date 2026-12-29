> Using Isd_cataluna_inheritance_nature

# W8-CT-16 · Pruebas de CataloniaIsdInheritanceNature

```catala
#[test]
declaration scope Test_W8CT16_Coder_ProtectedForest:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_ProtectedForest:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion result.nature_reduction = $95.00
  assertion result.nature_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT16_Coder_NoBase:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_NoBase:
  definition result.reduction_base equals 0.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion result.nature_reduction = $0.00
  assertion result.nature_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT16_Coder_Fraction:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_Fraction:
  definition result.reduction_base equals 0.005
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion result.nature_reduction = $0.00
  assertion result.nature_reduction_exact = 0.00475

#[test]
declaration scope Test_W8CT16_Coder_WithoutEligibleRelative:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_WithoutEligibleRelative:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals false
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion result.nature_reduction = $0.00
  assertion result.nature_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT16_Coder_WithoutForestLand:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_WithoutForestLand:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals false
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion result.nature_reduction = $0.00
  assertion result.nature_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT16_Coder_WithoutProtectedArea:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_WithoutProtectedArea:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals false
  definition result.retention_met equals true
  assertion result.nature_reduction = $0.00
  assertion result.nature_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT16_Coder_WithoutRetentionMet:
  output result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Coder_WithoutRetentionMet:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals false
  assertion result.nature_reduction = $0.00
  assertion result.nature_reduction_exact = 0.0
```
