> Using Fifty_priorityfarm

```catala
#[test]
declaration scope OracleFiftyPriorityFarmCase1:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase1:
  definition result.taxable_base equals $12,345.67
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $493.83

#[test]
declaration scope OracleFiftyPriorityFarmCase2:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase2:
  definition result.taxable_base equals $12,345.67
  definition result.whole_priority_farm_transfer equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPriorityFarmCase3:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase3:
  definition result.taxable_base equals $0.00
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPriorityFarmCase4:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase4:
  definition result.taxable_base equals $0.01
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPriorityFarmCase5:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase5:
  definition result.taxable_base equals $0.11
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPriorityFarmCase6:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase6:
  definition result.taxable_base equals $0.12
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyPriorityFarmCase7:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase7:
  definition result.taxable_base equals $0.13
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyPriorityFarmCase8:
  result scope Fifty_priorityfarm.FiftyPriorityFarm

scope OracleFiftyPriorityFarmCase8:
  definition result.taxable_base equals $100.00
  definition result.whole_priority_farm_transfer equals true
  assertion result.tax_amount = $4.00

```
