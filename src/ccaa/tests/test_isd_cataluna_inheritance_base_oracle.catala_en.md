> Using Isd_cataluna_inheritance_base

# W8-CT-18 · base liquidable y acumulación

El art. 631-1 y los arts. 20 y 30 LISD separan liquidable actual, teórica y diferencia firmada. El llamador selecciona porciones compatibles y filtra las transmisiones previas por los cuatro años. Se suman importes exactos de porciones distintas.

```catala
#[test]
declaration scope Test_W8CT18_Negative_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $0.00)
  assertion (result.state_difference = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT18_Zero_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $0.00)
  assertion (result.state_difference = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT18_Cent_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.01)
  assertion (result.theoretical_taxable_base = $0.01)
  assertion (result.state_difference = $0.01)
```

```catala
#[test]
declaration scope Test_W8CT18_EmptyHistory_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_EmptyHistory_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $100.00)
  assertion (result.theoretical_taxable_base = $100.00)
  assertion (result.state_difference = $20.00)
```

```catala
#[test]
declaration scope Test_W8CT18_FourYearLimit_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_FourYearLimit_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$40.00]
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $100.00)
  assertion (result.theoretical_taxable_base = $140.00)
  assertion (result.state_difference = $20.00)
```

```catala
#[test]
declaration scope Test_W8CT18_WithinFourYears_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_WithinFourYears_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$40.00; $20.00]
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $100.00)
  assertion (result.theoretical_taxable_base = $160.00)
  assertion (result.state_difference = $20.00)
```

```catala
#[test]
declaration scope Test_W8CT18_OlderTransferExcluded_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_OlderTransferExcluded_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $20.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $100.00)
  assertion (result.theoretical_taxable_base = $120.00)
  assertion (result.state_difference = $20.00)
```

```catala
#[test]
declaration scope Test_W8CT18_AccumulatedAndSplit_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_AccumulatedAndSplit_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$40.00]
  definition result.split_ownership_increment equals $20.01
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $100.00)
  assertion (result.theoretical_taxable_base = $160.01)
  assertion (result.state_difference = $20.00)
```

```catala
#[test]
declaration scope Test_W8CT18_ExhaustedCurrent_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_ExhaustedCurrent_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$40.00]
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 8000.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $40.00)
  assertion (result.state_difference = -$80.00)
```

```catala
#[test]
declaration scope Test_W8CT18_StateOnly_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_StateOnly_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $80.00)
  assertion (result.theoretical_taxable_base = $80.00)
  assertion (result.state_difference = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT18_SeniorInsteadOfDisability_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_SeniorInsteadOfDisability_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.state_comparator equals $375,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 100000.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 275000.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $25,000.00)
  assertion (result.theoretical_taxable_base = $25,000.00)
  assertion (result.state_difference = -$350,000.00)
```

```catala
#[test]
declaration scope Test_W8CT18_ExactSum_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_ExactSum_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.00475
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.00475
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $99.99)
  assertion (result.theoretical_taxable_base = $99.99)
  assertion (result.state_difference = $19.99)
```

```catala
#[test]
declaration scope Test_W8CT18_EmployeeWithoutKinship_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_EmployeeWithoutKinship_Oracle:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $10,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 1900.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $8,100.00)
  assertion (result.theoretical_taxable_base = $8,100.00)
  assertion (result.state_difference = -$1,900.00)
```

En porciones distintas se aplican las reducciones por negocio y participaciones.
Por otro bien transmitido el año natural siguiente, el 50 % de 19.900 € supera la cuota
anterior satisfecha y aporta 9.950 € por sobreimposición (art. 631-29). Las reducciones
suman 602.000 €. A la base liquidable de 98.000 € se añaden 3.000 € acumulables y
2.000 € por desmembración solo para la teórica.

```catala
#[test]
declaration scope Test_W8CT18_DistinctAssets_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_DistinctAssets_Oracle:
  definition result.taxable_base equals $700,000.00
  definition result.state_comparator equals $600,000.00
  definition result.retained_state_reductions equals 345.0
  definition result.prior_reduced_bases equals [$3,000.00]
  definition result.split_ownership_increment equals $2,000.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 100000.0
  definition result.disability_reduction_exact equals 275000.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 25000.0
  definition result.family_business_reduction_exact equals 950.0
  definition result.shares_reduction_exact equals 970.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 180000.0
  definition result.forest_reduction_exact equals 9500.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 95.0
  definition result.nature_reduction_exact equals 190.0
  definition result.repeat_reduction_exact equals 9950.0
  assertion (result.reduced_taxable_base = $98,000.00)
  assertion (result.theoretical_taxable_base = $103,000.00)
  assertion (result.state_difference = -$502,000.00)
```

El art. 631-23.4 y el ADR 084 (§§ 1 y 5) exigen liquidar por separado las dos opciones.
En los dos casos siguientes las reducciones comunes suman 590.180 €, incluidos 50 €
por sobreimposición. La opción agraria añade 9.900 € y deja 99.920 € de base liquidable.

```catala
#[test]
declaration scope Test_W8CT18_FarmElection_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_FarmElection_Oracle:
  definition result.taxable_base equals $700,000.00
  definition result.state_comparator equals $600,000.00
  definition result.retained_state_reductions equals 345.0
  definition result.prior_reduced_bases equals [$3,000.00]
  definition result.split_ownership_increment equals $2,000.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 100000.0
  definition result.disability_reduction_exact equals 275000.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 25000.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 180000.0
  definition result.forest_reduction_exact equals 9500.0
  definition result.farm_reduction_exact equals 9900.0
  definition result.historical_heritage_reduction_exact equals 95.0
  definition result.nature_reduction_exact equals 190.0
  definition result.repeat_reduction_exact equals 50.0
  assertion (result.reduced_taxable_base = $99,920.00)
  assertion (result.theoretical_taxable_base = $104,920.00)
  assertion (result.state_difference = -$500,080.00)
```

La opción de negocio y participaciones añade 950 € y 970 €, sin reducción agraria.
La base liquidable es de 107.900 €.

```catala
#[test]
declaration scope Test_W8CT18_BusinessAndSharesElection_Oracle:
  result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_BusinessAndSharesElection_Oracle:
  definition result.taxable_base equals $700,000.00
  definition result.state_comparator equals $600,000.00
  definition result.retained_state_reductions equals 345.0
  definition result.prior_reduced_bases equals [$3,000.00]
  definition result.split_ownership_increment equals $2,000.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 100000.0
  definition result.disability_reduction_exact equals 275000.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 25000.0
  definition result.family_business_reduction_exact equals 950.0
  definition result.shares_reduction_exact equals 970.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 180000.0
  definition result.forest_reduction_exact equals 9500.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 95.0
  definition result.nature_reduction_exact equals 190.0
  definition result.repeat_reduction_exact equals 50.0
  assertion (result.reduced_taxable_base = $107,900.00)
  assertion (result.theoretical_taxable_base = $112,900.00)
  assertion (result.state_difference = -$492,100.00)
```
