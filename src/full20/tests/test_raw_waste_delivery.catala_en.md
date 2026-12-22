> Using Raw_waste_delivery

```catala
#[test]
declaration scope Check_RawWasteDelivery_0:
  output result scope Raw_waste_delivery.RawWasteDelivery
scope Check_RawWasteDelivery_0:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.delivery_second equals 0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.accrued = false

#[test]
declaration scope Check_RawWasteDelivery_1:
  output result scope Raw_waste_delivery.RawWasteDelivery
scope Check_RawWasteDelivery_1:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-01|
  definition result.delivery_second equals 0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false

```
