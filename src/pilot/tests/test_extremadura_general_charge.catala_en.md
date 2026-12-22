> Using Extremadura_general_charge

# Pruebas de CCAA_EXTREMADURA:2026:art-46

```catala
#[test]
declaration scope Test_ExtremaduraGeneralCharge_1:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = true
  assertion result.charge = $15.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_2:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_2:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = true
  assertion result.charge = $15.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_3:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_3:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals true
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = false
  assertion result.charge = $0.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_4:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_4:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals true
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = false
  assertion result.charge = $0.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_5:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_5:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = false
  assertion result.charge = $0.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_6:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_6:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = false
  assertion result.charge = $0.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_7:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_7:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals false
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = false
  assertion result.charge = $0.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_8:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_8:
  definition result.first_copy equals false
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals false
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $1,000.00
  assertion result.applicable = false
  assertion result.charge = $0.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_9:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_9:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $2,000.00
  assertion result.applicable = true
  assertion result.charge = $30.00

#[test]
declaration scope Test_ExtremaduraGeneralCharge_10:
  output result scope Extremadura_general_charge.ExtremaduraGeneralCharge

scope Test_ExtremaduraGeneralCharge_10:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.taxed_as_notarial equals true
  definition result.specific_rate_applies equals false
  definition result.taxable_base equals $0.00
  assertion result.applicable = true
  assertion result.charge = $0.00
```
