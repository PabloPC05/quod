> Using Isd_cataluna_inheritance_insurance

# W8-CT-06 · seguros

El art. 631-5 reduce el total admisible al 100 % hasta 25.000 € por contribuyente. La opción por la disposición transitoria cuarta excluye la reducción.

```catala
#[test]
declaration scope Test_W8CT06_Negative_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Negative_Oracle:
  definition result.eligible_life_insurance equals -$0.01
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT06_Zero_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Zero_Oracle:
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT06_Cent_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Cent_Oracle:
  definition result.eligible_life_insurance equals $0.01
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $0.01)
  assertion (result.life_insurance_reduction_exact = 0.01)
```

```catala
#[test]
declaration scope Test_W8CT06_BelowCap_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_BelowCap_Oracle:
  definition result.eligible_life_insurance equals $24,999.99
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $24,999.99)
  assertion (result.life_insurance_reduction_exact = 24999.99)
```

```catala
#[test]
declaration scope Test_W8CT06_AtCap_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_AtCap_Oracle:
  definition result.eligible_life_insurance equals $25,000.00
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $25,000.00)
  assertion (result.life_insurance_reduction_exact = 25000.0)
```

```catala
#[test]
declaration scope Test_W8CT06_AboveCap_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_AboveCap_Oracle:
  definition result.eligible_life_insurance equals $25,000.01
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $25,000.00)
  assertion (result.life_insurance_reduction_exact = 25000.0)
```

```catala
#[test]
declaration scope Test_W8CT06_SeveralPolicies_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_SeveralPolicies_Oracle:
  definition result.eligible_life_insurance equals $42,000.00
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $25,000.00)
  assertion (result.life_insurance_reduction_exact = 25000.0)
```

```catala
#[test]
declaration scope Test_W8CT06_BelowHundred_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_BelowHundred_Oracle:
  definition result.eligible_life_insurance equals $99.99
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $99.99)
  assertion (result.life_insurance_reduction_exact = 99.99)
```

```catala
#[test]
declaration scope Test_W8CT06_Hundred_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Hundred_Oracle:
  definition result.eligible_life_insurance equals $100.00
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $100.00)
  assertion (result.life_insurance_reduction_exact = 100.0)
```

```catala
#[test]
declaration scope Test_W8CT06_AboveHundred_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_AboveHundred_Oracle:
  definition result.eligible_life_insurance equals $100.01
  definition result.transitional_insurance_elected equals false
  assertion (result.life_insurance_reduction = $100.01)
  assertion (result.life_insurance_reduction_exact = 100.01)
```

```catala
#[test]
declaration scope Test_W8CT06_Transitional_Oracle:
  result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Transitional_Oracle:
  definition result.eligible_life_insurance equals $25,000.00
  definition result.transitional_insurance_elected equals true
  assertion (result.life_insurance_reduction = $0.00)
  assertion (result.life_insurance_reduction_exact = 0.0)
```
