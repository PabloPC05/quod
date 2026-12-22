> Using Batch_ddebtorpublicationthreshold

```catala
#[test]
declaration scope Test_BatchDDebtorPublicationThreshold_0:
  output result scope Batch_ddebtorpublicationthreshold.BatchDDebtorPublicationThreshold
scope Test_BatchDDebtorPublicationThreshold_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDDebtorPublicationThreshold_1:
  output result scope Batch_ddebtorpublicationthreshold.BatchDDebtorPublicationThreshold
scope Test_BatchDDebtorPublicationThreshold_1:
  definition result.measure equals $599999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDDebtorPublicationThreshold_2:
  output result scope Batch_ddebtorpublicationthreshold.BatchDDebtorPublicationThreshold
scope Test_BatchDDebtorPublicationThreshold_2:
  definition result.measure equals $600000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDDebtorPublicationThreshold_3:
  output result scope Batch_ddebtorpublicationthreshold.BatchDDebtorPublicationThreshold
scope Test_BatchDDebtorPublicationThreshold_3:
  definition result.measure equals $600000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDDebtorPublicationThreshold_4:
  output result scope Batch_ddebtorpublicationthreshold.BatchDDebtorPublicationThreshold
scope Test_BatchDDebtorPublicationThreshold_4:
  definition result.measure equals $600000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
