> Using Batch_fchargecanariasart31

```catala
#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_1:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_2:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_3:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $8.03

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_4:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $6.50

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_5:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_5:
  definition result.eligible_amount equals $0.99
  definition result.conditions_met equals true
  assertion result.amount = $0.06

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_6:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_6:
  definition result.eligible_amount equals $1.00
  definition result.conditions_met equals true
  assertion result.amount = $0.07

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_7:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_7:
  definition result.eligible_amount equals $1.01
  definition result.conditions_met equals true
  assertion result.amount = $0.07

#[test]
declaration scope Oracle_BatchFChargeCanariasArt31_8:
  output result scope Batch_fchargecanariasart31.BatchFChargeCanariasArt31

scope Oracle_BatchFChargeCanariasArt31_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
