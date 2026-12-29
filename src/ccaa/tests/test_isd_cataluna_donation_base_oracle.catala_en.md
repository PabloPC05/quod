> Using Isd_cataluna_donation_base

# W8-CT-33 · ISD 2026 · Cataluña · Donaciones · base liquidable y acumulación · Oracle

Desde el 14 de julio se agregan solo los conceptos compatibles y el remanente estatal una sola vez. La lista contiene solo bases anteriores dentro de los tres años. La diferencia se firma contra la alternativa estatal (ADR 084 §1).

```catala

#[test]
declaration scope Test_W8CT33_before_repeal_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_before_repeal_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-13|
  assertion (result.version_applicable = false)

#[test]
declaration scope Test_W8CT33_empty_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_empty_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $1,000.00)
  assertion (result.theoretical_taxable_base = $1,000.00)
  assertion (result.state_difference = $0.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_singleton_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_singleton_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-15|
  assertion (result.reduced_taxable_base = $1,000.00)
  assertion (result.theoretical_taxable_base = $1,250.00)
  assertion (result.state_difference = $0.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_accumulated_and_split_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_accumulated_and_split_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$250.00; $300.00]
  definition result.split_ownership_increment equals $50.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-31|
  assertion (result.reduced_taxable_base = $1,000.00)
  assertion (result.theoretical_taxable_base = $1,600.00)
  assertion (result.state_difference = $0.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_negative_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $0.00)
  assertion (result.state_difference = $0.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_zero_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $0.00)
  assertion (result.state_difference = $0.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_cent_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $0.01)
  assertion (result.theoretical_taxable_base = $0.01)
  assertion (result.state_difference = $0.01)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_floor_with_history_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_floor_with_history_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$100.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 1200.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $100.00)
  assertion (result.state_difference = -$1,000.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_positive_difference_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_positive_difference_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $850.00
  definition result.retained_state_reductions equals 100.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $900.00)
  assertion (result.theoretical_taxable_base = $900.00)
  assertion (result.state_difference = $50.00)
  assertion (result.version_applicable = true)

# Dos porciones de negocio (1 y 11) se agregan en el mismo concepto (ADR 084 §1.3).
# El total autonómico es 66 sin aplicar la reducción agraria.
#[test]
declaration scope Test_W8CT33_all_concepts_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_all_concepts_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $966.00
  definition result.retained_state_reductions equals 34.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 1.0 + 11.0
  definition result.shares_reduction_exact equals 2.0
  definition result.employee_shares_reduction_exact equals 3.0
  definition result.investment_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.forest_reduction_exact equals 6.0
  definition result.first_home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  definition result.nonprofit_reduction_exact equals 9.0
  definition result.relocation_reduction_exact equals 10.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $900.00)
  assertion (result.theoretical_taxable_base = $1,150.00)
  assertion (result.state_difference = -$66.00)
  assertion (result.version_applicable = true)

# Art. 632-28.4. Las dos elecciones sobre el mismo expediente se liquidan por separado.
# Negocio y participaciones familiares más los conceptos 3 a 10 suman 55.
#[test]
declaration scope Test_W8CT33_business_and_shares_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_business_and_shares_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $966.00
  definition result.retained_state_reductions equals 34.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 1.0
  definition result.shares_reduction_exact equals 2.0
  definition result.employee_shares_reduction_exact equals 3.0
  definition result.investment_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.forest_reduction_exact equals 6.0
  definition result.first_home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  definition result.nonprofit_reduction_exact equals 9.0
  definition result.relocation_reduction_exact equals 10.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $911.00)
  assertion (result.theoretical_taxable_base = $1,161.00)
  assertion (result.state_difference = -$55.00)
  assertion (result.version_applicable = true)

# La reducción agraria y los conceptos 3 a 10 suman 63.
#[test]
declaration scope Test_W8CT33_farm_election_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_farm_election_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $966.00
  definition result.retained_state_reductions equals 34.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 3.0
  definition result.investment_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.forest_reduction_exact equals 6.0
  definition result.first_home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  definition result.nonprofit_reduction_exact equals 9.0
  definition result.relocation_reduction_exact equals 10.0
  definition result.farm_reduction_exact equals 11.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $903.00)
  assertion (result.theoretical_taxable_base = $1,153.00)
  assertion (result.state_difference = -$63.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_subcent_total_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_subcent_total_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0045
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0045
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $999.99)
  assertion (result.theoretical_taxable_base = $999.99)
  assertion (result.state_difference = -$0.01)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_family_business_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_family_business_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 25.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_shares_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_shares_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 25.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_employee_shares_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_employee_shares_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 25.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_investment_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_investment_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 25.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_historical_heritage_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_historical_heritage_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 25.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_forest_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_forest_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 25.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_first_home_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_first_home_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 25.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_protected_assets_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_protected_assets_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 25.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_nonprofit_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_nonprofit_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 25.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_relocation_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_relocation_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 25.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)

#[test]
declaration scope Test_W8CT33_farm_reduction_exact_Oracle:
  result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Test_W8CT33_farm_reduction_exact_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $1,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 25.0
  definition result.accrual_date equals |2026-07-14|
  assertion (result.reduced_taxable_base = $975.00)
  assertion (result.theoretical_taxable_base = $975.00)
  assertion (result.state_difference = -$25.00)
  assertion (result.version_applicable = true)
```

## Incompatibilidades del artículo 632-28.4 · ADR 084 §1.3 y §5

Ejecutar cada supuesto con `clerk run -s Reject_…` sobre este fichero. Debe fallar
la aserción de incompatibilidad del módulo. El primer supuesto conserva la entrada
original del cruce. Los otros dos aíslan las incompatibilidades con los artículos
632-2 y 632-5.

```catala
declaration scope Reject_W8CT33_all_concepts_Oracle:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Reject_W8CT33_all_concepts_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $966.00
  definition result.retained_state_reductions equals 34.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 1.0
  definition result.shares_reduction_exact equals 2.0
  definition result.employee_shares_reduction_exact equals 3.0
  definition result.investment_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.forest_reduction_exact equals 6.0
  definition result.first_home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  definition result.nonprofit_reduction_exact equals 9.0
  definition result.relocation_reduction_exact equals 10.0
  definition result.farm_reduction_exact equals 11.0
  definition result.accrual_date equals |2026-07-14|

declaration scope Reject_W8CT33_farm_business_Oracle:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Reject_W8CT33_farm_business_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $966.00
  definition result.retained_state_reductions equals 34.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 1.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 3.0
  definition result.investment_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.forest_reduction_exact equals 6.0
  definition result.first_home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  definition result.nonprofit_reduction_exact equals 9.0
  definition result.relocation_reduction_exact equals 10.0
  definition result.farm_reduction_exact equals 11.0
  definition result.accrual_date equals |2026-07-14|

declaration scope Reject_W8CT33_farm_shares_Oracle:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Reject_W8CT33_farm_shares_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $966.00
  definition result.retained_state_reductions equals 34.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 2.0
  definition result.employee_shares_reduction_exact equals 3.0
  definition result.investment_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.forest_reduction_exact equals 6.0
  definition result.first_home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  definition result.nonprofit_reduction_exact equals 9.0
  definition result.relocation_reduction_exact equals 10.0
  definition result.farm_reduction_exact equals 11.0
  definition result.accrual_date equals |2026-07-14|
```
