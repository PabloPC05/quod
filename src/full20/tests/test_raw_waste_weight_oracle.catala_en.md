> Using Raw_waste_weight

```catala

#[test]
declaration scope Oracle_RawWasteWeight_1:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_1:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 0.0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_2:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_2:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 14999.99
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 14999.99
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_3:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_3:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-30|
  definition result.weight equals 15000.0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 15000.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_4:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_4:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.weight equals 15000.01
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 15000.01
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_5:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_5:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 0.0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_6:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_6:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 14999.99
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_7:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_7:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-30|
  definition result.weight equals 15000.0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_8:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_8:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.weight equals 15000.01
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_9:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_9:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 0.0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_10:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_10:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 14999.99
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_11:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_11:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-30|
  definition result.weight equals 15000.0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_12:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_12:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.weight equals 15000.01
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_13:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_13:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 0.0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_14:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_14:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 14999.99
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_15:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_15:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-12-30|
  definition result.weight equals 15000.0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope Oracle_RawWasteWeight_16:
  output result scope Raw_waste_weight.RawWasteWeight

scope Oracle_RawWasteWeight_16:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-12-31|
  definition result.weight equals 15000.01
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0
```
