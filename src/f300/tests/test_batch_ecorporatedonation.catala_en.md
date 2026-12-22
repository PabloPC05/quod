> Using Batch_ecorporatedonation

```catala
#[test]
declaration scope Test_BatchECorporateDonation_0:
  output result scope Batch_ecorporatedonation.BatchECorporateDonation
scope Test_BatchECorporateDonation_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchECorporateDonation_1:
  output result scope Batch_ecorporatedonation.BatchECorporateDonation
scope Test_BatchECorporateDonation_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchECorporateDonation_2:
  output result scope Batch_ecorporatedonation.BatchECorporateDonation
scope Test_BatchECorporateDonation_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.50
```

```catala
#[test]
declaration scope Test_BatchECorporateDonation_3:
  output result scope Batch_ecorporatedonation.BatchECorporateDonation
scope Test_BatchECorporateDonation_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $44.44
```

```catala
#[test]
declaration scope Test_BatchECorporateDonation_4:
  output result scope Batch_ecorporatedonation.BatchECorporateDonation
scope Test_BatchECorporateDonation_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
