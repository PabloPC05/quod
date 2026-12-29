> Using Isd_castilla_y_leon_donation_home
> Using Fiscal_types

# W8-CL-07 · ISD 2026 · Castilla y León · Donaciones · primera vivienda

Se resta la base consumida del límite de 180.000 € o 250.000 € antes de aplicar el 99 %. El expediente acredita la primera vivienda, sin plena propiedad previa del 50 % o más, y la banda de discapacidad al formalizar.

```catala
#[test]
declaration scope Test_W8CL07_HomeZero_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeZero_Oracle:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeCent_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeCent_Oracle:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL07_HomeAge35_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeAge35_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeAge36_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeAge36_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeAge37_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeAge37_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 37
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeDisability66_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeDisability66_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 37
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeDisability64_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeDisability64_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeDisability65_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeDisability65_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeAgeAndDisability_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeAgeAndDisability_Oracle:
  definition result.donation_amount equals $250,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $247,500.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeOtherDonor_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeOtherDonor_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals false
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeHalfOwnedBefore_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeHalfOwnedBefore_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals false
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeGiftOmitted_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeGiftOmitted_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals false
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeBeforeGift_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeBeforeGift_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-03-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeGiftDay_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeGiftDay_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeBeforeDeadline_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeBeforeDeadline_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-29|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL07_HomeLate_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_HomeLate_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-05-01|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_StandardBelow_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_StandardBelow_Oracle:
  definition result.donation_amount equals $179,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $178,199.99
```

```catala
#[test]
declaration scope Test_W8CL07_StandardAt_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_StandardAt_Oracle:
  definition result.donation_amount equals $180,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $178,200.00
```

```catala
#[test]
declaration scope Test_W8CL07_StandardAbove_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_StandardAbove_Oracle:
  definition result.donation_amount equals $180,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $178,200.00
```

```catala
#[test]
declaration scope Test_W8CL07_StandardLastCent_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_StandardLastCent_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $179,999.99
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL07_StandardExhausted_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_StandardExhausted_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $180,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_StandardPartial_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_StandardPartial_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $179,950.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $49.50
```

```catala
#[test]
declaration scope Test_W8CL07_SevereBelow_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_SevereBelow_Oracle:
  definition result.donation_amount equals $249,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $247,499.99
```

```catala
#[test]
declaration scope Test_W8CL07_SevereAt_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_SevereAt_Oracle:
  definition result.donation_amount equals $250,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $247,500.00
```

```catala
#[test]
declaration scope Test_W8CL07_SevereAbove_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_SevereAbove_Oracle:
  definition result.donation_amount equals $250,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $247,500.00
```

```catala
#[test]
declaration scope Test_W8CL07_SevereLastCent_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_SevereLastCent_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $249,999.99
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL07_SevereExhausted_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_SevereExhausted_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $250,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL07_SeverePartial_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_SeverePartial_Oracle:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $249,950.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $49.50
```

```catala
#[test]
declaration scope Test_W8CL07_OneEuro_Oracle:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift
scope Test_W8CL07_OneEuro_Oracle:
  definition result.donation_amount equals $1.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-03-31|
  definition result.home_acquisition_date equals |2026-04-30|
  definition result.filing_deadline equals |2026-04-30|
  assertion result.first_home_donation_reduction = $0.99
  assertion result.first_home_donation_reduction - $1.00 = -$0.01
```
