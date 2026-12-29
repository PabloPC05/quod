> Using Isd_cataluna_donation_relocation
> Using Fiscal_types

# W8-CT-31 · ISD 2026 · Cataluña · Donaciones · vivienda por violencia machista · Oracle

El cambio necesario acreditado admite colaterales de segundo grado. El menor a cargo también eleva el tope. Para el terreno se exige descendiente y primera vivienda. Se resta el mínimo familiar antes de contrastar los 36.000. El plazo de compra empieza con la primera entrega.

```catala

#[test]
declaration scope Test_W8CT31_gift_value_0_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_0_below_Oracle:
  definition result.gift_value equals -$0.01
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_gift_value_0_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_0_at_Oracle:
  definition result.gift_value equals $0.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_gift_value_0_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_0_above_Oracle:
  definition result.gift_value equals $0.01
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.01)
  assertion (result.relocation_reduction_exact = 0.0095)

#[test]
declaration scope Test_W8CT31_gift_value_100000_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_100000_below_Oracle:
  definition result.gift_value equals $99,999.99
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $94,999.99)
  assertion (result.relocation_reduction_exact = 94999.9905)

#[test]
declaration scope Test_W8CT31_gift_value_100000_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_100000_at_Oracle:
  definition result.gift_value equals $100,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $95,000.00)
  assertion (result.relocation_reduction_exact = 95000.0)

#[test]
declaration scope Test_W8CT31_gift_value_100000_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_100000_above_Oracle:
  definition result.gift_value equals $100,000.01
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $95,000.01)
  assertion (result.relocation_reduction_exact = 95000.0095)

#[test]
declaration scope Test_W8CT31_prior_relief_100000_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_relief_100000_below_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $99,999.99
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.01)
  assertion (result.relocation_reduction_exact = 0.01)

#[test]
declaration scope Test_W8CT31_prior_relief_100000_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_relief_100000_at_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $100,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_prior_relief_100000_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_relief_100000_above_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $100,000.01
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_cap_100000_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_cap_100000_Oracle:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $100,000.00)
  assertion (result.relocation_reduction_exact = 100000.0)

#[test]
declaration scope Test_W8CT31_prior_100000_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_100000_Oracle:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $10,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $90,000.00)
  assertion (result.relocation_reduction_exact = 90000.0)

#[test]
declaration scope Test_W8CT31_gift_value_200000_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_200000_below_Oracle:
  definition result.gift_value equals $199,999.99
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $189,999.99)
  assertion (result.relocation_reduction_exact = 189999.9905)

#[test]
declaration scope Test_W8CT31_gift_value_200000_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_200000_at_Oracle:
  definition result.gift_value equals $200,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $190,000.00)
  assertion (result.relocation_reduction_exact = 190000.0)

#[test]
declaration scope Test_W8CT31_gift_value_200000_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_gift_value_200000_above_Oracle:
  definition result.gift_value equals $200,000.01
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $190,000.01)
  assertion (result.relocation_reduction_exact = 190000.0095)

#[test]
declaration scope Test_W8CT31_prior_relief_200000_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_relief_200000_below_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $199,999.99
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.01)
  assertion (result.relocation_reduction_exact = 0.01)

#[test]
declaration scope Test_W8CT31_prior_relief_200000_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_relief_200000_at_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $200,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_prior_relief_200000_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_relief_200000_above_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $200,000.01
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_cap_200000_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_cap_200000_Oracle:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $200,000.00)
  assertion (result.relocation_reduction_exact = 200000.0)

#[test]
declaration scope Test_W8CT31_prior_200000_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_prior_200000_Oracle:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $10,000.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $190,000.00)
  assertion (result.relocation_reduction_exact = 190000.0)

#[test]
declaration scope Test_W8CT31_income_tax_bases_36000_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_income_tax_bases_36000_below_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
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
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_income_tax_bases_36000_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_income_tax_bases_36000_at_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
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
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_income_tax_bases_36000_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_income_tax_bases_36000_above_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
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
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_zero_income_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_zero_income_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_after_allowance_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_after_allowance_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.01
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_parking_spaces_zero_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_parking_spaces_zero_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 0
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_parking_spaces_below_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_parking_spaces_below_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 1
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_parking_spaces_at_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_parking_spaces_at_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_parking_spaces_above_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_parking_spaces_above_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 3
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_on_delivery_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_on_delivery_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-01-31|
  definition result.acquisition_date equals |2026-01-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2026-01-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_deed_day_before_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_deed_day_before_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-27|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_deed_day_after_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_deed_day_after_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-03-01|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_purchase_day_before_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_purchase_day_before_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-30|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-30|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_purchase_day_after_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_purchase_day_after_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-08-01|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_first_delivery_controls_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_first_delivery_controls_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $500.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-02-28|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-08-01|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-07-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_occupy_day_before_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_occupy_day_before_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_occupy_day_after_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_occupy_day_after_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_forced_move_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_forced_move_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.residence_three_years equals false
  definition result.forced_move equals true
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_in_kind_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_in_kind_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals false
  definition result.land_for_construction equals false
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-01-31|
  definition result.acquisition_date equals |2026-01-31|
  definition result.completion_date equals Absent
  definition result.occupation_date equals Present content |2027-01-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_construction_at_deadline_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_construction_at_deadline_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-31|
  definition result.occupation_date equals Present content |2030-01-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_construction_day_before_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_construction_day_before_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-30|
  definition result.occupation_date equals Present content |2030-01-30|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion (result.relocation_reduction = $950.00)
  assertion (result.relocation_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT31_construction_day_after_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_construction_day_after_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-02-01|
  definition result.occupation_date equals Present content |2030-01-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_late_after_completion_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_late_after_completion_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-31|
  definition result.occupation_date equals Present content |2030-02-01|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_purpose_in_deed_fails_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_purpose_in_deed_fails_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals false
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_residence_three_years_fails_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_residence_three_years_fails_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.residence_three_years equals false
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_minor_child_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_minor_child_Oracle:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals true
  definition result.first_home equals false
  assertion (result.relocation_reduction = $200,000.00)
  assertion (result.relocation_reduction_exact = 200000.0)

#[test]
declaration scope Test_W8CT31_single_enhancement_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_single_enhancement_Oracle:
  definition result.gift_value equals $300,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals true
  definition result.first_home equals false
  assertion (result.relocation_reduction = $200,000.00)
  assertion (result.relocation_reduction_exact = 200000.0)

#[test]
declaration scope Test_W8CT31_land_not_descendant_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_land_not_descendant_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-31|
  definition result.occupation_date equals Present content |2030-01-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals true
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_land_not_first_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_land_not_first_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
  definition result.purpose_in_deed equals true
  definition result.cash_gift equals true
  definition result.land_for_construction equals true
  definition result.first_gift_date equals |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.deed_date equals |2026-02-28|
  definition result.acquisition_date equals |2026-07-31|
  definition result.completion_date equals Present content |2029-01-31|
  definition result.occupation_date equals Present content |2030-01-31|
  definition result.parking_spaces equals 2
  definition result.residence_three_years equals true
  definition result.forced_move equals false
  definition result.eligible_relationship equals true
  definition result.descendant equals true
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_eligible_relationship_fails_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_eligible_relationship_fails_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.eligible_relationship equals false
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_victim_status_proven_fails_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_victim_status_proven_fails_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals false
  definition result.necessary_relocation equals true
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT31_necessary_relocation_fails_Oracle:
  result scope Isd_cataluna_donation_relocation.CataloniaIsdDonationRelocation

scope Test_W8CT31_necessary_relocation_fails_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.income_tax_bases equals $42,000.00
  definition result.personal_and_family_allowance equals $6,000.00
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
  definition result.descendant equals false
  definition result.victim_status_proven equals true
  definition result.necessary_relocation equals false
  definition result.dependent_minor equals false
  definition result.first_home equals false
  assertion (result.relocation_reduction = $0.00)
  assertion (result.relocation_reduction_exact = 0.0)
```
