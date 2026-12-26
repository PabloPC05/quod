> Using Navarre_collective_investment_and_image_rights

## `NavarreCollectiveInvestmentTaxation` — artículo 52

```catala
#[test]
declaration scope Test_W2NA23_Navarre_Collective_Investment_Gain:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation

scope Test_W2NA23_Navarre_Collective_Investment_Gain:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $15,000.00
  definition result.acquisition_value equals $10,000.00
  definition result.reinvestment_in_eligible_institution equals false
  definition result.number_of_shareholders equals 500
  definition result.prior_ownership_percentage equals 4%
  definition result.net_asset_value_at_year_end equals $10,000.00
  assertion result.collective_investment_gain = $5,000.00
  assertion result.imputed_income_in_general_base = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Collective_Investment_Deferral_Over_500:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation

scope Test_W2NA23_Navarre_Collective_Investment_Deferral_Over_500:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals true
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $15,000.00
  definition result.acquisition_value equals $10,000.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 501
  definition result.prior_ownership_percentage equals 5%
  definition result.net_asset_value_at_year_end equals $10,000.00
  assertion result.collective_investment_gain = $0.00
  assertion result.imputed_income_in_general_base = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Collective_Investment_Over_Five_Percent:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation

scope Test_W2NA23_Navarre_Collective_Investment_Over_Five_Percent:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $15,000.00
  definition result.acquisition_value equals $10,000.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 501
  definition result.prior_ownership_percentage equals 5.01%
  definition result.net_asset_value_at_year_end equals $10,000.00
  assertion result.collective_investment_gain = $5,000.00
  assertion result.imputed_income_in_general_base = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Collective_Investment_Zero_Shareholders:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation

scope Test_W2NA23_Navarre_Collective_Investment_Zero_Shareholders:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $1,000.00
  definition result.acquisition_value equals $500.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 0
  definition result.prior_ownership_percentage equals 0%
  definition result.net_asset_value_at_year_end equals $500.00
  assertion result.collective_investment_gain = $500.00
  assertion result.imputed_income_in_general_base = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Collective_Investment_Negative_Gain:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation

scope Test_W2NA23_Navarre_Collective_Investment_Negative_Gain:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $1,000.00
  definition result.acquisition_value equals $1,500.00
  definition result.reinvestment_in_eligible_institution equals false
  definition result.number_of_shareholders equals 10
  definition result.prior_ownership_percentage equals 1%
  definition result.net_asset_value_at_year_end equals $1,500.00
  assertion result.collective_investment_gain = -$500.00
  assertion result.imputed_income_in_general_base = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Tax_Haven_Fifteen_Percent_Presumption:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation

scope Test_W2NA23_Navarre_Tax_Haven_Fifteen_Percent_Presumption:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals false
  definition result.redemption_or_transfer_amount equals $0.00
  definition result.acquisition_value equals $10,000.00
  definition result.reinvestment_in_eligible_institution equals false
  definition result.number_of_shareholders equals 1
  definition result.prior_ownership_percentage equals 100%
  definition result.net_asset_value_at_year_end equals $10,000.00
  definition result.entity_resident_in_tax_haven equals true
  definition result.tax_haven_difference_presumption_applies equals true
  assertion result.collective_investment_gain = $0.00
  assertion result.imputed_income_in_general_base = $1,500.00
```

## `NavarreImageRightsImputation` — artículo 52 bis

```catala
#[test]
declaration scope Test_W2NA23_Navarre_Image_Rights_At_Eighty_Five_Percent:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation

scope Test_W2NA23_Navarre_Image_Rights_At_Eighty_Five_Percent:
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.employment_income equals $850.00
  definition result.image_rights_consideration equals $150.00
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals $0.00
  definition result.withholding_on_imputation equals $0.00
  assertion result.image_rights_imputed_income = $0.00
  assertion result.image_rights_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Image_Rights_Below_Eighty_Five_Percent:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation

scope Test_W2NA23_Navarre_Image_Rights_Below_Eighty_Five_Percent:
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.employment_income equals $849.00
  definition result.image_rights_consideration equals $300.00
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals $200.00
  definition result.withholding_on_imputation equals $0.00
  assertion result.image_rights_imputed_income = $100.00
  assertion result.image_rights_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Image_Rights_Zero_Amounts:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation

scope Test_W2NA23_Navarre_Image_Rights_Zero_Amounts:
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.employment_income equals $0.00
  definition result.image_rights_consideration equals $0.00
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals $0.00
  definition result.withholding_on_imputation equals $0.00
  assertion result.image_rights_imputed_income = $0.00
  assertion result.image_rights_deduction_limit = $0.00

#[test]
declaration scope Test_W2NA23_Navarre_Image_Rights_Negative_Amount:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation

scope Test_W2NA23_Navarre_Image_Rights_Negative_Amount:
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.employment_income equals -$10.00
  definition result.image_rights_consideration equals $100.00
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals $50.00
  definition result.withholding_on_imputation equals $0.00
  assertion result.image_rights_imputed_income = $50.00
  assertion result.image_rights_deduction_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2NA23_Distributions_And_Available_Proceeds_Oracle:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation
scope Test_W2NA23_Distributions_And_Available_Proceeds_Oracle:
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.net_asset_value_at_year_end equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $120.00
  definition result.acquisition_value equals $100.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 501
  definition result.prior_ownership_percentage equals 5%
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.distributed_collective_investment_results equals $7.00
  definition result.sicav_capital_reduction_return equals $20.00
  definition result.sicav_share_value_increase equals $15.00
  definition result.sicav_undistributed_profits equals $12.00
  definition result.sicav_emission_premium_distribution equals $8.00
  assertion result.collective_investment_gain = $20.00
  assertion result.distributed_collective_investment_income = $7.00
  assertion result.sicav_capital_reduction_income = $15.00
  assertion result.sicav_emission_premium_income = $8.00
```