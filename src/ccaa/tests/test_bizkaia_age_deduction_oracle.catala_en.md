> Using Bizkaia_age_deduction
> Using Fiscal_types

# Oracle ciego — W2-BI-20

Esperados calculados a mano desde los arts. 83 y 83 quinquies fijados en `sources/ccaa/2026/bizkaia/NF-13-2013.md`. Para las minoraciones lineales se aplica el tipo legal sobre el exceso de 20.000 euros y `money` redondea una vez al céntimo.

```catala
#[test]
declaration scope Test_W2BI20_Edad64_BaseCero:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad64_BaseCero:
  definition result.taxpayer_age equals 64
  definition result.tax_base equals $0.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad65_BaseCero:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_BaseCero:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $0.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad74_BaseCero:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad74_BaseCero:
  definition result.taxpayer_age equals 74
  definition result.tax_base equals $0.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad75_BaseCero:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_BaseCero:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $0.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_Edad65_Base19_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_Base19_999_99:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $19,999.99
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad75_Base19_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_Base19_999_99:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $19,999.99
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_Viudedad_Base19_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_Base19_999_99:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $19,999.99
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Edad65_Base20_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_Base20_000_00:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad75_Base20_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_Base20_000_00:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $20,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_Viudedad_Base20_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_Base20_000_00:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.00
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Edad65_Base20_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_Base20_000_01:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.01
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad75_Base20_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_Base20_000_01:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $20,000.01
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_Viudedad_Base20_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_Base20_000_01:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.01
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Edad65_Base29_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_Base29_999_99:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $29,999.99
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad75_Base29_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_Base29_999_99:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $29,999.99
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_Base29_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_Base29_999_99:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $29,999.99
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad65_Base30_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_Base30_000_00:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $30,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad75_Base30_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_Base30_000_00:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $30,000.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_Base30_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_Base30_000_00:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.00
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad65_Base30_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad65_Base30_000_01:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $30,000.01
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad75_Base30_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad75_Base30_000_01:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $30,000.01
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_Base30_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_Base30_000_01:
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.01
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Conjunta_34_999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Conjunta_34_999_99:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $34,999.99
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Conjunta_35_000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Conjunta_35_000_00:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $35,000.00
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Conjunta_35_000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Conjunta_35_000_01:
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $35,000.01
  definition result.joint_filing_elected equals true
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Negativo:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Negativo:
  definition result.taxpayer_age equals 75
  definition result.tax_base equals -$1.00
  definition result.joint_filing_elected equals false
  assertion result.age_deduction = $714.00
```
