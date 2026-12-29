> Using Isd_cataluna_donation_home
> Using Fiscal_types

# W8-CT-28 — Pruebas del Coder

```catala
#[test]
declaration scope Ct28Value0Below:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Value0Below:
  definition result.gift_value equals -$0.01
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.00

#[test]
declaration scope Ct28Value0At:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Value0At:
  definition result.gift_value equals $0.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.00

#[test]
declaration scope Ct28Value0Above:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Value0Above:
  definition result.gift_value equals $0.01
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.01
  assertion result.first_home_reduction_exact = 0.0095

#[test]
declaration scope Ct28Prior60000Below:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Prior60000Below:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $59,999.99
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.01
  assertion result.first_home_reduction_exact = 0.01

#[test]
declaration scope Ct28Prior60000At:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Prior60000At:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $60,000.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28Prior60000Above:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Prior60000Above:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $60,000.01
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28Cap60000:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Cap60000:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $60,000.00
  assertion result.first_home_reduction_exact = 60000.0

#[test]
declaration scope Ct28Prior120000Below:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Prior120000Below:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $119,999.99
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.01
  assertion result.first_home_reduction_exact = 0.01

#[test]
declaration scope Ct28Prior120000At:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Prior120000At:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $120,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28Prior120000Above:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Prior120000Above:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $120,000.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28Cap120000:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Cap120000:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $120,000.00
  assertion result.first_home_reduction_exact = 120000.0

#[test]
declaration scope Ct28Limit36000Below:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Limit36000Below:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $35,999.99
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28Limit36000At:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Limit36000At:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $36,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28Limit36000Above:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Limit36000Above:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $36,000.01
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28Allowance:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Allowance:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $41,550.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28DeedDateBefore:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28DeedDateBefore:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-27|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28DeedDateAt:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28DeedDateAt:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28DeedDateAfter:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28DeedDateAfter:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-03-01|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28AcquisitionDateBefore:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28AcquisitionDateBefore:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-30|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28AcquisitionDateAt:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28AcquisitionDateAt:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28AcquisitionDateAfter:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28AcquisitionDateAfter:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-08-01|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28OccupationDateBefore:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28OccupationDateBefore:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-30|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28OccupationDateAt:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28OccupationDateAt:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28OccupationDateAfter:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28OccupationDateAfter:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-08-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28CompletionDateBefore:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28CompletionDateBefore:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-30|
  definition result.occupation_date equals Present content |2029-03-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28CompletionDateAt:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28CompletionDateAt:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-31|
  definition result.occupation_date equals Present content |2029-03-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28CompletionDateAfter:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28CompletionDateAfter:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-02-01|
  definition result.occupation_date equals Present content |2029-03-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28ParkingSpaces2Below:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28ParkingSpaces2Below:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 1
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28ParkingSpaces2At:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28ParkingSpaces2At:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28ParkingSpaces2Above:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28ParkingSpaces2Above:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 3
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28PendingConstruction:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28PendingConstruction:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Absent
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28LateOccupation:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28LateOccupation:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2028-02-29|
  definition result.occupation_date equals Present content |2029-03-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28LeapYear:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28LeapYear:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2028-02-29|
  definition result.occupation_date equals Present content |2029-02-28|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28Successive:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Successive:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-30|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28NoPurpose:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28NoPurpose:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals false
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28DirectGift:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28DirectGift:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals false
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-07-31|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28EarlyMove:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28EarlyMove:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals false
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28ForcedMove:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28ForcedMove:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals false
  definition result.forced_move equals true
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28CompletedAge36Below:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28CompletedAge36Below:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28CompletedAge36At:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28CompletedAge36At:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28CompletedAge36Above:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28CompletedAge36Above:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28Severe:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Severe:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $95.00
  assertion result.first_home_reduction_exact = 95.0

#[test]
declaration scope Ct28Moderate:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28Moderate:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28NoFullOwnership:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28NoFullOwnership:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals false
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28SecondHome:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28SecondHome:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals false
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Ct28NoDescendant:
  output result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Ct28NoDescendant:
  definition result.gift_value equals $100.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.income_tax_bases equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-09-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.descendant equals false
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```
