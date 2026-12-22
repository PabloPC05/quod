> Using Batch_erealestateusufruct

```catala
#[test]
declaration scope Oracle_BatchERealEstateUsufruct_1:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_2:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_3:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $2.47

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_4:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $2.00

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_5:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_5:
  definition result.eligible_amount equals $0.24
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_6:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_6:
  definition result.eligible_amount equals $0.25
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_7:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_7:
  definition result.eligible_amount equals $0.26
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchERealEstateUsufruct_8:
  output result scope Batch_erealestateusufruct.BatchERealEstateUsufruct

scope Oracle_BatchERealEstateUsufruct_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
