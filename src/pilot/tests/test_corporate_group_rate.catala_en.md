> Using Corporate_group_rate

# Pruebas de LIS_27_2014:2026:art-69

```catala
#[test]
declaration scope Test_CorporateGroupRate_1:
  output result scope Corporate_group_rate.CorporateGroupRate

scope Test_CorporateGroupRate_1:
  definition result.representative_rate equals 0.25
  definition result.includes_credit_entity equals false
  assertion result.applicable_rate = 0.25

#[test]
declaration scope Test_CorporateGroupRate_2:
  output result scope Corporate_group_rate.CorporateGroupRate

scope Test_CorporateGroupRate_2:
  definition result.representative_rate equals 0.25
  definition result.includes_credit_entity equals true
  assertion result.applicable_rate = 0.3

#[test]
declaration scope Test_CorporateGroupRate_3:
  output result scope Corporate_group_rate.CorporateGroupRate

scope Test_CorporateGroupRate_3:
  definition result.representative_rate equals 0.15
  definition result.includes_credit_entity equals false
  assertion result.applicable_rate = 0.15

#[test]
declaration scope Test_CorporateGroupRate_4:
  output result scope Corporate_group_rate.CorporateGroupRate

scope Test_CorporateGroupRate_4:
  definition result.representative_rate equals 0.35
  definition result.includes_credit_entity equals true
  assertion result.applicable_rate = 0.3
```
