> Using Batch_ddeferralguaranteesupplement

```catala
#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_1:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_2:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_3:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $30.87

#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_4:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $25.00

#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_5:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_6:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_6:
  definition result.eligible_amount equals $0.03
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchDDeferralGuaranteeSupplement_7:
  output result scope Batch_ddeferralguaranteesupplement.BatchDDeferralGuaranteeSupplement

scope Oracle_BatchDDeferralGuaranteeSupplement_7:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
