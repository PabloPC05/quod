> Using Isd_cataluna_donation_base

# W8-CT-33 — Pruebas del Coder

```catala
#[test]
declaration scope Ct33Value0Below:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Value0Below:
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
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33Value0At:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Value0At:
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
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33Value0Above:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Value0Above:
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
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = $0.01
  assertion result.version_applicable = true

#[test]
declaration scope Ct33July13:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33July13:
  definition result.taxable_base equals $100.00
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
  definition result.accrual_date equals |2026-07-13|
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
  assertion result.version_applicable = false

#[test]
declaration scope Ct33July14:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33July14:
  definition result.taxable_base equals $100.00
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
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $100.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33July15:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33July15:
  definition result.taxable_base equals $100.00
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
  definition result.accrual_date equals |2026-07-15|
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $100.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33Singleton:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Singleton:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $90.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals [$50]
  definition result.split_ownership_increment equals $10.00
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
  assertion result.reduced_taxable_base = $80.00
  assertion result.theoretical_taxable_base = $140.00
  assertion result.state_difference = -$10.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33Accumulation:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Accumulation:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $90.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$10; $30]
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
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $140.00
  assertion result.state_difference = $10.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33Floor:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Floor:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $10.00
  definition result.retained_state_reductions equals 120.0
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
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$10.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33NoDoubleRounding:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33NoDoubleRounding:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.004
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.004
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $99.99
  assertion result.theoretical_taxable_base = $99.99
  assertion result.state_difference = -$0.01
  assertion result.version_applicable = true

#[test]
declaration scope Ct33HalfCent:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33HalfCent:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.005
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $0.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33AllCompatible:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33AllCompatible:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 1.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 2.0
  definition result.shares_reduction_exact equals 3.0
  definition result.employee_shares_reduction_exact equals 4.0
  definition result.investment_reduction_exact equals 5.0
  definition result.historical_heritage_reduction_exact equals 6.0
  definition result.forest_reduction_exact equals 7.0
  definition result.first_home_reduction_exact equals 8.0
  definition result.protected_assets_reduction_exact equals 9.0
  definition result.nonprofit_reduction_exact equals 10.0
  definition result.relocation_reduction_exact equals 11.0
  definition result.farm_reduction_exact equals 0.0
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $34.00
  assertion result.theoretical_taxable_base = $34.00
  assertion result.state_difference = $34.00
  assertion result.version_applicable = true

#[test]
declaration scope Ct33Farm:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Ct33Farm:
  definition result.taxable_base equals $100.00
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
  definition result.farm_reduction_exact equals 20.0
  definition result.accrual_date equals |2026-07-31|
  assertion result.reduced_taxable_base = $80.00
  assertion result.theoretical_taxable_base = $80.00
  assertion result.state_difference = $80.00
  assertion result.version_applicable = true
```

Los dos casos siguientes se ejecutan por separado y deben fallar por aserción.

```catala
declaration scope Reject_Ct33FarmAndBusiness:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Reject_Ct33FarmAndBusiness:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 10.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 20.0
  definition result.accrual_date equals |2026-07-31|
```

```catala
declaration scope Reject_Ct33FarmAndShares:
  output result scope Isd_cataluna_donation_base.CataloniaIsdDonationBase

scope Reject_Ct33FarmAndShares:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 10.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.investment_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  definition result.nonprofit_reduction_exact equals 0.0
  definition result.relocation_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 20.0
  definition result.accrual_date equals |2026-07-31|
```
