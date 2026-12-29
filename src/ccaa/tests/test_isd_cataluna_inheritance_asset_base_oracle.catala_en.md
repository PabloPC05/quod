> Using Isd_cataluna_inheritance_asset_base

# W8-CT-03 · valor individual

Los arts. 631-30 a 631-32 aplican la participación del causante al valor neto de cargas específicas. Sobre 100,01 € al 50 % quedan 50,005 € sin redondear.

```catala
#[test]
declaration scope Test_W8CT03_ZeroShare_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_ZeroShare_Oracle:
  definition result.right_value equals $120.00
  definition result.deductible_charges equals $20.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.0
  assertion (result.reduction_base = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT03_BelowHalf_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_BelowHalf_Oracle:
  definition result.right_value equals $120.00
  definition result.deductible_charges equals $20.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.4999
  assertion (result.reduction_base = 49.99)
```

```catala
#[test]
declaration scope Test_W8CT03_Half_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Half_Oracle:
  definition result.right_value equals $120.00
  definition result.deductible_charges equals $20.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT03_AboveHalf_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_AboveHalf_Oracle:
  definition result.right_value equals $120.00
  definition result.deductible_charges equals $20.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5001
  assertion (result.reduction_base = 50.01)
```

```catala
#[test]
declaration scope Test_W8CT03_SeparateProperty_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_SeparateProperty_Oracle:
  definition result.right_value equals $120.00
  definition result.deductible_charges equals $20.00
  definition result.community_property equals false
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 100.0)
```

```catala
#[test]
declaration scope Test_W8CT03_Negative_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Negative_Oracle:
  definition result.right_value equals -$0.01
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT03_Zero_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Zero_Oracle:
  definition result.right_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT03_Cent_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_Cent_Oracle:
  definition result.right_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 0.005)
```

```catala
#[test]
declaration scope Test_W8CT03_FractionalCent_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_FractionalCent_Oracle:
  definition result.right_value equals $100.01
  definition result.deductible_charges equals $0.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 50.005)
```

```catala
#[test]
declaration scope Test_W8CT03_ChargesExceedRight_Oracle:
  result scope Isd_cataluna_inheritance_asset_base.CataloniaIsdInheritanceAssetBase

scope Test_W8CT03_ChargesExceedRight_Oracle:
  definition result.right_value equals $19.99
  definition result.deductible_charges equals $20.00
  definition result.community_property equals true
  definition result.deceased_share equals 0.5
  assertion (result.reduction_base = 0.0)
```
