> Using Batch_edonationfirstband

```catala
#[test]
declaration scope Test_BatchEDonationFirstBand_0:
  output result scope Batch_edonationfirstband.BatchEDonationFirstBand
scope Test_BatchEDonationFirstBand_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchEDonationFirstBand_1:
  output result scope Batch_edonationfirstband.BatchEDonationFirstBand
scope Test_BatchEDonationFirstBand_1:
  definition result.eligible_amount equals $249.99
  definition result.conditions_met equals true
  assertion result.amount = $249.99
```

```catala
#[test]
declaration scope Test_BatchEDonationFirstBand_2:
  output result scope Batch_edonationfirstband.BatchEDonationFirstBand
scope Test_BatchEDonationFirstBand_2:
  definition result.eligible_amount equals $250.00
  definition result.conditions_met equals true
  assertion result.amount = $250.00
```

```catala
#[test]
declaration scope Test_BatchEDonationFirstBand_3:
  output result scope Batch_edonationfirstband.BatchEDonationFirstBand
scope Test_BatchEDonationFirstBand_3:
  definition result.eligible_amount equals $250.01
  definition result.conditions_met equals true
  assertion result.amount = $250.00
```

```catala
#[test]
declaration scope Test_BatchEDonationFirstBand_4:
  output result scope Batch_edonationfirstband.BatchEDonationFirstBand
scope Test_BatchEDonationFirstBand_4:
  definition result.eligible_amount equals $250.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
