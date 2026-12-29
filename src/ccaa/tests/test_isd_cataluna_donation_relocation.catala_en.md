> Using Isd_cataluna_donation_relocation
> Using Fiscal_types

# W8-CT-31 — Pruebas del Coder

```catala
#[test]
declaration scope Ct31Value0Below:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Value0Below:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.00

#[test]
declaration scope Ct31Value0At:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Value0At:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.00

#[test]
declaration scope Ct31Value0Above:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Value0Above:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.01
  assertion result.relocation_reduction_exact = 0.0095

#[test]
declaration scope Ct31Prior100000Below:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Prior100000Below:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $99,999.99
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.01
  assertion result.relocation_reduction_exact = 0.01

#[test]
declaration scope Ct31Prior100000At:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Prior100000At:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $100,000.00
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31Prior100000Above:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Prior100000Above:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $100,000.01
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31Cap100000:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Cap100000:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $100,000.00
  assertion result.relocation_reduction_exact = 100000.0

#[test]
declaration scope Ct31Prior200000Below:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Prior200000Below:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $199,999.99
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.01
  assertion result.relocation_reduction_exact = 0.01

#[test]
declaration scope Ct31Prior200000At:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Prior200000At:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $200,000.00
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31Prior200000Above:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Prior200000Above:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $200,000.01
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31Cap200000:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Cap200000:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $200,000.00
  assertion result.relocation_reduction_exact = 200000.0

#[test]
declaration scope Ct31Limit36000Below:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Limit36000Below:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31Limit36000At:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Limit36000At:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31Limit36000Above:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Limit36000Above:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31Allowance:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Allowance:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31DeedDateBefore:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31DeedDateBefore:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31DeedDateAt:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31DeedDateAt:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31DeedDateAfter:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31DeedDateAfter:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31AcquisitionDateBefore:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31AcquisitionDateBefore:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31AcquisitionDateAt:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31AcquisitionDateAt:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31AcquisitionDateAfter:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31AcquisitionDateAfter:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31OccupationDateBefore:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31OccupationDateBefore:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31OccupationDateAt:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31OccupationDateAt:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31OccupationDateAfter:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31OccupationDateAfter:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31CompletionDateBefore:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31CompletionDateBefore:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31CompletionDateAt:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31CompletionDateAt:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31CompletionDateAfter:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31CompletionDateAfter:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31ParkingSpaces2Below:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31ParkingSpaces2Below:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31ParkingSpaces2At:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31ParkingSpaces2At:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31ParkingSpaces2Above:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31ParkingSpaces2Above:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31PendingConstruction:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31PendingConstruction:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31LateOccupation:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31LateOccupation:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31LeapYear:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31LeapYear:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31Successive:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Successive:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31NoPurpose:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31NoPurpose:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31DirectGift:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31DirectGift:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31EarlyMove:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31EarlyMove:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31ForcedMove:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31ForcedMove:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31Minor:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31Minor:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals true
  definition result.first_home equals true
  assertion result.relocation_reduction = $200,000.00
  assertion result.relocation_reduction_exact = 200000.0

#[test]
declaration scope Ct31OtherHome:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31OtherHome:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion result.relocation_reduction = $95.00
  assertion result.relocation_reduction_exact = 95.0

#[test]
declaration scope Ct31OtherLand:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31OtherLand:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31SecondLand:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31SecondLand:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31NoProof:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31NoProof:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals false
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31NoMove:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31NoMove:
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
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals false
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0

#[test]
declaration scope Ct31NoKinship:
  output result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Ct31NoKinship:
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
  definition result.eligible_relationship equals false
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion result.relocation_reduction = $0.00
  assertion result.relocation_reduction_exact = 0.0
```
