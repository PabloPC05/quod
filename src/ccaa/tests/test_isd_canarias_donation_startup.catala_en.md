> Using Isd_canarias_donation_startup

# W8-CA-12 · Coder · ADR 083 · ISD 2026 · Canarias · Donaciones · inversión en negocio o participaciones

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA12_Negative.
declaration scope Reject_CA12_Negative:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Reject_CA12_Negative:
  definition result.donation_amount equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true

#[test]
declaration scope Test_CA12_Zero:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Zero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Cent:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Cent:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.01

#[test]
declaration scope Test_CA12_Age0:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Age0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 0
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_Age39:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Age39:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_Age40:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Age40:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 40
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Age41:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Age41:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 41
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_CapZero:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_CapZero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_CapBelow:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_CapBelow:
  definition result.donation_amount equals $99,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $84,999.99

#[test]
declaration scope Test_CA12_CapAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_CapAt:
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85,000.00

#[test]
declaration scope Test_CA12_CapAbove:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_CapAbove:
  definition result.donation_amount equals $100,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85,000.00

#[test]
declaration scope Test_CA12_Balance:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Balance:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $99,950.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $42.50

#[test]
declaration scope Test_CA12_Exhausted:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Exhausted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $100,001.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_WealthZero:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_WealthZero:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $0.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_WealthBelow:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_WealthBelow:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $299,999.99
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_WealthAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_WealthAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_WealthAbove:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_WealthAbove:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.01
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_PracticeZero:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_PracticeZero:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_PracticeBelow:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_PracticeBelow:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $999,999.99
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_PracticeAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_PracticeAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_PracticeAbove:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_PracticeAbove:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.01
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_BusinessZero:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_BusinessZero:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_BusinessBelow:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_BusinessBelow:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $2,999,999.99
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_BusinessAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_BusinessAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_BusinessAbove:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_BusinessAbove:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.01
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_SharesZero:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_SharesZero:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_SharesBelow:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_SharesBelow:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $2,999,999.99
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_SharesAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_SharesAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_SharesAbove:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_SharesAbove:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.01
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Participation0:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Participation0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Participation1:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Participation1:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 49.99%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Participation2:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Participation2:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_Participation3:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Participation3:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50.01%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_InvestmentPrior:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_InvestmentPrior:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-03-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_InvestmentSame:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_InvestmentSame:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-03-31|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_InvestmentBefore:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_InvestmentBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-29|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_InvestmentAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_InvestmentAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_InvestmentAfter:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_InvestmentAfter:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-10-01|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Creation:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Creation:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals true
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals true
  definition result.turnover equals $5,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_SocialEconomy:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_SocialEconomy:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $5,000,000.00
  definition result.social_economy_exception equals true
  definition result.acquired_share equals 10%
  definition result.effective_management equals false
  definition result.management_retained equals false
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_Related:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Related:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals true
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_RelatedSocial:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_RelatedSocial:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals true
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals true
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Missing_from_ascendant:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Missing_from_ascendant:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals false
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Missing_local_domiciles:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Missing_local_domiciles:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals false
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Missing_non_passive_entity:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Missing_non_passive_entity:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals false
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Missing_effective_management:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Missing_effective_management:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals false
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Missing_management_retained:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Missing_management_retained:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals false
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_Missing_assets_or_equivalent_retained:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_Missing_assets_or_equivalent_retained:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals false
  assertion result.startup_reduction = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA12_ConflictingInvestment.
declaration scope Reject_CA12_ConflictingInvestment:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Reject_CA12_ConflictingInvestment:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals true
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA12_RetentionBefore:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_RetentionBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-06-30|
  definition result.investment_date equals |2026-07-01|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals
    |2031-06-29| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_CA12_RetentionAt:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_RetentionAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-06-30|
  definition result.investment_date equals |2026-07-01|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals
    |2031-06-30| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.startup_reduction = $85.00

#[test]
declaration scope Test_CA12_RetentionAfter:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift

scope Test_CA12_RetentionAfter:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-06-30|
  definition result.investment_date equals |2026-07-01|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 50%
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals
    |2031-07-01| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.startup_reduction = $85.00
```
