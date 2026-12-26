> Using Bizkaia_family_unit

# Blind Oracle — W2-BI-14 (arts. 73, 98 y 99 NF 13/2013)

Cálculos manuales desde el texto fijado. El umbral de alimentos es inclusivo: hasta 235 euros mensuales por descendiente en custodia exclusiva (art. 98.1.D). La reducción conjunta es 4.896 euros por declaración (art. 73). Los importes de los arts. 83 y 87 se aplican según los límites expresos de los arts. 99.2.d y e.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Alimony_Zero:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Alimony_Zero:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Alimony_234_99:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Alimony_234_99:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $234.99
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Alimony_235_00:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Alimony_235_00:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $235.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Alimony_235_01:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Alimony_235_01:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $0.00
  assertion result.member_of_a_single_family_unit = false
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Zero:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Zero:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Reduction_4895_99:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Reduction_4895_99:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Reduction_4896_00:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Reduction_4896_00:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Reduction_4896_01:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Reduction_4896_01:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Base_Zero:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_Bizkaia_W2BI14_Base_Zero:
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $0.00
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Base_34999_99:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_Bizkaia_W2BI14_Base_34999_99:
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $34,999.99
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Base_35000_00:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_Bizkaia_W2BI14_Base_35000_00:
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $35,000.00
  assertion result.age_deduction_income_limit = $35,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Base_35000_01:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_Bizkaia_W2BI14_Base_35000_01:
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $35,000.01
  assertion result.age_deduction_income_limit = $0.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Under36:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_Bizkaia_W2BI14_Under36:
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 35
  definition result.tax_base equals $20,000.00
  assertion result.age_deduction_income_limit = $0.00
  assertion result.housing_acquisition_annual_limit = $3,910.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Age36:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits
scope Test_Bizkaia_W2BI14_Age36:
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 36
  definition result.tax_base equals $20,000.00
  assertion result.age_deduction_income_limit = $0.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Before_Year_End:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Before_Year_End:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 30)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $0.00
  assertion result.member_of_a_single_family_unit = false
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_At_Year_End:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_At_Year_End:
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI14_Negative_Money:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction
scope Test_Bizkaia_W2BI14_Negative_Money:
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition result.declaration_date equals Date.of_year_month_day of (2026, 12, 31)
  definition result.monthly_alimony_per_descendant equals -$1.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $0.00
  assertion result.member_of_a_single_family_unit = true
```
