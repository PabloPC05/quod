> Using Isd_cataluna_inheritance_nature

# W8-CT-16 · patrimonio natural

Los arts. 631-27 y 631-28 requieren a la vez dedicación forestal y espacio protegido. El vínculo hasta tercer grado y la permanencia decenal o fallecimiento llegan como indicadores.

```catala
#[test]
declaration scope Test_W8CT16_ProtectedThirdDegree_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_ProtectedThirdDegree_Oracle:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $95.00)
  assertion (result.nature_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT16_FourthDegree_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_FourthDegree_Oracle:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals false
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $0.00)
  assertion (result.nature_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT16_OutsideProtectedArea_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_OutsideProtectedArea_Oracle:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals false
  definition result.retention_met equals true
  assertion (result.nature_reduction = $0.00)
  assertion (result.nature_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT16_NotForest_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_NotForest_Oracle:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals false
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $0.00)
  assertion (result.nature_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT16_EarlyDisposal_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_EarlyDisposal_Oracle:
  definition result.reduction_base equals 100.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals false
  assertion (result.nature_reduction = $0.00)
  assertion (result.nature_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT16_Zero_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Zero_Oracle:
  definition result.reduction_base equals 0.0
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $0.00)
  assertion (result.nature_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT16_Cent_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_Cent_Oracle:
  definition result.reduction_base equals 0.01
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $0.01)
  assertion (result.nature_reduction_exact = 0.0095)
```

```catala
#[test]
declaration scope Test_W8CT16_HalfCentBase_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_HalfCentBase_Oracle:
  definition result.reduction_base equals 0.005
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $0.00)
  assertion (result.nature_reduction_exact = 0.00475)
```

```catala
#[test]
declaration scope Test_W8CT16_NonIntegralBase_Oracle:
  result scope Isd_cataluna_inheritance_nature.CataloniaIsdInheritanceNature

scope Test_W8CT16_NonIntegralBase_Oracle:
  definition result.reduction_base equals 100.01
  definition result.eligible_relative equals true
  definition result.forest_land equals true
  definition result.protected_area equals true
  definition result.retention_met equals true
  assertion (result.nature_reduction = $95.01)
  assertion (result.nature_reduction_exact = 95.0095)
```
