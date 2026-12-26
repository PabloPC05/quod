> Using Bizkaia_family_unit
> Using Fiscal_types

# Tests de frontera — `Bizkaia_family_unit` (W2-BI-14)

Umbrales comprobados: 4.896, 235, 35.000, 1.530, 1.955 y 36.000 euros, cada uno en cero, u−0,01, u y u+0,01. edge_classes: negative_money y boundary_dates.

```catala
#[test]
declaration scope Test_BI14_Alimony_1:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Alimony_1:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals true
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = true
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Alimony_2:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Alimony_2:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $234.99
  definition unit.exclusive_custody equals true
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = true
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Alimony_3:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Alimony_3:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $235.00
  definition unit.exclusive_custody equals true
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = true
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Alimony_4:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Alimony_4:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $235.01
  definition unit.exclusive_custody equals true
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = false
  assertion unit.joint_filing_reduction = $0.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_1:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_1:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_2:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_2:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_3:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_3:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_4:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Fixed_4896_0_BizkaiaFamilyUnitReduction_joint_filing_reduction_4:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_1:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_1:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 66
  definition unit.tax_base equals $0.00
  assertion unit.age_deduction_income_limit = $35,000.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_2:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_2:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 66
  definition unit.tax_base equals $34,999.99
  assertion unit.age_deduction_income_limit = $35,000.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_3:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_3:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 66
  definition unit.tax_base equals $35,000.00
  assertion unit.age_deduction_income_limit = $35,000.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_4:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_35000_0_BizkaiaJointFilingLimits_age_deduction_income_limit_4:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 66
  definition unit.tax_base equals $35,000.01
  assertion unit.age_deduction_income_limit = $0.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_1:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_1:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $0.00
  assertion unit.housing_acquisition_annual_limit = $3,060.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_2:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_2:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $1,529.99
  assertion unit.housing_acquisition_annual_limit = $3,060.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_3:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_3:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $1,530.00
  assertion unit.housing_acquisition_annual_limit = $3,060.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_4:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1530_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_4:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $1,530.01
  assertion unit.housing_acquisition_annual_limit = $3,060.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_1:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_1:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 35
  definition unit.tax_base equals $0.00
  assertion unit.housing_acquisition_annual_limit = $3,910.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_2:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_2:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 35
  definition unit.tax_base equals $1,954.99
  assertion unit.housing_acquisition_annual_limit = $3,910.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_3:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_3:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 35
  definition unit.tax_base equals $1,955.00
  assertion unit.housing_acquisition_annual_limit = $3,910.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_4:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_1955_0_BizkaiaJointFilingLimits_housing_acquisition_annual_limit_4:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 35
  definition unit.tax_base equals $1,955.01
  assertion unit.housing_acquisition_annual_limit = $3,910.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_1:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_1:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $0.00
  assertion unit.housing_acquisition_lifetime_limit = $36,000.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_2:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_2:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $35,999.99
  assertion unit.housing_acquisition_lifetime_limit = $36,000.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_3:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_3:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $36,000.00
  assertion unit.housing_acquisition_lifetime_limit = $36,000.00

```
```catala
#[test]
declaration scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_4:
  output unit scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_BI14_Fixed_36000_0_BizkaiaJointFilingLimits_housing_acquisition_lifetime_limit_4:
  definition unit.joint_filing_elected equals true
  definition unit.taxpayer_age equals 40
  definition unit.tax_base equals $36,000.01
  assertion unit.housing_acquisition_lifetime_limit = $36,000.00

```
```catala
#[test]
declaration scope Test_BI14_Negative_Money:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_Negative_Money:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.EconomicallyDependentChildren
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals -$1.00
  definition unit.exclusive_custody equals true
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = true
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_DateBoundary_1:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_DateBoundary_1:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2026-12-30|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = false
  assertion unit.joint_filing_reduction = $0.00

```
```catala
#[test]
declaration scope Test_BI14_DateBoundary_2:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_DateBoundary_2:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2026-12-31|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = true
  assertion unit.joint_filing_reduction = $4,896.00

```
```catala
#[test]
declaration scope Test_BI14_DateBoundary_3:
  output unit scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_BI14_DateBoundary_3:
  definition unit.joint_filing_elected equals true
  definition unit.family_unit_modality equals Bizkaia_family_unit.BizkaiaFamilyUnitModality.SingleParent
  definition unit.declaration_date equals |2027-01-01|
  definition unit.monthly_alimony_per_descendant equals $0.00
  definition unit.exclusive_custody equals false
  definition unit.maintenance_borne_exclusively_by_one_parent equals false
  assertion unit.member_of_a_single_family_unit = false
  assertion unit.joint_filing_reduction = $0.00

```
