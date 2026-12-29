> Using Isd_canarias_donation_startup

# W8-CA-12 · Oracle · Donaciones · inversión en negocio o participaciones

BOC-j-2009-90008, arts. 26 quáter. ADR 083, §§ 1, 2 y 7.

El 85 % de la base conjunta máxima son 85.000 €. Los límites de patrimonio y facturación son inclusivos. En participaciones se prueba el 50 % inclusivo, la dirección y la excepción de economía social. La conservación durante cinco años admite subrogación equivalente o fallecimiento.

## Compra de empresa o negocio profesional

```catala
#[test]
declaration scope Test_W8_CA_12_AmountZero_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_AmountZero_Oracle:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_AmountCent_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_AmountCent_Oracle:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.01

#[test]
declaration scope Test_W8_CA_12_AmountBelow_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_AmountBelow_Oracle:
  definition result.donation_amount equals $99,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $84,999.99

#[test]
declaration scope Test_W8_CA_12_AmountAt_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_AmountAt_Oracle:
  definition result.donation_amount equals $100,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85,000.00

#[test]
declaration scope Test_W8_CA_12_AmountAbove_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_AmountAbove_Oracle:
  definition result.donation_amount equals $100,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $85,000.00

# Se rectifica en −0,01 € la base consumida por otra entrega.
#[test]
declaration scope Test_W8_CA_12_CorrectedBalance_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_CorrectedBalance_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals ($100,000.00 + (-$0.01))
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.01

#[test]
declaration scope Test_W8_CA_12_SeveralAscendants_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_SeveralAscendants_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $95,000.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $4,250.00

#[test]
declaration scope Test_W8_CA_12_Exhausted_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Exhausted_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $100,000.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_WealthZero_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_WealthZero_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 33
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $0.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_WealthBelow_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_WealthBelow_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 33
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $299,999.99
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_WealthAt_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_WealthAt_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 33
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_WealthAbove_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_WealthAbove_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 33
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.01
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_BusinessZero_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_BusinessZero_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_BusinessBelow_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_BusinessBelow_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $2,999,999.99
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_BusinessAt_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_BusinessAt_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_BusinessAbove_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_BusinessAbove_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.01
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_PracticeZero_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_PracticeZero_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_PracticeBelow_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_PracticeBelow_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $999,999.99
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_PracticeAt_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_PracticeAt_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_PracticeAbove_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_PracticeAbove_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals true
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.01
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_StockZero_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_StockZero_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_StockBelow_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_StockBelow_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $2,999,999.99
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_StockAt_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_StockAt_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_StockAbove_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_StockAbove_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 32
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.01
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

# El activo se sustituyó por otro de valor equivalente y se conservó durante cinco años.
#[test]
declaration scope Test_W8_CA_12_FiveYearSubrogation_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_FiveYearSubrogation_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 28
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals true
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_UnderForty_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_UnderForty_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_Forty_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Forty_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 40
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_OverForty_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_OverForty_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 41
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $1,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_LastDay_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_LastDay_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_DayBefore_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_DayBefore_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-27|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_DayAfter_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_DayAfter_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-03-01|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_Creation_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Creation_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals true
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $0.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_Connected_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Connected_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals true
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_Unrelated_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Unrelated_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals false
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_Outside_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Outside_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals false
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_Passive_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Passive_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals false
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_Disposed_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Disposed_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.net_wealth equals $300,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals false
  definition result.related_party equals false
  definition result.turnover equals $3,000,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals false
  assertion result.startup_reduction = $0.00
```

## Compra de participaciones

```catala
#[test]
declaration scope Test_W8_CA_12_Minority_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Minority_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.4999
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_Half_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Half_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_Majority_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_Majority_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5001
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_NoManagement_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_NoManagement_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals false
  definition result.management_retained equals false
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_LeftManagement_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_LeftManagement_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals false
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8_CA_12_SocialEconomy_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_SocialEconomy_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals false
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals true
  definition result.acquired_share equals 0.1
  definition result.effective_management equals false
  definition result.management_retained equals false
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_12_RelatedStock_Oracle:
  output result scope Isd_canarias_donation_startup.IsdCanariasStartupGift
scope Test_W8_CA_12_RelatedStock_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 39
  definition result.deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.net_wealth equals $100,000.00
  definition result.local_domiciles equals true
  definition result.non_passive_entity equals true
  definition result.new_business equals false
  definition result.professional_practice equals false
  definition result.shares_acquired equals true
  definition result.related_party equals true
  definition result.turnover equals $1,500,000.00
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.effective_management equals true
  definition result.management_retained equals true
  definition result.assets_or_equivalent_retained equals true
  assertion result.startup_reduction = $0.00
```
