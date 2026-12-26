> Using Navarre_collective_investment_and_image_rights

# Tests de frontera — W2-NA-23

Los casos cubren los límites de 500 socios, 5 por ciento y 85 por ciento, junto con `negative_money` y `zero_divisor`.

```catala
#[test]
declaration scope Test_W2NA23_Coder_01_Reinversion_y_500_socios:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation
scope Test_W2NA23_Coder_01_Reinversion_y_500_socios:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals true
  definition result.entity_resident_in_tax_haven equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $120.00
  definition result.acquisition_value equals $100.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 501
  definition result.prior_ownership_percentage equals 5%
  definition result.net_asset_value_at_year_end equals $125.00
  assertion result.collective_investment_gain = $0.00
  assertion result.imputed_income_in_general_base = $0.00
```

```catala
#[test]
declaration scope Test_W2NA23_Coder_02_500_socios_sin_diferimiento:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation
scope Test_W2NA23_Coder_02_500_socios_sin_diferimiento:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals $120.00
  definition result.acquisition_value equals $100.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 500
  definition result.prior_ownership_percentage equals 5.01%
  definition result.net_asset_value_at_year_end equals $125.00
  definition result.entity_resident_in_tax_haven equals true
  assertion result.collective_investment_gain = $20.00
  assertion result.imputed_income_in_general_base = $25.00
```

```catala
#[test]
declaration scope Test_W2NA23_Coder_03_Cero_divisor_y_dinero_negativo:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation
scope Test_W2NA23_Coder_03_Cero_divisor_y_dinero_negativo:
  definition result.sicav_share_value_increase equals $0.00
  definition result.sicav_undistributed_profits equals $0.00
  definition result.reinvestment_proceeds_remain_unavailable_to_taxpayer equals false
  definition result.tax_haven_difference_presumption_applies equals false
  definition result.distributed_collective_investment_results equals $0.00
  definition result.sicav_capital_reduction_return equals $0.00
  definition result.sicav_emission_premium_distribution equals $0.00
  definition result.redemption_or_transfer_occurred equals true
  definition result.redemption_or_transfer_amount equals -$1.00
  definition result.acquisition_value equals $1.00
  definition result.reinvestment_in_eligible_institution equals true
  definition result.number_of_shareholders equals 0
  definition result.prior_ownership_percentage equals 0%
  definition result.net_asset_value_at_year_end equals -$1.00
  definition result.entity_resident_in_tax_haven equals true
  assertion result.collective_investment_gain = -$2.00
  assertion result.imputed_income_in_general_base = $0.00
```

```catala
#[test]
declaration scope Test_W2NA23_Coder_04_Imagen_bajo_85_por_ciento:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation
scope Test_W2NA23_Coder_04_Imagen_bajo_85_por_ciento:
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.employment_income equals $84.99
  definition result.image_rights_consideration equals $15.01
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals $50.00
  definition result.withholding_on_imputation equals $10.00
  assertion result.image_rights_imputed_income = -$24.99
```

```catala
#[test]
declaration scope Test_W2NA23_Coder_05_Imagen_en_85_por_ciento:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation
scope Test_W2NA23_Coder_05_Imagen_en_85_por_ciento:
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.employment_income equals $85.00
  definition result.image_rights_consideration equals $15.00
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals $50.00
  definition result.withholding_on_imputation equals $10.00
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_W2NA23_Coder_06_Dinero_negativo:
  output result scope Navarre_collective_investment_and_image_rights.NavarreImageRightsImputation
scope Test_W2NA23_Coder_06_Dinero_negativo:
  definition result.image_rights_were_assigned equals true
  definition result.employment_relationship_exists equals true
  definition result.employer_or_related_party_obtained_image_rights equals true
  definition result.foreign_or_spanish_image_rights_tax_paid equals $0.00
  definition result.spanish_gross_tax_on_image_rights_income equals $0.00
  definition result.image_rights_tax_paid_in_tax_haven equals false
  definition result.employment_income equals -$1.00
  definition result.image_rights_consideration equals $1.00
  definition result.amount_obtained_by_taxpayer_for_first_assignment equals -$2.00
  definition result.withholding_on_imputation equals -$1.00
  assertion result.image_rights_imputed_income = $2.00
```

```catala
#[test]
declaration scope Test_W2NA23_Distributions_And_Available_Proceeds:
  output result scope Navarre_collective_investment_and_image_rights.NavarreCollectiveInvestmentTaxation
scope Test_W2NA23_Distributions_And_Available_Proceeds:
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