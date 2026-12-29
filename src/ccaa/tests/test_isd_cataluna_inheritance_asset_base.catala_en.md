> Using Isd_cataluna_inheritance_asset_base

# W8-CT-03 · Pruebas de CataloniaIsdInheritanceAssetBase

```catala
#[test]
declaration scope Test_W8CT03_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_AmountZero:
  definition result.right_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 0.0

#[test]
declaration scope Test_W8CT03_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_AmountBelow:
  definition result.right_value equals -$0.01
  definition result.deductible_charges equals $0.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 0.0

#[test]
declaration scope Test_W8CT03_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_AmountAt:
  definition result.right_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 0.0

#[test]
declaration scope Test_W8CT03_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_AmountAbove:
  definition result.right_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 0.01

#[test]
declaration scope Test_W8CT03_Coder_CommunityZero:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_CommunityZero:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.0
  assertion result.reduction_base = 0.0

#[test]
declaration scope Test_W8CT03_Coder_CommunityBelow:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_CommunityBelow:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.4999
  assertion result.reduction_base = 49.99

#[test]
declaration scope Test_W8CT03_Coder_CommunityAt:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_CommunityAt:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 50.0

#[test]
declaration scope Test_W8CT03_Coder_CommunityAbove:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_CommunityAbove:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5001
  assertion result.reduction_base = 50.01

#[test]
declaration scope Test_W8CT03_Coder_Private:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_Private:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $10.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 90.0

#[test]
declaration scope Test_W8CT03_Coder_NetBeforeShare:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_NetBeforeShare:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $10.01
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 44.995

#[test]
declaration scope Test_W8CT03_Coder_Exhausted:
  output result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Coder_Exhausted:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $101.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion result.reduction_base = 0.0
```
