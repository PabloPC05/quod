> Using Batch_cdebtconversionminimum

```catala
#[test]
declaration scope Oracle_BatchCDebtConversionMinimum_1:
  output result scope Batch_cdebtconversionminimum.BatchCDebtConversionMinimum

scope Oracle_BatchCDebtConversionMinimum_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCDebtConversionMinimum_2:
  output result scope Batch_cdebtconversionminimum.BatchCDebtConversionMinimum

scope Oracle_BatchCDebtConversionMinimum_2:
  definition result.measure equals 24.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCDebtConversionMinimum_3:
  output result scope Batch_cdebtconversionminimum.BatchCDebtConversionMinimum

scope Oracle_BatchCDebtConversionMinimum_3:
  definition result.measure equals 25.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDebtConversionMinimum_4:
  output result scope Batch_cdebtconversionminimum.BatchCDebtConversionMinimum

scope Oracle_BatchCDebtConversionMinimum_4:
  definition result.measure equals 25.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCDebtConversionMinimum_5:
  output result scope Batch_cdebtconversionminimum.BatchCDebtConversionMinimum

scope Oracle_BatchCDebtConversionMinimum_5:
  definition result.measure equals 25.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
