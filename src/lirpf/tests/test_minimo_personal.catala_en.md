> Using Minimo_personal

# Tests de frontera — Art. 57 LIRPF

```catala
#[test]
declaration scope Test_Art57_Age_0:
  output result scope Minimo_personal.TaxpayerPersonalAllowance

scope Test_Art57_Age_0:
  definition result.taxpayer_age equals 0
  assertion result.taxpayer_personal_allowance = $5,550

#[test]
declaration scope Test_Art57_Age_65_Exact:
  output result scope Minimo_personal.TaxpayerPersonalAllowance

scope Test_Art57_Age_65_Exact:
  definition result.taxpayer_age equals 65
  assertion result.taxpayer_personal_allowance = $5,550

#[test]
declaration scope Test_Art57_Age_66:
  output result scope Minimo_personal.TaxpayerPersonalAllowance

scope Test_Art57_Age_66:
  definition result.taxpayer_age equals 66
  assertion result.taxpayer_personal_allowance = $6,700

#[test]
declaration scope Test_Art57_Age_75_Exact:
  output result scope Minimo_personal.TaxpayerPersonalAllowance

scope Test_Art57_Age_75_Exact:
  definition result.taxpayer_age equals 75
  assertion result.taxpayer_personal_allowance = $6,700

#[test]
declaration scope Test_Art57_Age_76:
  output result scope Minimo_personal.TaxpayerPersonalAllowance

scope Test_Art57_Age_76:
  definition result.taxpayer_age equals 76
  assertion result.taxpayer_personal_allowance = $8,100
```
