> Using Batch_cdelegatedconversionlimit

```catala
#[test]
declaration scope Oracle_BatchCDelegatedConversionLimit_1:
  output result scope Batch_cdelegatedconversionlimit.BatchCDelegatedConversionLimit

scope Oracle_BatchCDelegatedConversionLimit_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDelegatedConversionLimit_2:
  output result scope Batch_cdelegatedconversionlimit.BatchCDelegatedConversionLimit

scope Oracle_BatchCDelegatedConversionLimit_2:
  definition result.measure equals 19.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDelegatedConversionLimit_3:
  output result scope Batch_cdelegatedconversionlimit.BatchCDelegatedConversionLimit

scope Oracle_BatchCDelegatedConversionLimit_3:
  definition result.measure equals 20.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDelegatedConversionLimit_4:
  output result scope Batch_cdelegatedconversionlimit.BatchCDelegatedConversionLimit

scope Oracle_BatchCDelegatedConversionLimit_4:
  definition result.measure equals 20.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCDelegatedConversionLimit_5:
  output result scope Batch_cdelegatedconversionlimit.BatchCDelegatedConversionLimit

scope Oracle_BatchCDelegatedConversionLimit_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
