> Using Batch_enonresidentdonation

```catala
#[test]
declaration scope Test_BatchENonResidentDonation_0:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation
scope Test_BatchENonResidentDonation_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchENonResidentDonation_1:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation
scope Test_BatchENonResidentDonation_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchENonResidentDonation_2:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation
scope Test_BatchENonResidentDonation_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.19
```

```catala
#[test]
declaration scope Test_BatchENonResidentDonation_3:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation
scope Test_BatchENonResidentDonation_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $16.67
```

```catala
#[test]
declaration scope Test_BatchENonResidentDonation_4:
  output result scope Batch_enonresidentdonation.BatchENonResidentDonation
scope Test_BatchENonResidentDonation_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
