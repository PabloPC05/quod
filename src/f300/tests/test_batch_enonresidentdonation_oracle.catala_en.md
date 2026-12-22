> Using Batch_enonresidentdonation

```catala
#[test]
declaration scope Oracle_BatchENonResidentDonation_1:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchENonResidentDonation_2:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchENonResidentDonation_3:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $18.52

#[test]
declaration scope Oracle_BatchENonResidentDonation_4:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $15.00

#[test]
declaration scope Oracle_BatchENonResidentDonation_5:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchENonResidentDonation_6:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchENonResidentDonation_7:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchENonResidentDonation_8:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation

scope Oracle_BatchENonResidentDonation_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
