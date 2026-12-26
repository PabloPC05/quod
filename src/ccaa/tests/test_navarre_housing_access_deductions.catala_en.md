# Tests Coder para W2-NA-42
> Using Navarre_housing_access_deductions

```catala
#[test]
declaration scope Test_W2NA42_ind_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_ind_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $0.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_ind_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_ind_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $21,999.99
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_ind_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_ind_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $22,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_ind_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_ind_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $22,000.01
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
#[test]
declaration scope Test_W2NA42_joint_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_joint_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $0.00
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_joint_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_joint_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $32,999.99
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_joint_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_joint_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $33,000.00
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_joint_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_joint_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $33,000.01
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
#[test]
declaration scope Test_W2NA42_minincome_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_minincome_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $0.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
#[test]
declaration scope Test_W2NA42_minincome_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_minincome_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $2,999.99
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
#[test]
declaration scope Test_W2NA42_minincome_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_minincome_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_minincome_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_minincome_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.01
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_transfers_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_transfers_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_transfers_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_transfers_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $59,999.99
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_transfers_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_transfers_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $60,000.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_transfers_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_transfers_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $60,000.01
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $0.00
#[test]
declaration scope Test_W2NA42_savings_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_savings_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_savings_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_savings_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $4,999.99
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_savings_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_savings_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $5,000.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_savings_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_savings_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $5,000.01
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $0.00
#[test]
declaration scope Test_W2NA42_assets_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_assets_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_assets_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_assets_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $89,999.99
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_assets_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_assets_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $90,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_assets_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_assets_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $90,000.01
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $0.00
#[test]
declaration scope Test_W2NA42_rentprice_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_rentprice_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $0.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_rentprice_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_rentprice_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $699.99
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_rentprice_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_rentprice_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $700.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $300.00
#[test]
declaration scope Test_W2NA42_rentprice_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_rentprice_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $700.01
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $0.00
#[test]
declaration scope Test_W2NA42_280_Cap_Zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_280_Cap_Zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $0.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
#[test]
declaration scope Test_W2NA42_280_Cap_Below:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_280_Cap_Below:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $559.98
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $279.99
#[test]
declaration scope Test_W2NA42_280_Cap_At:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_280_Cap_At:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $560.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_280_Cap_Above:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_280_Cap_Above:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $560.02
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
#[test]
declaration scope Test_W2NA42_NegativeAndZeroDivisor:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_NegativeAndZeroDivisor:
  # negative_money y zero_divisor.
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals -$1.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 0
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00


#[test]
declaration scope Test_W2NA42_ZeroDivisorOnly:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions

scope Test_W2NA42_ZeroDivisorOnly:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $300.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.8
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $300.00
  definition result.contract_holders_count equals 0
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2NA42_Access_Two_Consecutive_Years_Exhausted:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Access_Two_Consecutive_Years_Exhausted:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $0.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.SocialIntegrationProgram
  definition result.prior_consecutive_access_deduction_years equals 2
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_NA42_Census_Not_Blocked_After_Two_Years:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_NA42_Census_Not_Blocked_After_Two_Years:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $500.00
  definition result.taxpayer_income equals $10,000.00
  definition result.family_unit_income equals $10,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 2
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $500.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.housing_access_deduction = $250.00
```
