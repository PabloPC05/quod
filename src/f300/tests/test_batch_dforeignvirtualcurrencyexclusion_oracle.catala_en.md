> Using Batch_dforeignvirtualcurrencyexclusion

```catala
#[test]
declaration scope Oracle_BatchDForeignVirtualCurrencyExclusion_1:
  output result scope Batch_dforeignvirtualcurrencyexclusion.BatchDForeignVirtualCurrencyExclusion

scope Oracle_BatchDForeignVirtualCurrencyExclusion_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDForeignVirtualCurrencyExclusion_2:
  output result scope Batch_dforeignvirtualcurrencyexclusion.BatchDForeignVirtualCurrencyExclusion

scope Oracle_BatchDForeignVirtualCurrencyExclusion_2:
  definition result.measure equals $49999.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDForeignVirtualCurrencyExclusion_3:
  output result scope Batch_dforeignvirtualcurrencyexclusion.BatchDForeignVirtualCurrencyExclusion

scope Oracle_BatchDForeignVirtualCurrencyExclusion_3:
  definition result.measure equals $50000.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDForeignVirtualCurrencyExclusion_4:
  output result scope Batch_dforeignvirtualcurrencyexclusion.BatchDForeignVirtualCurrencyExclusion

scope Oracle_BatchDForeignVirtualCurrencyExclusion_4:
  definition result.measure equals $50000.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDForeignVirtualCurrencyExclusion_5:
  output result scope Batch_dforeignvirtualcurrencyexclusion.BatchDForeignVirtualCurrencyExclusion

scope Oracle_BatchDForeignVirtualCurrencyExclusion_5:
  definition result.measure equals $0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
