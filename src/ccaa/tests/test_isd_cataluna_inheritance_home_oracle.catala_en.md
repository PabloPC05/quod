> Using Isd_cataluna_inheritance_home

# W8-CT-12 · vivienda habitual

Los arts. 631-17 a 631-19 limitan el resultado del 95 % por la participación en 500.000 € con un mínimo individual de 180.000 €. La permanencia quinquenal o muerte se recibe acreditada. La reinversión se contrasta día a día al vencer el sexto mes.

```catala
#[test]
declaration scope Test_W8CT12_Zero_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Zero_Oracle:
  definition result.reduction_base equals decimal of $0.00
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_BelowMinimum_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_BelowMinimum_Oracle:
  definition result.reduction_base equals decimal of $179,999.99
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $170,999.99)
  assertion (result.habitual_home_reduction_exact = 170999.9905)
```

```catala
#[test]
declaration scope Test_W8CT12_AtMinimum_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_AtMinimum_Oracle:
  definition result.reduction_base equals decimal of $180,000.00
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $171,000.00)
  assertion (result.habitual_home_reduction_exact = 171000.0)
```

```catala
#[test]
declaration scope Test_W8CT12_AboveMinimum_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_AboveMinimum_Oracle:
  definition result.reduction_base equals decimal of $180,000.01
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $171,000.01)
  assertion (result.habitual_home_reduction_exact = 171000.0095)
```

```catala
#[test]
declaration scope Test_W8CT12_BelowGlobal_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_BelowGlobal_Oracle:
  definition result.reduction_base equals decimal of $499,999.99
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $474,999.99)
  assertion (result.habitual_home_reduction_exact = 474999.9905)
```

```catala
#[test]
declaration scope Test_W8CT12_AtGlobal_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_AtGlobal_Oracle:
  definition result.reduction_base equals decimal of $500,000.00
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $475,000.00)
  assertion (result.habitual_home_reduction_exact = 475000.0)
```

```catala
#[test]
declaration scope Test_W8CT12_AboveGlobal_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_AboveGlobal_Oracle:
  definition result.reduction_base equals decimal of $500,000.01
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $475,000.01)
  assertion (result.habitual_home_reduction_exact = 475000.0095)
```

```catala
#[test]
declaration scope Test_W8CT12_UnderFloorCap_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_UnderFloorCap_Oracle:
  definition result.reduction_base equals 189473.67
  definition result.ownership_fraction equals 0.2
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $179,999.99)
  assertion (result.habitual_home_reduction_exact = 179999.9865)
```

```catala
#[test]
declaration scope Test_W8CT12_OverFloorCap_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_OverFloorCap_Oracle:
  definition result.reduction_base equals 189473.69
  definition result.ownership_fraction equals 0.2
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $180,000.00)
  assertion (result.habitual_home_reduction_exact = 180000.0)
```

```catala
#[test]
declaration scope Test_W8CT12_UnderFullCap_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_UnderFullCap_Oracle:
  definition result.reduction_base equals 526315.78
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $499,999.99)
  assertion (result.habitual_home_reduction_exact = 499999.991)
```

```catala
#[test]
declaration scope Test_W8CT12_OverFullCap_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_OverFullCap_Oracle:
  definition result.reduction_base equals 526315.79
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $500,000.00)
  assertion (result.habitual_home_reduction_exact = 500000.0)
```

```catala
#[test]
declaration scope Test_W8CT12_HalfShare_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_HalfShare_Oracle:
  definition result.reduction_base equals 300000.0
  definition result.ownership_fraction equals 0.5
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $250,000.00)
  assertion (result.habitual_home_reduction_exact = 250000.0)
```

```catala
#[test]
declaration scope Test_W8CT12_FloorEquality_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_FloorEquality_Oracle:
  definition result.reduction_base equals 300000.0
  definition result.ownership_fraction equals 0.36
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $180,000.00)
  assertion (result.habitual_home_reduction_exact = 180000.0)
```

```catala
#[test]
declaration scope Test_W8CT12_AboveFloor_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_AboveFloor_Oracle:
  definition result.reduction_base equals 300000.0
  definition result.ownership_fraction equals 0.3601
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $180,050.00)
  assertion (result.habitual_home_reduction_exact = 180050.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral0Years2_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral0Years2_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 2
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral64Years2_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral64Years2_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 64
  definition result.cohabitation_years equals 2
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral65Years2_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral65Years2_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 65
  definition result.cohabitation_years equals 2
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral66Years2_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral66Years2_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 2
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral66Years0_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral66Years0_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral66Years1_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral66Years1_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 1
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Collateral66Years3_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Collateral66Years3_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals true
  definition result.completed_age equals 66
  definition result.cohabitation_years equals 3
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_MutualSupport_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_MutualSupport_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals true
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Unrelated_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Unrelated_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals false
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_NotHabitual_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_NotHabitual_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals false
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Parking0_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Parking0_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Parking1_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Parking1_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 1
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Parking2_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Parking2_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 2
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Parking3_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Parking3_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 3
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Moved0_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Moved0_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals true
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Moved9_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Moved9_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 9
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals true
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Moved10_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Moved10_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 10
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals true
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Moved11_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Moved11_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 11
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals true
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_ResidentialCare_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_ResidentialCare_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 11
  definition result.last_residence_in_care equals true
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals true
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_SaleWithoutReplacement_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_SaleWithoutReplacement_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals false
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_Immediate_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Immediate_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals false
  definition result.equivalent_reinvestment equals true
  definition result.sale_date equals Present content |2026-03-31|
  definition result.reinvestment_date equals Present content |2026-03-31|
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_DayBefore_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_DayBefore_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals false
  definition result.equivalent_reinvestment equals true
  definition result.sale_date equals Present content |2026-03-31|
  definition result.reinvestment_date equals Present content |2026-09-29|
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_LastDay_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_LastDay_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals false
  definition result.equivalent_reinvestment equals true
  definition result.sale_date equals Present content |2026-03-31|
  definition result.reinvestment_date equals Present content |2026-09-30|
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $95.00)
  assertion (result.habitual_home_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT12_TooLate_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_TooLate_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals false
  definition result.equivalent_reinvestment equals true
  definition result.sale_date equals Present content |2026-03-31|
  definition result.reinvestment_date equals Present content |2026-10-01|
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT12_InsufficientValue_Oracle:
  result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_InsufficientValue_Oracle:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 0
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals false
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Present content |2026-03-31|
  definition result.reinvestment_date equals Present content |2026-09-30|
  definition result.residence_in_unowned_home equals false
  assertion (result.habitual_home_reduction = $0.00)
  assertion (result.habitual_home_reduction_exact = 0.0)
```
