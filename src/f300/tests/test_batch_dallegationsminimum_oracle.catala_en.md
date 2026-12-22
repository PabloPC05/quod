> Using Batch_dallegationsminimum

```catala
#[test]
declaration scope Oracle_BatchDAllegationsMinimum_1:
  output result scope Batch_dallegationsminimum.BatchDAllegationsMinimum

scope Oracle_BatchDAllegationsMinimum_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDAllegationsMinimum_2:
  output result scope Batch_dallegationsminimum.BatchDAllegationsMinimum

scope Oracle_BatchDAllegationsMinimum_2:
  definition result.measure equals 9
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDAllegationsMinimum_3:
  output result scope Batch_dallegationsminimum.BatchDAllegationsMinimum

scope Oracle_BatchDAllegationsMinimum_3:
  definition result.measure equals 10
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDAllegationsMinimum_4:
  output result scope Batch_dallegationsminimum.BatchDAllegationsMinimum

scope Oracle_BatchDAllegationsMinimum_4:
  definition result.measure equals 11
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDAllegationsMinimum_5:
  output result scope Batch_dallegationsminimum.BatchDAllegationsMinimum

scope Oracle_BatchDAllegationsMinimum_5:
  definition result.measure equals 10
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
