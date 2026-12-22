> Using Batch_clistedagendarequest

```catala
#[test]
declaration scope Test_BatchCListedAgendaRequest_0:
  output result scope Batch_clistedagendarequest.BatchCListedAgendaRequest
scope Test_BatchCListedAgendaRequest_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCListedAgendaRequest_1:
  output result scope Batch_clistedagendarequest.BatchCListedAgendaRequest
scope Test_BatchCListedAgendaRequest_1:
  definition result.measure equals 2.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCListedAgendaRequest_2:
  output result scope Batch_clistedagendarequest.BatchCListedAgendaRequest
scope Test_BatchCListedAgendaRequest_2:
  definition result.measure equals 3.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCListedAgendaRequest_3:
  output result scope Batch_clistedagendarequest.BatchCListedAgendaRequest
scope Test_BatchCListedAgendaRequest_3:
  definition result.measure equals 3.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCListedAgendaRequest_4:
  output result scope Batch_clistedagendarequest.BatchCListedAgendaRequest
scope Test_BatchCListedAgendaRequest_4:
  definition result.measure equals 3.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
