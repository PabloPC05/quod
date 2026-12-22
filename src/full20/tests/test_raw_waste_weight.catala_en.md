> Using Raw_waste_weight

```catala
#[test]
declaration scope Check_RawWasteWeight_0:
  output result scope Raw_waste_weight.RawWasteWeight
scope Check_RawWasteWeight_0:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 0.00000000
  assertion result.suspended = true
  assertion result.nominal_base = 0.00000000
  assertion result.effective_base = 0.00000000

#[test]
declaration scope Check_RawWasteWeight_1:
  output result scope Raw_waste_weight.RawWasteWeight
scope Check_RawWasteWeight_1:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 1.00000000
  assertion result.suspended = true
  assertion result.nominal_base = 0.00100000
  assertion result.effective_base = 0.00000000

#[test]
declaration scope Check_RawWasteWeight_2:
  output result scope Raw_waste_weight.RawWasteWeight
scope Check_RawWasteWeight_2:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 1000.00000000
  assertion result.suspended = true
  assertion result.nominal_base = 1.00000000
  assertion result.effective_base = 0.00000000

```
