> Using Batch_cbeneficiaryidentification

```catala
#[test]
declaration scope Oracle_BatchCBeneficiaryIdentification_1:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification

scope Oracle_BatchCBeneficiaryIdentification_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCBeneficiaryIdentification_2:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification

scope Oracle_BatchCBeneficiaryIdentification_2:
  definition result.measure equals 0.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCBeneficiaryIdentification_3:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification

scope Oracle_BatchCBeneficiaryIdentification_3:
  definition result.measure equals 1.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCBeneficiaryIdentification_4:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification

scope Oracle_BatchCBeneficiaryIdentification_4:
  definition result.measure equals 1.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCBeneficiaryIdentification_5:
  output result scope Batch_cbeneficiaryidentification.BatchCBeneficiaryIdentification

scope Oracle_BatchCBeneficiaryIdentification_5:
  definition result.measure equals 1.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
