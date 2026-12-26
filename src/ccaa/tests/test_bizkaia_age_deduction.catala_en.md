> Using Bizkaia_age_deduction
> Using Fiscal_types

# W2-BI-20 — Umbrales de base imponible y edad

```catala
#[test]
declaration scope Test_BI20_Age_65_At_20000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_65_At_20000:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_BI20_Age_75_At_20000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_75_At_20000:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_BI20_Age_64_Zero:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_64_Zero:
  definition result.taxpayer_age equals 64
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_BI20_Age_20k_Minus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_20k_Minus_Cent:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $19,999.99
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_BI20_Age_20k_Plus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_20k_Plus_Cent:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.01
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_BI20_Age_30k_Minus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_30k_Minus_Cent:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $29,999.99
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_BI20_Age_30k_At_Threshold:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_30k_At_Threshold:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $30,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_BI20_Age_30k_Plus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_30k_Plus_Cent:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $30,000.01
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_BI20_Joint_35k_At_Threshold:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Joint_35k_At_Threshold:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $35,000.00
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_BI20_Joint_35k_Plus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Joint_35k_Plus_Cent:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $35,000.01
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_BI20_Widowhood_Thresholds:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Widowhood_Thresholds:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.00
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_BI20_Widowhood_Linear_And_Floor:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Widowhood_Linear_And_Floor:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $29,999.99
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_BI20_Negative_Base_Is_Floored:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Negative_Base_Is_Floored:
  definition result.widow_or_widower equals true
  definition result.tax_base equals -$1.00
  assertion result.widowhood_deduction = $200.00
#[test]
declaration scope Test_BI20_Age_65_Plus_One_Year:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_65_Plus_One_Year:
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_BI20_Age_75_Minus_One_Year:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_75_Minus_One_Year:
  definition result.taxpayer_age equals 74
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_BI20_Age_75_Plus_One_Year:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_75_Plus_One_Year:
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_BI20_Age_35k_Minus_Cent_Joint:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Age_35k_Minus_Cent_Joint:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $34,999.99
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_BI20_Widowhood_20k_Minus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Widowhood_20k_Minus_Cent:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $19,999.99
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_BI20_Widowhood_20k_Plus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Widowhood_20k_Plus_Cent:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.01
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_BI20_Widowhood_30k_At_Threshold:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Widowhood_30k_At_Threshold:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.00
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_BI20_Widowhood_30k_Plus_Cent:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction
scope Test_BI20_Widowhood_30k_Plus_Cent:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.01
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_BI20_Negative_Age_Base_Is_Floored:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Negative_Age_Base_Is_Floored:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals -$1.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_BI20_Joint_At_25k_Uses_Full_Amount:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction
scope Test_BI20_Joint_At_25k_Uses_Full_Amount:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $25,000.00
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $393.00

```
