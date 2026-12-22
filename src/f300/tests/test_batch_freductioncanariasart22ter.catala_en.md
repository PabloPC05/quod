> Using Batch_freductioncanariasart22ter

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt22Ter_0:
  output result scope Batch_freductioncanariasart22ter.BatchFReductionCanariasArt22Ter
scope Test_BatchFReductionCanariasArt22Ter_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt22Ter_1:
  output result scope Batch_freductioncanariasart22ter.BatchFReductionCanariasArt22Ter
scope Test_BatchFReductionCanariasArt22Ter_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt22Ter_2:
  output result scope Batch_freductioncanariasart22ter.BatchFReductionCanariasArt22Ter
scope Test_BatchFReductionCanariasArt22Ter_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $1.24
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt22Ter_3:
  output result scope Batch_freductioncanariasart22ter.BatchFReductionCanariasArt22Ter
scope Test_BatchFReductionCanariasArt22Ter_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $110.00
```

```catala
#[test]
declaration scope Test_BatchFReductionCanariasArt22Ter_4:
  output result scope Batch_freductioncanariasart22ter.BatchFReductionCanariasArt22Ter
scope Test_BatchFReductionCanariasArt22Ter_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
