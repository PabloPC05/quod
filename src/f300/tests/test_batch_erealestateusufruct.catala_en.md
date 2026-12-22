> Using Batch_erealestateusufruct

```catala
#[test]
declaration scope Test_BatchERealEstateUsufruct_0:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct
scope Test_BatchERealEstateUsufruct_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchERealEstateUsufruct_1:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct
scope Test_BatchERealEstateUsufruct_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchERealEstateUsufruct_2:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct
scope Test_BatchERealEstateUsufruct_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.03
```

```catala
#[test]
declaration scope Test_BatchERealEstateUsufruct_3:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct
scope Test_BatchERealEstateUsufruct_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $2.22
```

```catala
#[test]
declaration scope Test_BatchERealEstateUsufruct_4:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct
scope Test_BatchERealEstateUsufruct_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
