> Using Raw_waste_weight

```catala

#[test]
declaration scope RecheckWeight1:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight1:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2025-12-31|
  definition result.weight equals 347.09
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight2:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight2:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.weight equals 347.09
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 0.34709
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight3:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight3:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.weight equals 12034.05
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 12.03405
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight4:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight4:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2027-01-01|
  definition result.weight equals 12034.05
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight5:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight5:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-07-14|
  definition result.weight equals 0.0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight6:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight6:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-07-14|
  definition result.weight equals 0.01
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 0.00001
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight7:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight7:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-07-14|
  definition result.weight equals 999.99
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 0.99999
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight8:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight8:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-07-14|
  definition result.weight equals 1000.0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 1.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight9:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight9:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-07-14|
  definition result.weight equals 1000.01
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 1.00001
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight10:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight10:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-11-03|
  definition result.weight equals 14999999.99
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 14999.99999
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight11:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight11:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-11-03|
  definition result.weight equals 15000000.0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 15000.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight12:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight12:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-11-03|
  definition result.weight equals 15000000.01
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.nominal_base = 15000.00001
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight13:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight13:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight14:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight14:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight15:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight15:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight16:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight16:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight17:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight17:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight18:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight18:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0

#[test]
declaration scope RecheckWeight19:
  output result scope Raw_waste_weight.RawWasteWeight

scope RecheckWeight19:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals false
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-02|
  definition result.weight equals 578.4
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.nominal_base = 0.0
  assertion result.effective_base = 0.0
```
