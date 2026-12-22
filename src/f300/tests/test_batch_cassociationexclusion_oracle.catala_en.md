> Using Batch_cassociationexclusion

```catala
#[test]
declaration scope Oracle_BatchCAssociationExclusion_1:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion

scope Oracle_BatchCAssociationExclusion_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCAssociationExclusion_2:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion

scope Oracle_BatchCAssociationExclusion_2:
  definition result.measure equals 0.49
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCAssociationExclusion_3:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion

scope Oracle_BatchCAssociationExclusion_3:
  definition result.measure equals 0.50
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCAssociationExclusion_4:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion

scope Oracle_BatchCAssociationExclusion_4:
  definition result.measure equals 0.51
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCAssociationExclusion_5:
  output result scope Batch_cassociationexclusion.BatchCAssociationExclusion

scope Oracle_BatchCAssociationExclusion_5:
  definition result.measure equals 0.51
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
