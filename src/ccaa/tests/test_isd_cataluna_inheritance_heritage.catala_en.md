> Using Isd_cataluna_inheritance_heritage

# W8-CT-15 · Pruebas de CataloniaIsdInheritanceHeritage

```catala
#[test]
declaration scope Test_W8CT15_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_AmountZero:
  definition result.heritage_value equals $0.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT15_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_AmountBelow:
  definition result.heritage_value equals -$0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT15_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_AmountAt:
  definition result.heritage_value equals $0.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT15_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_AmountAbove:
  definition result.heritage_value equals $0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.01
  assertion result.historical_heritage_reduction_exact = 0.0095

#[test]
declaration scope Test_W8CT15_Coder_Registered:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_Registered:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT15_Coder_OwnWork:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_OwnWork:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals true
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT15_Coder_PublicTransfer:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_PublicTransfer:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals true
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $95.00
  assertion result.historical_heritage_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT15_Coder_WithoutEligibleRelative:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_WithoutEligibleRelative:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals false
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT15_Coder_WithoutRegisteredOrExemptAsset:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_WithoutRegisteredOrExemptAsset:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT15_Coder_WithoutRetentionMet:
  output result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Coder_WithoutRetentionMet:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```
