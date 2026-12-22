> Using Rioja_guarantee_rate

# Pruebas de CCAA_LA_RIOJA:2026:art-51

```catala
#[test]
declaration scope Test_RiojaGuaranteeRate_1:
  output result scope Rioja_guarantee_rate.RiojaGuaranteeRate

scope Test_RiojaGuaranteeRate_1:
  definition result.notarial_document equals true
  definition result.real_security_creation equals true
  definition result.taxpayer_sgr equals true
  definition result.tax_domicile_rioja equals true
  assertion result.applicable = true
  assertion result.applicable_rate = 0.003

#[test]
declaration scope Test_RiojaGuaranteeRate_2:
  output result scope Rioja_guarantee_rate.RiojaGuaranteeRate

scope Test_RiojaGuaranteeRate_2:
  definition result.notarial_document equals false
  definition result.real_security_creation equals true
  definition result.taxpayer_sgr equals true
  definition result.tax_domicile_rioja equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_RiojaGuaranteeRate_3:
  output result scope Rioja_guarantee_rate.RiojaGuaranteeRate

scope Test_RiojaGuaranteeRate_3:
  definition result.notarial_document equals true
  definition result.real_security_creation equals false
  definition result.taxpayer_sgr equals true
  definition result.tax_domicile_rioja equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_RiojaGuaranteeRate_4:
  output result scope Rioja_guarantee_rate.RiojaGuaranteeRate

scope Test_RiojaGuaranteeRate_4:
  definition result.notarial_document equals true
  definition result.real_security_creation equals true
  definition result.taxpayer_sgr equals false
  definition result.tax_domicile_rioja equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_RiojaGuaranteeRate_5:
  output result scope Rioja_guarantee_rate.RiojaGuaranteeRate

scope Test_RiojaGuaranteeRate_5:
  definition result.notarial_document equals true
  definition result.real_security_creation equals true
  definition result.taxpayer_sgr equals true
  definition result.tax_domicile_rioja equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_RiojaGuaranteeRate_6:
  output result scope Rioja_guarantee_rate.RiojaGuaranteeRate

scope Test_RiojaGuaranteeRate_6:
  definition result.notarial_document equals false
  definition result.real_security_creation equals false
  definition result.taxpayer_sgr equals false
  definition result.tax_domicile_rioja equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
