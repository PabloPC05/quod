> Using Isd_cataluna_business_assets

# W8-CT-07 · Actividad y afectación

Los arts. 631-7, 631-8 y 631-13 distinguen actividad y afectación del activo. Se comprueba la plantilla del arrendador y la parte de uso efectivo sin redondeo.

```catala
#[test]
declaration scope Test_W8CT07_RentalStaff0_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_RentalStaff0_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = false)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_RentalStaff1_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_RentalStaff1_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 1
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 100.0)
```

```catala
#[test]
declaration scope Test_W8CT07_RentalStaff2_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_RentalStaff2_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals true
  definition result.full_time_employees equals 2
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 100.0)
```

```catala
#[test]
declaration scope Test_W8CT07_NoActivity_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_NoActivity_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals false
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = false)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_Private_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Private_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals true
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_Unnecessary_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Unnecessary_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals false
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_NoUse_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_NoUse_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 0.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_Partial_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Partial_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 0.9999
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 99.99)
```

```catala
#[test]
declaration scope Test_W8CT07_Full_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Full_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 100.0)
```

```catala
#[test]
declaration scope Test_W8CT07_Capped_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Capped_Oracle:
  definition result.asset_value equals $100.00
  definition result.business_use_fraction equals 1.0001
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 100.0)
```

```catala
#[test]
declaration scope Test_W8CT07_FractionalCent_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_FractionalCent_Oracle:
  definition result.asset_value equals $100.01
  definition result.business_use_fraction equals 0.25
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 25.0025)
```

```catala
#[test]
declaration scope Test_W8CT07_ExcludedNegative_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_ExcludedNegative_Oracle:
  definition result.asset_value equals -$0.01
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals true
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_Zero_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Zero_Oracle:
  definition result.asset_value equals $0.00
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT07_Cent_Oracle:
  result scope Isd_cataluna_business_assets.CataloniaIsdBusinessAssets

scope Test_W8CT07_Cent_Oracle:
  definition result.asset_value equals $0.01
  definition result.business_use_fraction equals 1.0
  definition result.organized_activity equals true
  definition result.rental_activity equals false
  definition result.full_time_employees equals 0
  definition result.necessary_asset equals true
  definition result.private_or_excluded_asset equals false
  assertion (result.economic_activity = true)
  assertion (result.affected_value = 0.01)
```
