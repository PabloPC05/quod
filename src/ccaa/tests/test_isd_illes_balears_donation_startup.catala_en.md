> Using Isd_illes_balears_donation_startup

# W8-IB-19 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB19_Zero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_Zero:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_Below:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_Below:
  definition result.investment_value equals -$0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_Above:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_Above:
  definition result.investment_value equals $0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.005

#[test]
declaration scope Test_W8IB19_OrdinaryZero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_OrdinaryZero:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_OrdinaryBelow:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_OrdinaryBelow:
  definition result.investment_value equals $199,999.99
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 99999.995

#[test]
declaration scope Test_W8IB19_OrdinaryAt:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_OrdinaryAt:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0

#[test]
declaration scope Test_W8IB19_OrdinaryAbove:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_OrdinaryAbove:
  definition result.investment_value equals $200,000.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0

#[test]
declaration scope Test_W8IB19_CultureZero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_CultureZero:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_CultureBelow:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_CultureBelow:
  definition result.investment_value equals $299,999.99
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $209,999.99
  assertion result.startup_reduction_exact = 209999.993

#[test]
declaration scope Test_W8IB19_CultureAt:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_CultureAt:
  definition result.investment_value equals $300,000.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $210,000.00
  assertion result.startup_reduction_exact = 210000.0

#[test]
declaration scope Test_W8IB19_CultureAbove:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_CultureAbove:
  definition result.investment_value equals $300,000.01
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $210,000.00
  assertion result.startup_reduction_exact = 210000.0

#[test]
declaration scope Test_W8IB19_TurnoverZero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_TurnoverZero:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_TurnoverBelow:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_TurnoverBelow:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $1,999,999.99
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_TurnoverAt:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_TurnoverAt:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_TurnoverAbove:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_TurnoverAbove:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.01
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_WealthZero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_WealthZero:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_WealthBelow:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_WealthBelow:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_WealthAt:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_WealthAt:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $400,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_WealthAbove:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_WealthAbove:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $400,000.01
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_Sports:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_Sports:
  definition result.investment_value equals $350,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $210,000.00
  assertion result.startup_reduction_exact = 210000.0

#[test]
declaration scope Test_W8IB19_IndividualBusiness:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_IndividualBusiness:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_StakeZero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_StakeZero:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_StakeBelow:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_StakeBelow:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.4999
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_StakeAt:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_StakeAt:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_StakeAbove:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_StakeAbove:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_EmployeesZero:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_EmployeesZero:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 0
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_EmployeesAt:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_EmployeesAt:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_EmployeesAbove:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_EmployeesAbove:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 2
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_DeadlineEarly:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_DeadlineEarly:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-08-30|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_DeadlineSameDay:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_DeadlineSameDay:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-08-31|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_DeadlineBefore:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_DeadlineBefore:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-28|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_DeadlineEnd:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_DeadlineEnd:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0

#[test]
declaration scope Test_W8IB19_DeadlineLate:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_DeadlineLate:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-03-01|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_Inactive:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_Inactive:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals false
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_Related:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_Related:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_FourYearsFailed:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_FourYearsFailed:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals false
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_FourthDegree:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_FourthDegree:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals false
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_NoPurpose:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_NoPurpose:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB19_SportsLate:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_W8IB19_SportsLate:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-03-01|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```
