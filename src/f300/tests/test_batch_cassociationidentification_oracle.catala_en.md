> Using Batch_cassociationidentification

```catala
#[test]
declaration scope Oracle_BatchCAssociationIdentification_1:
  output result scope Batch_cassociationidentification.BatchCAssociationIdentification

scope Oracle_BatchCAssociationIdentification_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCAssociationIdentification_2:
  output result scope Batch_cassociationidentification.BatchCAssociationIdentification

scope Oracle_BatchCAssociationIdentification_2:
  definition result.measure equals 0.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCAssociationIdentification_3:
  output result scope Batch_cassociationidentification.BatchCAssociationIdentification

scope Oracle_BatchCAssociationIdentification_3:
  definition result.measure equals 1.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCAssociationIdentification_4:
  output result scope Batch_cassociationidentification.BatchCAssociationIdentification

scope Oracle_BatchCAssociationIdentification_4:
  definition result.measure equals 1.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCAssociationIdentification_5:
  output result scope Batch_cassociationidentification.BatchCAssociationIdentification

scope Oracle_BatchCAssociationIdentification_5:
  definition result.measure equals 1.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
