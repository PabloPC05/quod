> Using Aragon_guarantee_charge

# Pruebas de CCAA_ARAGON:2026:art-122-4

```catala
#[test]
declaration scope Test_AragonGuaranteeCharge_1:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.security_creation equals true
  definition result.security_change equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $10.00

#[test]
declaration scope Test_AragonGuaranteeCharge_2:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_2:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.security_creation equals false
  definition result.security_change equals true
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $10.00

#[test]
declaration scope Test_AragonGuaranteeCharge_3:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_3:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.security_creation equals true
  definition result.security_change equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGuaranteeCharge_4:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_4:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.security_creation equals true
  definition result.security_change equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGuaranteeCharge_5:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_5:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.security_creation equals false
  definition result.security_change equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGuaranteeCharge_6:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_6:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.security_creation equals true
  definition result.security_change equals false
  definition result.beneficiary_sgr equals false
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGuaranteeCharge_7:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_7:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.security_creation equals true
  definition result.security_change equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals false
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGuaranteeCharge_8:
  output result scope Aragon_guarantee_charge.AragonGuaranteeCharge

scope Test_AragonGuaranteeCharge_8:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.security_creation equals true
  definition result.security_change equals false
  definition result.beneficiary_sgr equals true
  definition result.registered_in_aragon equals true
  definition result.liquidable_base equals $0.00
  assertion result.applicable = true
  assertion result.tax_charge = $0.00
```
