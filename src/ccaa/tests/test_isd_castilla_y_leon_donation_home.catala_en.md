> Using Isd_castilla_y_leon_donation_home
> Using Fiscal_types

# W8-CL-07 · Pruebas del Coder · ISD 2026 · Castilla y León · Donaciones · primera vivienda

```catala
#[test]
declaration scope Test_W8CL07_Coder_Age0:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Age0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_Age35:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Age35:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_Age36:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Age36:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Age37:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Age37:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 37
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Purchase0:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Purchase0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-01-30|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Purchase1:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Purchase1:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-01-31|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_Purchase2:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Purchase2:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-27|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_Purchase3:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Purchase3:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_Purchase4:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Purchase4:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-01|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Cap180000_0:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap180000_0:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Cap180000_1:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap180000_1:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.01

#[test]
declaration scope Test_W8CL07_Coder_Cap180000_2:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap180000_2:
  definition result.donation_amount equals $179,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $178,199.99

#[test]
declaration scope Test_W8CL07_Coder_Cap180000_3:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap180000_3:
  definition result.donation_amount equals $180,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $178,200.00

#[test]
declaration scope Test_W8CL07_Coder_Cap180000_4:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap180000_4:
  definition result.donation_amount equals $180,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $178,200.00

#[test]
declaration scope Test_W8CL07_Coder_Consumed180000:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Consumed180000:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $179,999.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.99

#[test]
declaration scope Test_W8CL07_Coder_Exhausted180000:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Exhausted180000:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $180,001.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Cap250000_0:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap250000_0:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Cap250000_1:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap250000_1:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.01

#[test]
declaration scope Test_W8CL07_Coder_Cap250000_2:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap250000_2:
  definition result.donation_amount equals $249,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $247,499.99

#[test]
declaration scope Test_W8CL07_Coder_Cap250000_3:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap250000_3:
  definition result.donation_amount equals $250,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $247,500.00

#[test]
declaration scope Test_W8CL07_Coder_Cap250000_4:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Cap250000_4:
  definition result.donation_amount equals $250,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $247,500.00

#[test]
declaration scope Test_W8CL07_Coder_Consumed250000:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Consumed250000:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $249,999.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.99

#[test]
declaration scope Test_W8CL07_Coder_Exhausted250000:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Exhausted250000:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $250,001.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Severe:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Severe:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_Moderate:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Moderate:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals Between33And65
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Missing_from_ascendant_or_foster_parent:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Missing_from_ascendant_or_foster_parent:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals false
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Missing_full_destination_first_local_home:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Missing_full_destination_first_local_home:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals false
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_Missing_purchase_document_records_gift:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_Missing_purchase_document_records_gift:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals false
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_PreviousOwnership0:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_PreviousOwnership0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals 0% < 50%
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_PreviousOwnership1:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_PreviousOwnership1:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals 49.99% < 50%
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL07_Coder_PreviousOwnership2:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_PreviousOwnership2:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals 50% < 50%
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL07_Coder_PreviousOwnership3:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Test_W8CL07_Coder_PreviousOwnership3:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals 50.01% < 50%
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
  assertion result.first_home_donation_reduction = $0.00
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL07_Coder_NegativeGift:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Reject_W8CL07_Coder_NegativeGift:
  definition result.donation_amount equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|

declaration scope Reject_W8CL07_Coder_NegativeHistory:
  output result scope Isd_castilla_y_leon_donation_home.IsdCastillaYLeonHomeGift

scope Reject_W8CL07_Coder_NegativeHistory:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals -$0.01
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.full_destination_first_local_home equals true
  definition result.purchase_document_records_gift equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-02-28|
  definition result.filing_deadline equals |2026-02-28|
```
