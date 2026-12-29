> Using Isd_cataluna_inheritance_heritage

# W8-CT-15 · patrimonio cultural

Los arts. 631-25 y 631-26 admiten la obra propia del artista y exceptúan la entrega pública gratuita del mantenimiento quinquenal. Se prueban las dos vías y el parentesco acreditado hasta tercer grado.

```catala
#[test]
declaration scope Test_W8CT15_RegisteredThirdDegree_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_RegisteredThirdDegree_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $95.00)
  assertion (result.historical_heritage_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT15_FourthDegree_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_FourthDegree_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals false
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT15_OwnWork_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_OwnWork_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals true
  assertion (result.historical_heritage_reduction = $95.00)
  assertion (result.historical_heritage_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT15_BothTitlesOnce_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_BothTitlesOnce_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals true
  assertion (result.historical_heritage_reduction = $95.00)
  assertion (result.historical_heritage_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT15_Unqualified_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Unqualified_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals false
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT15_EarlyDisposal_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_EarlyDisposal_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT15_PublicGift_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_PublicGift_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals true
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $95.00)
  assertion (result.historical_heritage_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT15_GiftOutsideFamily_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_GiftOutsideFamily_Oracle:
  definition result.heritage_value equals $100.00
  definition result.eligible_relative equals false
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals false
  definition result.gratuitous_public_transfer equals true
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT15_Negative_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Negative_Oracle:
  definition result.heritage_value equals -$0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT15_Zero_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Zero_Oracle:
  definition result.heritage_value equals $0.00
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT15_Cent_Oracle:
  result scope Isd_cataluna_inheritance_heritage.CataloniaIsdInheritanceHeritage

scope Test_W8CT15_Cent_Oracle:
  definition result.heritage_value equals $0.01
  definition result.eligible_relative equals true
  definition result.registered_or_exempt_asset equals true
  definition result.retention_met equals true
  definition result.gratuitous_public_transfer equals false
  definition result.qualifying_own_work equals false
  assertion (result.historical_heritage_reduction = $0.01)
  assertion (result.historical_heritage_reduction_exact = 0.0095)
```
