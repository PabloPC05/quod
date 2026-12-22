> Using Batch_fchargecanariasart33bis

```catala
#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_1:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_2:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_3:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $1.23

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_4:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $1.00

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_5:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_6:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_7:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchFChargeCanariasArt33Bis_8:
  output result scope Batch_fchargecanariasart33bis.BatchFChargeCanariasArt33Bis

scope Oracle_BatchFChargeCanariasArt33Bis_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
