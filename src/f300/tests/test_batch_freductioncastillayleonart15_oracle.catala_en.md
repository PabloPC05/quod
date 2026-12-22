> Using Batch_freductioncastillayleonart15

```catala
#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_1:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_2:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_3:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $122.24

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_4:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $99.00

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_5:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.49

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_6:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.50

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_7:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.50

#[test]
declaration scope Oracle_BatchFReductionCastillaYLeonArt15_8:
  output result scope Batch_freductioncastillayleonart15.BatchFReductionCastillaYLeonArt15

scope Oracle_BatchFReductionCastillaYLeonArt15_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
