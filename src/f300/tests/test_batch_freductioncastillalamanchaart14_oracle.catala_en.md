> Using Batch_freductioncastillalamanchaart14

```catala
#[test]
declaration scope Oracle_BatchFReductionCastillaLaManchaArt14_1:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14

scope Oracle_BatchFReductionCastillaLaManchaArt14_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCastillaLaManchaArt14_2:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14

scope Oracle_BatchFReductionCastillaLaManchaArt14_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCastillaLaManchaArt14_3:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14

scope Oracle_BatchFReductionCastillaLaManchaArt14_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $4.94

#[test]
declaration scope Oracle_BatchFReductionCastillaLaManchaArt14_4:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14

scope Oracle_BatchFReductionCastillaLaManchaArt14_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $4.00

#[test]
declaration scope Oracle_BatchFReductionCastillaLaManchaArt14_5:
  output result scope Batch_freductioncastillalamanchaart14.BatchFReductionCastillaLaManchaArt14

scope Oracle_BatchFReductionCastillaLaManchaArt14_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
