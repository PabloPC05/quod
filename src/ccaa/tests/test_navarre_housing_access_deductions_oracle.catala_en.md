> Using Navarre_housing_access_deductions

# Oracle ciego — W2-NA-42

Casos calculados desde el art. 68 quinquies del texto oficial fijado de Navarra. Se aplican las condiciones de edad, solicitud anticipada, ingresos, rentas, patrimonio y precio que figuran en el precepto.

```catala
#[test]
declaration scope Test_W2NA42_Navarre_taxpayer_income_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_taxpayer_income_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $0.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_taxpayer_income_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_taxpayer_income_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $19,999.99
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_taxpayer_income_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_taxpayer_income_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_taxpayer_income_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_taxpayer_income_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.01
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_family_unit_income_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_family_unit_income_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $30,000.00
  definition result.family_unit_income equals $0.00
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_family_unit_income_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_family_unit_income_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $30,000.00
  definition result.family_unit_income equals $29,999.99
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_family_unit_income_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_family_unit_income_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $30,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_family_unit_income_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_family_unit_income_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $30,000.00
  definition result.family_unit_income equals $30,000.01
  definition result.joint_filing equals true
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_general_base_plus_exempt_income_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_general_base_plus_exempt_income_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $0.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_general_base_plus_exempt_income_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_general_base_plus_exempt_income_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $2,999.99
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_general_base_plus_exempt_income_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_general_base_plus_exempt_income_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_general_base_plus_exempt_income_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_general_base_plus_exempt_income_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $3,000.01
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_transfer_income_last_five_years_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_transfer_income_last_five_years_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_transfer_income_last_five_years_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_transfer_income_last_five_years_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $59,999.99
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_transfer_income_last_five_years_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_transfer_income_last_five_years_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $60,000.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_transfer_income_last_five_years_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_transfer_income_last_five_years_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $60,000.01
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $0.00

#[test]
declaration scope Test_W2NA42_Navarre_savings_base_declared_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_savings_base_declared_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_savings_base_declared_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_savings_base_declared_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $4,999.99
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_savings_base_declared_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_savings_base_declared_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $5,000.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_savings_base_declared_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_savings_base_declared_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $5,000.01
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $0.00

#[test]
declaration scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $0.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $89,999.99
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $90,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_assets_value_excluding_business_assets_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $90,000.01
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $0.00

#[test]
declaration scope Test_W2NA42_Navarre_monthly_rent_price_zero:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_monthly_rent_price_zero:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $0.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_monthly_rent_price_minus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_monthly_rent_price_minus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $699.99
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_monthly_rent_price_at:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_monthly_rent_price_at:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $700.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_monthly_rent_price_plus_001:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_monthly_rent_price_plus_001:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $700.01
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $0.00

#[test]
declaration scope Test_W2NA42_Navarre_Zero_Holders:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_Zero_Holders:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 0
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_One_Holder:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_One_Holder:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals $600.00
  definition result.taxpayer_income equals $20,000.00
  definition result.family_unit_income equals $30,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals $10,000.00
  definition result.transfer_income_last_five_years equals $0.00
  definition result.savings_base_declared equals $0.00
  definition result.assets_value_excluding_business_assets equals $10,000.00
  definition result.monthly_rent_price equals $600.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $280.00
  assertion result.housing_access_deduction = $300.00

#[test]
declaration scope Test_W2NA42_Navarre_Negative_Money:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_W2NA42_Navarre_Negative_Money:
  definition result.tenant_completed_age equals 30
  definition result.monthly_rent_paid equals -$100.00
  definition result.taxpayer_income equals -$1,000.00
  definition result.family_unit_income equals -$1,000.00
  definition result.joint_filing equals false
  definition result.weighted_family_income_over_sara equals 0.9
  definition result.housing_access_category equals Navarre_housing_access_deductions.NavarreHousingAccessCategory.HousingCensusOrProtectedTenant
  definition result.prior_consecutive_access_deduction_years equals 0
  definition result.general_base_plus_exempt_income equals -$1,000.00
  definition result.transfer_income_last_five_years equals -$1.00
  definition result.savings_base_declared equals -$1.00
  definition result.assets_value_excluding_business_assets equals -$1.00
  definition result.monthly_rent_price equals -$1.00
  definition result.contract_holders_count equals 1
  definition result.advance_payment_requested equals true
  assertion result.emancipation_deduction = $0.00
  assertion result.housing_access_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA42_Access_Two_Consecutive_Years_Exhausted:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_Oracle_Navarre_W2NA42_Access_Two_Consecutive_Years_Exhausted:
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
declaration scope Test_NA42_Census_Not_Blocked_After_Two_Years_Oracle:
  output result scope Navarre_housing_access_deductions.NavarreHousingAccessDeductions
scope Test_NA42_Census_Not_Blocked_After_Two_Years_Oracle:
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
