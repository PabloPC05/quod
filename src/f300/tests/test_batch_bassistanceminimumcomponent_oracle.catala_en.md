> Using Batch_bassistanceminimumcomponent

```catala
#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_1:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_2:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_3:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $55.56

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_4:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $45.00

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_5:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_6:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.05

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_7:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.05

#[test]
declaration scope Oracle_BatchBAssistanceMinimumComponent_8:
  output result scope Batch_bassistanceminimumcomponent.BatchBAssistanceMinimumComponent

scope Oracle_BatchBAssistanceMinimumComponent_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
