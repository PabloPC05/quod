> Using Isd_cataluna_donation_home
> Using Fiscal_types

# W8-CT-28 · ISD 2026 · Cataluña · Donaciones · primera vivienda · Oracle

Primera vivienda de descendiente. Desde el 65 % de discapacidad se eleva el tope y se dispensa la edad máxima. Se resta el mínimo familiar antes de contrastar los 36.000. El plazo de compra empieza con la primera entrega.

```catala

#[test]
declaration scope Test_W8CT28_gift_value_0_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_0_below_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_gift_value_0_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_0_at_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_gift_value_0_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_0_above_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.01)
  assertion (result.first_home_reduction_exact = 0.0095)

#[test]
declaration scope Test_W8CT28_gift_value_60000_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_60000_below_Oracle:
  definition result.gift_value equals $59,999.99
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $56,999.99)
  assertion (result.first_home_reduction_exact = 56999.9905)

#[test]
declaration scope Test_W8CT28_gift_value_60000_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_60000_at_Oracle:
  definition result.gift_value equals $60,000.00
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $57,000.00)
  assertion (result.first_home_reduction_exact = 57000.0)

#[test]
declaration scope Test_W8CT28_gift_value_60000_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_60000_above_Oracle:
  definition result.gift_value equals $60,000.01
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $57,000.01)
  assertion (result.first_home_reduction_exact = 57000.0095)

#[test]
declaration scope Test_W8CT28_prior_relief_60000_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_relief_60000_below_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $59,999.99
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.01)
  assertion (result.first_home_reduction_exact = 0.01)

#[test]
declaration scope Test_W8CT28_prior_relief_60000_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_relief_60000_at_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $60,000.00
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_prior_relief_60000_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_relief_60000_above_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $60,000.01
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_cap_60000_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_cap_60000_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $60,000.00)
  assertion (result.first_home_reduction_exact = 60000.0)

#[test]
declaration scope Test_W8CT28_prior_60000_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_60000_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $50,000.00)
  assertion (result.first_home_reduction_exact = 50000.0)

#[test]
declaration scope Test_W8CT28_gift_value_120000_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_120000_below_Oracle:
  definition result.gift_value equals $119,999.99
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $113,999.99)
  assertion (result.first_home_reduction_exact = 113999.9905)

#[test]
declaration scope Test_W8CT28_gift_value_120000_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_120000_at_Oracle:
  definition result.gift_value equals $120,000.00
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $114,000.00)
  assertion (result.first_home_reduction_exact = 114000.0)

#[test]
declaration scope Test_W8CT28_gift_value_120000_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_gift_value_120000_above_Oracle:
  definition result.gift_value equals $120,000.01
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $114,000.01)
  assertion (result.first_home_reduction_exact = 114000.0095)

#[test]
declaration scope Test_W8CT28_prior_relief_120000_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_relief_120000_below_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $119,999.99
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.01)
  assertion (result.first_home_reduction_exact = 0.01)

#[test]
declaration scope Test_W8CT28_prior_relief_120000_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_relief_120000_at_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $120,000.00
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_prior_relief_120000_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_relief_120000_above_Oracle:
  definition result.gift_value equals $1,000.00
  definition result.prior_relief equals $120,000.01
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_cap_120000_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_cap_120000_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $120,000.00)
  assertion (result.first_home_reduction_exact = 120000.0)

#[test]
declaration scope Test_W8CT28_prior_120000_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_prior_120000_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $110,000.00)
  assertion (result.first_home_reduction_exact = 110000.0)

#[test]
declaration scope Test_W8CT28_income_tax_bases_36000_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_income_tax_bases_36000_below_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_income_tax_bases_36000_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_income_tax_bases_36000_at_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_income_tax_bases_36000_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_income_tax_bases_36000_above_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_zero_income_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_zero_income_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_after_allowance_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_after_allowance_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_parking_spaces_zero_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_parking_spaces_zero_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_parking_spaces_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_parking_spaces_below_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_parking_spaces_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_parking_spaces_at_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_parking_spaces_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_parking_spaces_above_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_on_delivery_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_on_delivery_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_deed_day_before_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_deed_day_before_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_deed_day_after_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_deed_day_after_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_purchase_day_before_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_purchase_day_before_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_purchase_day_after_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_purchase_day_after_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_first_delivery_controls_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_first_delivery_controls_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_occupy_day_before_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_occupy_day_before_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_occupy_day_after_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_occupy_day_after_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_forced_move_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_forced_move_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_in_kind_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_in_kind_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_construction_at_deadline_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_construction_at_deadline_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_construction_day_before_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_construction_day_before_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_construction_day_after_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_construction_day_after_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_late_after_completion_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_late_after_completion_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_purpose_in_deed_fails_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_purpose_in_deed_fails_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_residence_three_years_fails_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_residence_three_years_fails_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_completed_age_zero_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_completed_age_zero_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 0
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_completed_age_below_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_completed_age_below_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 35
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_completed_age_at_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_completed_age_at_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $950.00)
  assertion (result.first_home_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT28_completed_age_above_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_completed_age_above_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_age_waived_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_age_waived_Oracle:
  definition result.gift_value equals $150,000.00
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
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $120,000.00)
  assertion (result.first_home_reduction_exact = 120000.0)

#[test]
declaration scope Test_W8CT28_age_not_waived_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_age_not_waived_Oracle:
  definition result.gift_value equals $1,000.00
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
  definition result.descendant equals true
  definition result.completed_age equals 37
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_descendant_fails_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_descendant_fails_Oracle:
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
  definition result.descendant equals false
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_qualifying_full_ownership_fails_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_qualifying_full_ownership_fails_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals false
  definition result.first_home equals true
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT28_first_home_fails_Oracle:
  result scope Isd_cataluna_donation_home.CataloniaIsdDonationHome

scope Test_W8CT28_first_home_fails_Oracle:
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
  definition result.descendant equals true
  definition result.completed_age equals 36
  definition result.qualifying_full_ownership equals true
  definition result.first_home equals false
  assertion (result.first_home_reduction = $0.00)
  assertion (result.first_home_reduction_exact = 0.0)
```
