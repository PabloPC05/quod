> Using Batch_echarteredfleet

```catala
#[test]
declaration scope Test_BatchECharteredFleet_0:
  output result scope Batch_echarteredfleet.BatchECharteredFleet
scope Test_BatchECharteredFleet_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECharteredFleet_1:
  output result scope Batch_echarteredfleet.BatchECharteredFleet
scope Test_BatchECharteredFleet_1:
  definition result.measure equals 74.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECharteredFleet_2:
  output result scope Batch_echarteredfleet.BatchECharteredFleet
scope Test_BatchECharteredFleet_2:
  definition result.measure equals 75.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchECharteredFleet_3:
  output result scope Batch_echarteredfleet.BatchECharteredFleet
scope Test_BatchECharteredFleet_3:
  definition result.measure equals 75.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchECharteredFleet_4:
  output result scope Batch_echarteredfleet.BatchECharteredFleet
scope Test_BatchECharteredFleet_4:
  definition result.measure equals 75.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
