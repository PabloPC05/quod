> Using Batch_dforeignaccountexclusion

```catala
#[test]
declaration scope Oracle_BatchDForeignAccountExclusion_1:
  output result scope Batch_dforeignaccountexclusion.BatchDForeignAccountExclusion

scope Oracle_BatchDForeignAccountExclusion_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDForeignAccountExclusion_2:
  output result scope Batch_dforeignaccountexclusion.BatchDForeignAccountExclusion

scope Oracle_BatchDForeignAccountExclusion_2:
  definition result.measure equals $49999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDForeignAccountExclusion_3:
  output result scope Batch_dforeignaccountexclusion.BatchDForeignAccountExclusion

scope Oracle_BatchDForeignAccountExclusion_3:
  definition result.measure equals $50000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDForeignAccountExclusion_4:
  output result scope Batch_dforeignaccountexclusion.BatchDForeignAccountExclusion

scope Oracle_BatchDForeignAccountExclusion_4:
  definition result.measure equals $50000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDForeignAccountExclusion_5:
  output result scope Batch_dforeignaccountexclusion.BatchDForeignAccountExclusion

scope Oracle_BatchDForeignAccountExclusion_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
