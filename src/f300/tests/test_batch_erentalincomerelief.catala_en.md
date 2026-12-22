> Using Batch_erentalincomerelief

```catala
#[test]
declaration scope Test_BatchERentalIncomeRelief_0:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief
scope Test_BatchERentalIncomeRelief_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchERentalIncomeRelief_1:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief
scope Test_BatchERentalIncomeRelief_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchERentalIncomeRelief_2:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief
scope Test_BatchERentalIncomeRelief_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.50
```

```catala
#[test]
declaration scope Test_BatchERentalIncomeRelief_3:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief
scope Test_BatchERentalIncomeRelief_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $44.44
```

```catala
#[test]
declaration scope Test_BatchERentalIncomeRelief_4:
  output result scope Batch_erentalincomerelief.BatchERentalIncomeRelief
scope Test_BatchERentalIncomeRelief_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
