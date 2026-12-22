> Using Aragon_general_notarial_charge

# Pruebas de CCAA_ARAGON:2026:art-122-1

```catala
#[test]
declaration scope Test_AragonGeneralNotarialCharge_1:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.subject_to_ajd equals true
  definition result.special_rate equals false
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $150.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_2:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_2:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.subject_to_ajd equals true
  definition result.special_rate equals false
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $150.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_3:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_3:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.subject_to_ajd equals true
  definition result.special_rate equals false
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_4:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_4:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.subject_to_ajd equals true
  definition result.special_rate equals false
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_5:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_5:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.subject_to_ajd equals false
  definition result.special_rate equals false
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_6:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_6:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.subject_to_ajd equals true
  definition result.special_rate equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_7:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_7:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.subject_to_ajd equals true
  definition result.special_rate equals true
  definition result.liquidable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonGeneralNotarialCharge_8:
  output result scope Aragon_general_notarial_charge.AragonGeneralNotarialCharge

scope Test_AragonGeneralNotarialCharge_8:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.subject_to_ajd equals true
  definition result.special_rate equals false
  definition result.liquidable_base equals $0.00
  assertion result.applicable = true
  assertion result.tax_charge = $0.00
```
