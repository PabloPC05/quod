> Using Isd_castilla_y_leon_donation_business

# W8-CL-08 · ISD 2026 · Castilla y León · Donaciones · empresa y mejora por plantilla

El plazo de seis meses rige para el dinero y se ajusta al último día del mes de destino. El expediente acredita parentesco y permanencia, y la mejora al 99 % sustituye el 95 % sobre el valor original si se conserva la plantilla tres años.

```catala
#[test]
declaration scope Test_W8CL08_GiftZero_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftZero_Oracle:
  definition result.donated_business_acquisition_value equals $0.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftCent_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftCent_Oracle:
  definition result.donated_business_acquisition_value equals $0.01
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8CL08_GiftBusiness_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftBusiness_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftFourthDegree_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftFourthDegree_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals false
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftOutside_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftOutside_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals false
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftPassive_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftPassive_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals false
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftSoldEarly_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftSoldEarly_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftNoDeed_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftNoDeed_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftMixedPurpose_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftMixedPurpose_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftBeforeDeed_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftBeforeDeed_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2026-08-30|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftSameDay_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftSameDay_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2026-08-31|
  assertion result.business_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftBeforeDeadline_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftBeforeDeadline_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-27|
  assertion result.business_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftDeadline_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftDeadline_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-02-28|
  assertion result.business_donation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftAfterDeadline_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftAfterDeadline_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Present content |2027-03-01|
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_GiftNotInvested_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift
scope Test_W8CL08_GiftNotInvested_Oracle:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals true
  definition result.exclusive_purpose_in_deed equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_Improved_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift
scope Test_W8CL08_Improved_Oracle:
  definition result.share_value equals $1.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $0.99
  assertion result.improved_share_reduction - $1.00 = -$0.01
```

```catala
#[test]
declaration scope Test_W8CL08_OriginalValue_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift
scope Test_W8CL08_OriginalValue_Oracle:
  definition result.share_value equals $10,000.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8CL08_StaffLoss_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift
scope Test_W8CL08_StaffLoss_Oracle:
  definition result.share_value equals $10,000.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals false
  assertion result.improved_reduction_applies = false
  assertion result.improved_share_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8CL08_StateIneligible_Oracle:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift
scope Test_W8CL08_StateIneligible_Oracle:
  definition result.share_value equals $10,000.00
  definition result.state_eligible equals false
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = false
  assertion result.improved_share_reduction = $0.00
```
