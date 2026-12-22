> Using Batch_elocalservicesrelief

```catala
#[test]
declaration scope Oracle_BatchELocalServicesRelief_1:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchELocalServicesRelief_2:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchELocalServicesRelief_3:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $122.24

#[test]
declaration scope Oracle_BatchELocalServicesRelief_4:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $99.00

#[test]
declaration scope Oracle_BatchELocalServicesRelief_5:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.49

#[test]
declaration scope Oracle_BatchELocalServicesRelief_6:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.50

#[test]
declaration scope Oracle_BatchELocalServicesRelief_7:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.50

#[test]
declaration scope Oracle_BatchELocalServicesRelief_8:
  output result scope Batch_elocalservicesrelief.BatchELocalServicesRelief

scope Oracle_BatchELocalServicesRelief_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
