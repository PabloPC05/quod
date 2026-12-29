> Using Isd_cataluna_inheritance_insurance

# W8-CT-06 · Pruebas de CataloniaIsdInheritanceInsurance

```catala
#[test]
declaration scope Test_W8CT06_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_AmountZero:
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT06_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_AmountBelow:
  definition result.eligible_life_insurance equals -$0.01
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT06_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_AmountAt:
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT06_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_AmountAbove:
  definition result.eligible_life_insurance equals $0.01
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $0.01
  assertion result.life_insurance_reduction_exact = 0.01

#[test]
declaration scope Test_W8CT06_Coder_LimitZero:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_LimitZero:
  definition result.eligible_life_insurance equals $0.00
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT06_Coder_LimitBelow:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_LimitBelow:
  definition result.eligible_life_insurance equals $24,999.99
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $24,999.99
  assertion result.life_insurance_reduction_exact = 24999.99

#[test]
declaration scope Test_W8CT06_Coder_LimitAt:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_LimitAt:
  definition result.eligible_life_insurance equals $25,000.00
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $25,000.00
  assertion result.life_insurance_reduction_exact = 25000.0

#[test]
declaration scope Test_W8CT06_Coder_LimitAbove:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_LimitAbove:
  definition result.eligible_life_insurance equals $25,000.01
  definition result.transitional_insurance_elected equals false
  assertion result.life_insurance_reduction = $25,000.00
  assertion result.life_insurance_reduction_exact = 25000.0

#[test]
declaration scope Test_W8CT06_Coder_Transitional:
  output result scope Isd_cataluna_inheritance_insurance.CataloniaIsdInheritanceInsurance

scope Test_W8CT06_Coder_Transitional:
  definition result.eligible_life_insurance equals $30,000.00
  definition result.transitional_insurance_elected equals true
  assertion result.life_insurance_reduction = $0.00
  assertion result.life_insurance_reduction_exact = 0.0
```
