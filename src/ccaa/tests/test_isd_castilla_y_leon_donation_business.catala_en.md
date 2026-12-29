> Using Isd_castilla_y_leon_donation_business

# W8-CL-08 · Pruebas del Coder · ISD 2026 · Castilla y León · Donaciones · empresa y mejora por plantilla

```catala
#[test]
declaration scope Test_W8CL08_Coder_Investment0:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Investment0:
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

#[test]
declaration scope Test_W8CL08_Coder_Investment1:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Investment1:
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

#[test]
declaration scope Test_W8CL08_Coder_Investment2:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Investment2:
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

#[test]
declaration scope Test_W8CL08_Coder_Investment3:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Investment3:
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

#[test]
declaration scope Test_W8CL08_Coder_Investment4:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Investment4:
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

#[test]
declaration scope Test_W8CL08_Coder_Investment5:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Investment5:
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

#[test]
declaration scope Test_W8CL08_Coder_InKind:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_InKind:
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

#[test]
declaration scope Test_W8CL08_Coder_Missing_qualifying_donor:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Missing_qualifying_donor:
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

#[test]
declaration scope Test_W8CL08_Coder_Missing_non_passive_business:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Missing_non_passive_business:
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

#[test]
declaration scope Test_W8CL08_Coder_Missing_local_domiciles:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Missing_local_domiciles:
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

#[test]
declaration scope Test_W8CL08_Coder_Missing_retention_met:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Missing_retention_met:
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

#[test]
declaration scope Test_W8CL08_Coder_Missing_donation_formalized_in_public_deed:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Missing_donation_formalized_in_public_deed:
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

#[test]
declaration scope Test_W8CL08_Coder_Missing_exclusive_purpose_in_deed:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_Missing_exclusive_purpose_in_deed:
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

#[test]
declaration scope Test_W8CL08_Coder_Improvement:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_Improvement:
  definition result.share_value equals $100.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_StaffLost:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_StaffLost:
  definition result.share_value equals $100.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals false
  assertion result.improved_reduction_applies = false
  assertion result.improved_share_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_Ineligible:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_Ineligible:
  definition result.share_value equals $100.00
  definition result.state_eligible equals false
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = false
  assertion result.improved_share_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_NoValue:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_NoValue:
  definition result.share_value equals $0.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_Cent:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_Cent:
  definition result.share_value equals $0.01
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals true
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $0.01

#[test]
declaration scope Test_W8CL08_Coder_BusinessYears0:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_BusinessYears0:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals |2026-03-31| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_BusinessYears1:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_BusinessYears1:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals |2031-03-30| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_BusinessYears2:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_BusinessYears2:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals |2031-03-31| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_BusinessYears3:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_BusinessYears3:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals true
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals |2031-04-01| >= (Date.add_round_down of |2026-03-31|, 5 year)
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_StaffYears0:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_StaffYears0:
  definition result.share_value equals $100.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals |2026-03-31| >= (Date.add_round_down of |2026-03-31|, 3 year)
  assertion result.improved_reduction_applies = false
  assertion result.improved_share_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_StaffYears1:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_StaffYears1:
  definition result.share_value equals $100.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals |2029-03-30| >= (Date.add_round_down of |2026-03-31|, 3 year)
  assertion result.improved_reduction_applies = false
  assertion result.improved_share_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_StaffYears2:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_StaffYears2:
  definition result.share_value equals $100.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals |2029-03-31| >= (Date.add_round_down of |2026-03-31|, 3 year)
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_StaffYears3:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Test_W8CL08_Coder_StaffYears3:
  definition result.share_value equals $100.00
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals |2029-04-01| >= (Date.add_round_down of |2026-03-31|, 3 year)
  assertion result.improved_reduction_applies = true
  assertion result.improved_share_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_DonorDegree0:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_DonorDegree0:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals 0 >= 2 and 0 <= 3
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $0.00

#[test]
declaration scope Test_W8CL08_Coder_DonorDegree1:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_DonorDegree1:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals 2 >= 2 and 2 <= 3
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_DonorDegree2:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_DonorDegree2:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals 3 >= 2 and 3 <= 3
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $99.00

#[test]
declaration scope Test_W8CL08_Coder_DonorDegree3:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonBusinessGift

scope Test_W8CL08_Coder_DonorDegree3:
  definition result.donated_business_acquisition_value equals $100.00
  definition result.qualifying_donor equals 4 >= 2 and 4 <= 3
  definition result.local_domiciles equals true
  definition result.non_passive_business equals true
  definition result.retention_met equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.cash_gift equals false
  definition result.exclusive_purpose_in_deed equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals Absent
  assertion result.business_donation_reduction = $0.00
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL08_Coder_NegativeValue:
  output result scope Isd_castilla_y_leon_donation_business.IsdCastillaYLeonShareGift

scope Reject_W8CL08_Coder_NegativeValue:
  definition result.share_value equals -$0.01
  definition result.state_eligible equals true
  definition result.staff_retained_three_years equals true
```
