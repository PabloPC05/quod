> Using Batch_dmutualassistanceresponse

```catala
#[test]
declaration scope Oracle_BatchDMutualAssistanceResponse_1:
  output result scope Batch_dmutualassistanceresponse.BatchDMutualAssistanceResponse

scope Oracle_BatchDMutualAssistanceResponse_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDMutualAssistanceResponse_2:
  output result scope Batch_dmutualassistanceresponse.BatchDMutualAssistanceResponse

scope Oracle_BatchDMutualAssistanceResponse_2:
  definition result.measure equals 2
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDMutualAssistanceResponse_3:
  output result scope Batch_dmutualassistanceresponse.BatchDMutualAssistanceResponse

scope Oracle_BatchDMutualAssistanceResponse_3:
  definition result.measure equals 3
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDMutualAssistanceResponse_4:
  output result scope Batch_dmutualassistanceresponse.BatchDMutualAssistanceResponse

scope Oracle_BatchDMutualAssistanceResponse_4:
  definition result.measure equals 4
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDMutualAssistanceResponse_5:
  output result scope Batch_dmutualassistanceresponse.BatchDMutualAssistanceResponse

scope Oracle_BatchDMutualAssistanceResponse_5:
  definition result.measure equals 0
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
