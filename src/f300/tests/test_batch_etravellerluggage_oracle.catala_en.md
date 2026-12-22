> Using Batch_etravellerluggage

```catala
#[test]
declaration scope Oracle_BatchETravellerLuggage_1:
  output result scope Batch_etravellerluggage.BatchETravellerLuggage

scope Oracle_BatchETravellerLuggage_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchETravellerLuggage_2:
  output result scope Batch_etravellerluggage.BatchETravellerLuggage

scope Oracle_BatchETravellerLuggage_2:
  definition result.measure equals $299.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchETravellerLuggage_3:
  output result scope Batch_etravellerluggage.BatchETravellerLuggage

scope Oracle_BatchETravellerLuggage_3:
  definition result.measure equals $300.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchETravellerLuggage_4:
  output result scope Batch_etravellerluggage.BatchETravellerLuggage

scope Oracle_BatchETravellerLuggage_4:
  definition result.measure equals $300.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchETravellerLuggage_5:
  output result scope Batch_etravellerluggage.BatchETravellerLuggage

scope Oracle_BatchETravellerLuggage_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
