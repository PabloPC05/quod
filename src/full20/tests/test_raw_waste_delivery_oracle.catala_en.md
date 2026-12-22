> Using Raw_waste_delivery

```catala

#[test]
declaration scope Oracle_RawWasteDelivery_1:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_1:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.delivery_second equals 0
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-01|
  assertion result.accrual_second = 0

#[test]
declaration scope Oracle_RawWasteDelivery_2:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_2:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.delivery_second equals 1
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-02|
  assertion result.accrual_second = 1

#[test]
declaration scope Oracle_RawWasteDelivery_3:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_3:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-30|
  definition result.delivery_second equals 86398
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-30|
  assertion result.accrual_second = 86398

#[test]
declaration scope Oracle_RawWasteDelivery_4:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_4:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.delivery_second equals 86399
  assertion result.suspended = true
  assertion result.taxable_event = true
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-31|
  assertion result.accrual_second = 86399

#[test]
declaration scope Oracle_RawWasteDelivery_5:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_5:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.delivery_second equals 0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-01|
  assertion result.accrual_second = 0

#[test]
declaration scope Oracle_RawWasteDelivery_6:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_6:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.delivery_second equals 1
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-02|
  assertion result.accrual_second = 1

#[test]
declaration scope Oracle_RawWasteDelivery_7:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_7:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-30|
  definition result.delivery_second equals 86398
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-30|
  assertion result.accrual_second = 86398

#[test]
declaration scope Oracle_RawWasteDelivery_8:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_8:
  definition result.landfill_in_region equals false
  definition result.for_disposal equals true
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.delivery_second equals 86399
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-31|
  assertion result.accrual_second = 86399

#[test]
declaration scope Oracle_RawWasteDelivery_9:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_9:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-01|
  definition result.delivery_second equals 0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-01|
  assertion result.accrual_second = 0

#[test]
declaration scope Oracle_RawWasteDelivery_10:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_10:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-01-02|
  definition result.delivery_second equals 1
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-02|
  assertion result.accrual_second = 1

#[test]
declaration scope Oracle_RawWasteDelivery_11:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_11:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-30|
  definition result.delivery_second equals 86398
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-30|
  assertion result.accrual_second = 86398

#[test]
declaration scope Oracle_RawWasteDelivery_12:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_12:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals false
  definition result.delivered equals true
  definition result.delivery_date equals |2026-12-31|
  definition result.delivery_second equals 86399
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-31|
  assertion result.accrual_second = 86399

#[test]
declaration scope Oracle_RawWasteDelivery_13:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_13:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-01|
  definition result.delivery_second equals 0
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-01|
  assertion result.accrual_second = 0

#[test]
declaration scope Oracle_RawWasteDelivery_14:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_14:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-01-02|
  definition result.delivery_second equals 1
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-01-02|
  assertion result.accrual_second = 1

#[test]
declaration scope Oracle_RawWasteDelivery_15:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_15:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-12-30|
  definition result.delivery_second equals 86398
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-30|
  assertion result.accrual_second = 86398

#[test]
declaration scope Oracle_RawWasteDelivery_16:
  output result scope Raw_waste_delivery.RawWasteDelivery

scope Oracle_RawWasteDelivery_16:
  definition result.landfill_in_region equals true
  definition result.for_disposal equals true
  definition result.delivered equals false
  definition result.delivery_date equals |2026-12-31|
  definition result.delivery_second equals 86399
  assertion result.suspended = true
  assertion result.taxable_event = false
  assertion result.accrued = false
  assertion result.accrual_date = |2026-12-31|
  assertion result.accrual_second = 86399
```
