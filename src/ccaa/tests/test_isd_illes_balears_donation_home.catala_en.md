> Using Isd_illes_balears_donation_home
> Using Fiscal_types

# W8-IB-23 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB23_ValueZero:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_ValueZero:
  definition result.descendant equals true
  definition result.real_home_value equals $0.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_ValueBelow:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_ValueBelow:
  definition result.descendant equals true
  definition result.real_home_value equals -$0.01
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_ValueAt:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_ValueAt:
  definition result.descendant equals true
  definition result.real_home_value equals $0.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_ValueAbove:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_ValueAbove:
  definition result.descendant equals true
  definition result.real_home_value equals $0.01
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.01
  assertion result.home_reduction_exact = 0.01
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_RealZero:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_RealZero:
  definition result.descendant equals true
  definition result.real_home_value equals $0.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_DeclaredZero:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_DeclaredZero:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_RealBelow:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_RealBelow:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.19
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $270,151.19
  assertion result.home_reduction_exact = 270151.19
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_DeclaredBelow:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_DeclaredBelow:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.19
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_RealAt:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_RealAt:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $270,151.20
  assertion result.home_reduction_exact = 270151.2
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_DeclaredAt:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_DeclaredAt:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.20
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_RealAbove:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_RealAbove:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.21
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_DeclaredAbove:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_DeclaredAbove:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.21
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashBeforeDeed:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashBeforeDeed:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2026-08-30|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashOnDeed:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashOnDeed:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2026-08-31|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $100,000.00
  assertion result.home_reduction_exact = 100000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashBefore:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashBefore:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-27|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $100,000.00
  assertion result.home_reduction_exact = 100000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashAt:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashAt:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $100,000.00
  assertion result.home_reduction_exact = 100000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashLate:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashLate:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-03-01|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashNoPurpose:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashNoPurpose:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashMultipleAscendants:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashMultipleAscendants:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $200,000.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $70,151.20
  assertion result.home_reduction_exact = 70151.2
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashExhausted:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashExhausted:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $270,151.20
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashOverValue:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashOverValue:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.21
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashNotFirstFamily:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashNotFirstFamily:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $100,000.00
  assertion result.home_reduction_exact = 100000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_CashNoResidence:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_CashNoResidence:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals false
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Unrelated:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Unrelated:
  definition result.descendant equals false
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_NotFirst:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_NotFirst:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_NotMain:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_NotMain:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals false
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Split:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Split:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_NoOption:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_NoOption:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Below33:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Below33:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals true
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Mental33:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Mental33:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.mental_disability equals true
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_PhysicalBelow65:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_PhysicalBelow65:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Physical65:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Physical65:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Family:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Family:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_FamilyNeedsOwnership:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_FamilyNeedsOwnership:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB23_Protected:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_Protected:
  definition result.descendant equals false
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals true
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $99.00
  assertion result.protected_assets_reduction_exact = 99.0

#[test]
declaration scope Test_W8IB23_ProtectedCent:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_W8IB23_ProtectedCent:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.01
  definition result.protected_option equals true
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.01
  assertion result.protected_assets_reduction_exact = 0.0099

declaration scope Reject_W8IB23_PropertyProtected:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Reject_W8IB23_PropertyProtected:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals true
  definition result.property_option equals true

declaration scope Reject_W8IB23_PropertyCash:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Reject_W8IB23_PropertyCash:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $210,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $100,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.00
  definition result.protected_option equals false
  definition result.property_option equals true
```
