> Using Isd_aragon_share_assets

# W8-AR-07 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdShareAssets_ValueZero:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ValueZero:
  definition result.share_value equals $0.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_ValueBelow:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ValueBelow:
  definition result.share_value equals -$0.01
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_ValueAt:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ValueAt:
  definition result.share_value equals $0.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_ValueAbove:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ValueAbove:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.01

#[test]
declaration scope Test_AragonIsdShareAssets_EquityZero:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_EquityZero:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_EquityBelow:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_EquityBelow:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals -$0.01
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_EquityAt:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_EquityAt:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_EquityAbove:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_EquityAbove:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.01
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership5Zero:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership5Zero:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership5Below:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership5Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 4.99%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership5At:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership5At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership5Above:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership5Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5.01%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership10Zero:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership10Zero:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership10Below:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership10Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 9.99%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership10At:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership10At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 10%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership10Above:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership10Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 10.01%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership20Zero:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership20Zero:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership20Below:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership20Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 19.99%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership20At:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership20At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 20%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_Ownership20Above:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_Ownership20Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 20.01%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_DividendsZero:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_DividendsZero:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $30.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $50.00
  definition result.qualifying_dividend_share equals 0%
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $30.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 40.0

#[test]
declaration scope Test_AragonIsdShareAssets_DividendsBelow:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_DividendsBelow:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $30.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $50.00
  definition result.qualifying_dividend_share equals 89.99%
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $30.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 40.0

#[test]
declaration scope Test_AragonIsdShareAssets_DividendsAt:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_DividendsAt:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $30.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $50.00
  definition result.qualifying_dividend_share equals 90%
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $30.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 70.0

#[test]
declaration scope Test_AragonIsdShareAssets_DividendsAbove:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_DividendsAbove:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $30.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $50.00
  definition result.qualifying_dividend_share equals 90.01%
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $30.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 70.0

#[test]
declaration scope Test_AragonIsdShareAssets_PreviousPeriod:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_PreviousPeriod:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $22.50
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals false
  definition result.direction_test_previous equals true
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 12.5

#[test]
declaration scope Test_AragonIsdShareAssets_NoDirection:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_NoDirection:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals false
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_ContraryEvidence:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ContraryEvidence:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals false
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_DebtExceedsAssets:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_DebtExceedsAssets:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $101.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_LocalDegree0:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_LocalDegree0:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 10%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_LocalDegree3:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_LocalDegree3:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 10%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_LocalDegree4:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_LocalDegree4:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 10%
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 100.0

#[test]
declaration scope Test_AragonIsdShareAssets_LocalDegree5:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_LocalDegree5:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $100.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $0.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals true
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = false
  assertion result.qualifying_share_value = 0.0

#[test]
declaration scope Test_AragonIsdShareAssets_RetentionYears0:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_RetentionYears0:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $20.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 50.0

#[test]
declaration scope Test_AragonIsdShareAssets_RetentionYears4:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_RetentionYears4:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $20.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals false
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 50.0

#[test]
declaration scope Test_AragonIsdShareAssets_RetentionYears5:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_RetentionYears5:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $20.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 60.0

#[test]
declaration scope Test_AragonIsdShareAssets_RetentionYears6:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_RetentionYears6:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $20.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $10.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 60.0

#[test]
declaration scope Test_AragonIsdShareAssets_ProfitYear0:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ProfitYear0:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $10.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $25.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 60.0

#[test]
declaration scope Test_AragonIsdShareAssets_ProfitYear9:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ProfitYear9:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $10.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $25.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 60.0

#[test]
declaration scope Test_AragonIsdShareAssets_ProfitYear10:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ProfitYear10:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $10.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $25.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 60.0

#[test]
declaration scope Test_AragonIsdShareAssets_ProfitYear11:
  output result scope Isd_aragon_share_assets.AragonIsdShareAssets

scope Test_AragonIsdShareAssets_ProfitYear11:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.qualifying_financial_assets equals $10.00
  definition result.qualifying_dividend_share equals 0.0
  definition result.profits_retained equals true
  definition result.managed_in_aragon equals false
  definition result.individual_share equals 5%
  definition result.family_share equals 0.0
  definition result.direction_test_current equals true
  definition result.direction_test_previous equals false
  definition result.other_exemption_conditions equals true
  definition result.other_operating_profits equals $0.00
  definition result.undistributed_qualifying_dividends equals $0.00
  assertion result.exemption_met = true
  assertion result.qualifying_share_value = 50.0
```
