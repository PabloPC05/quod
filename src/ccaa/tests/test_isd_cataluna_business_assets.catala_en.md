> Using Isd_cataluna_business_assets

# W8-CT-07 · Pruebas de CataloniaIsdBusinessAssets

```catala
#[test]
declaration scope Test_W8CT07_Coder_AmountZero:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_AmountZero:
  definition result.asset_value equals $0.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_AmountBelow:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_AmountBelow:
  definition result.asset_value equals -$0.01
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_AmountAt:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_AmountAt:
  definition result.asset_value equals $0.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_AmountAbove:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_AmountAbove:
  definition result.asset_value equals $0.01
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.01

#[test]
declaration scope Test_W8CT07_Coder_RentalZero:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_RentalZero:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = false
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_RentalBelow:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_RentalBelow:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = false
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_RentalAt:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_RentalAt:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 1
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 100.0

#[test]
declaration scope Test_W8CT07_Coder_RentalAbove:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_RentalAbove:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 2
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 100.0

#[test]
declaration scope Test_W8CT07_Coder_UseZero:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_UseZero:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 0.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_UseBelow:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_UseBelow:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 0.9999
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 99.99

#[test]
declaration scope Test_W8CT07_Coder_UseAt:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_UseAt:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 100.0

#[test]
declaration scope Test_W8CT07_Coder_UseAbove:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_UseAbove:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0001
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 100.0

#[test]
declaration scope Test_W8CT07_Coder_Private:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_Private:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals true
  assertion result.economic_activity = true
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_Unnecessary:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_Unnecessary:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals false
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_Unorganized:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_Unorganized:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals false
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = false
  assertion result.affected_value = 0.0

#[test]
declaration scope Test_W8CT07_Coder_Partial:
  output result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Coder_Partial:
  definition result.asset_value equals $0.01
  definition result.business_use_fraction equals 0.5
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion result.economic_activity = true
  assertion result.affected_value = 0.005
```
