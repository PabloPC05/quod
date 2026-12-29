> Using Isd_cataluna_inheritance_home

# W8-CT-12 · Pruebas de CataloniaIsdInheritanceHome

```catala
#[test]
declaration scope Test_W8CT12_Coder_Cap500000Zero:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap500000Zero:
  definition result.reduction_base equals (decimal of $0.00) / 95%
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_Cap500000Below:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap500000Below:
  definition result.reduction_base equals (decimal of $499,999.99) / 95%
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
  assertion result.habitual_home_reduction = $499,999.99
  assertion result.habitual_home_reduction_exact = 499999.99

#[test]
declaration scope Test_W8CT12_Coder_Cap500000At:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap500000At:
  definition result.reduction_base equals (decimal of $500,000.00) / 95%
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
  assertion result.habitual_home_reduction = $500,000.00
  assertion result.habitual_home_reduction_exact = 500000.0

#[test]
declaration scope Test_W8CT12_Coder_Cap500000Above:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap500000Above:
  definition result.reduction_base equals (decimal of $500,000.01) / 95%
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
  assertion result.habitual_home_reduction = $500,000.00
  assertion result.habitual_home_reduction_exact = 500000.0

#[test]
declaration scope Test_W8CT12_Coder_Cap180000Zero:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap180000Zero:
  definition result.reduction_base equals (decimal of $0.00) / 95%
  definition result.ownership_fraction equals 0.25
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_Cap180000Below:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap180000Below:
  definition result.reduction_base equals (decimal of $179,999.99) / 95%
  definition result.ownership_fraction equals 0.25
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
  assertion result.habitual_home_reduction = $179,999.99
  assertion result.habitual_home_reduction_exact = 179999.99

#[test]
declaration scope Test_W8CT12_Coder_Cap180000At:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap180000At:
  definition result.reduction_base equals (decimal of $180,000.00) / 95%
  definition result.ownership_fraction equals 0.25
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
  assertion result.habitual_home_reduction = $180,000.00
  assertion result.habitual_home_reduction_exact = 180000.0

#[test]
declaration scope Test_W8CT12_Coder_Cap180000Above:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_Cap180000Above:
  definition result.reduction_base equals (decimal of $180,000.01) / 95%
  definition result.ownership_fraction equals 0.25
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
  assertion result.habitual_home_reduction = $180,000.00
  assertion result.habitual_home_reduction_exact = 180000.0

#[test]
declaration scope Test_W8CT12_Coder_ProRated:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_ProRated:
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
  assertion result.habitual_home_reduction = $250,000.00
  assertion result.habitual_home_reduction_exact = 250000.0

#[test]
declaration scope Test_W8CT12_Coder_MutualSupport:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_MutualSupport:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_CollateralZero:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CollateralZero:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_CollateralBelow:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CollateralBelow:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_CollateralAt:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CollateralAt:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_CollateralAbove:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CollateralAbove:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_CohabitationZero:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CohabitationZero:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_CohabitationBelow:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CohabitationBelow:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_CohabitationAt:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CohabitationAt:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_CohabitationAbove:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CohabitationAbove:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_ParkingZero:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_ParkingZero:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_ParkingBelow:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_ParkingBelow:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_ParkingAt:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_ParkingAt:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_ParkingAbove:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_ParkingAbove:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_UnownedZero:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_UnownedZero:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_UnownedBelow:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_UnownedBelow:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_UnownedAt:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_UnownedAt:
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
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_UnownedAbove:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_UnownedAbove:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_CareHome:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_CareHome:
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
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_OtherHomeOwned:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_OtherHomeOwned:
  definition result.reduction_base equals 100.0
  definition result.ownership_fraction equals 1.0
  definition result.home_direct_relative_or_spouse equals true
  definition result.mutual_support_equivalence equals false
  definition result.collateral_relative equals false
  definition result.completed_age equals 0
  definition result.cohabitation_years equals 0
  definition result.parking_spaces equals 0
  definition result.dwelling_qualified equals true
  definition result.years_since_move equals 4
  definition result.last_residence_in_care equals false
  definition result.retained_or_death equals true
  definition result.equivalent_reinvestment equals false
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_WithoutDwellingQualified:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_WithoutDwellingQualified:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_WithoutRetainedOrDeath:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_WithoutRetainedOrDeath:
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
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_SubstitutionAbsent:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_SubstitutionAbsent:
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
  definition result.sale_date equals Present content |2026-08-31|
  definition result.reinvestment_date equals Absent
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_SubstitutionTooEarly:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_SubstitutionTooEarly:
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
  definition result.sale_date equals Present content |2026-08-31|
  definition result.reinvestment_date equals Present content |2026-08-30|
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_SubstitutionSale:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_SubstitutionSale:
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
  definition result.sale_date equals Present content |2026-08-31|
  definition result.reinvestment_date equals Present content |2026-08-31|
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_SubstitutionBefore:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_SubstitutionBefore:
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
  definition result.sale_date equals Present content |2026-08-31|
  definition result.reinvestment_date equals Present content |2027-02-27|
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_SubstitutionDeadline:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_SubstitutionDeadline:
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
  definition result.sale_date equals Present content |2026-08-31|
  definition result.reinvestment_date equals Present content |2027-02-28|
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $95.00
  assertion result.habitual_home_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT12_Coder_SubstitutionLate:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_SubstitutionLate:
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
  definition result.sale_date equals Present content |2026-08-31|
  definition result.reinvestment_date equals Present content |2027-03-01|
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT12_Coder_MissingSale:
  output result scope Isd_cataluna_inheritance_home.CataloniaIsdInheritanceHome

scope Test_W8CT12_Coder_MissingSale:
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
  definition result.sale_date equals Absent
  definition result.reinvestment_date equals Present content |2026-12-31|
  definition result.residence_in_unowned_home equals false
  assertion result.habitual_home_reduction = $0.00
  assertion result.habitual_home_reduction_exact = 0.0
```
