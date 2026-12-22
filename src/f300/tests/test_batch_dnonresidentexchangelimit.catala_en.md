> Using Batch_dnonresidentexchangelimit

```catala
#[test]
declaration scope Test_BatchDNonresidentExchangeLimit_0:
  output result scope Batch_dnonresidentexchangelimit.BatchDNonresidentExchangeLimit
scope Test_BatchDNonresidentExchangeLimit_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDNonresidentExchangeLimit_1:
  output result scope Batch_dnonresidentexchangelimit.BatchDNonresidentExchangeLimit
scope Test_BatchDNonresidentExchangeLimit_1:
  definition result.measure equals $2999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDNonresidentExchangeLimit_2:
  output result scope Batch_dnonresidentexchangelimit.BatchDNonresidentExchangeLimit
scope Test_BatchDNonresidentExchangeLimit_2:
  definition result.measure equals $3000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDNonresidentExchangeLimit_3:
  output result scope Batch_dnonresidentexchangelimit.BatchDNonresidentExchangeLimit
scope Test_BatchDNonresidentExchangeLimit_3:
  definition result.measure equals $3000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDNonresidentExchangeLimit_4:
  output result scope Batch_dnonresidentexchangelimit.BatchDNonresidentExchangeLimit
scope Test_BatchDNonresidentExchangeLimit_4:
  definition result.measure equals $3000.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
