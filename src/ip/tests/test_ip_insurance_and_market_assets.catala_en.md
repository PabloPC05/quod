> Using Ip_insurance_and_market_assets

# Tests (Coder) — W5-IP-11

```catala
#[test]
declaration scope Test_Insurance_Surrender:
  output result scope Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue
scope Test_Insurance_Surrender:
  definition result.surrender_value equals $12,000.00
  definition result.policyholder_can_exercise_full_surrender equals true
  definition result.mathematical_provision_value equals $11,000.00
  definition result.temporary_policy_only_death_or_disability equals false
  definition result.annuity_capitalization_value equals $8,000.00
  definition result.annuity_comes_from_life_insurance equals false
  assertion result.insurance_value = $12,000.00
  assertion result.annuity_value = $8,000.00

#[test]
declaration scope Test_Insurance_Mathematical_Provision:
  output result scope Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue
scope Test_Insurance_Mathematical_Provision:
  definition result.surrender_value equals $12,000.00
  definition result.policyholder_can_exercise_full_surrender equals false
  definition result.mathematical_provision_value equals $11,000.00
  definition result.temporary_policy_only_death_or_disability equals false
  definition result.annuity_capitalization_value equals $8,000.00
  definition result.annuity_comes_from_life_insurance equals true
  assertion result.insurance_value = $11,000.00
  assertion result.annuity_value = $11,000.00

#[test]
declaration scope Test_Temporary_Risk_Policy_Excluded:
  output result scope Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue
scope Test_Temporary_Risk_Policy_Excluded:
  definition result.surrender_value equals $12,000.00
  definition result.policyholder_can_exercise_full_surrender equals true
  definition result.mathematical_provision_value equals $11,000.00
  definition result.temporary_policy_only_death_or_disability equals true
  definition result.annuity_capitalization_value equals $8,000.00
  definition result.annuity_comes_from_life_insurance equals true
  assertion result.insurance_value = $0.00
  assertion result.annuity_value = $0.00

#[test]
declaration scope Test_Movables_Official_Tables_Optional:
  output result scope Ip_insurance_and_market_assets.IpMarketValuedMovables
scope Test_Movables_Official_Tables_Optional:
  definition result.market_value equals $2,100.00
  definition result.uses_official_used_vehicle_tables equals true
  definition result.official_table_value equals $1,900.00
  assertion result.official_tables_applied = true
  assertion result.movables_value = $1,900.00

#[test]
declaration scope Test_Movables_Market_Value:
  output result scope Ip_insurance_and_market_assets.IpMarketValuedMovables
scope Test_Movables_Market_Value:
  definition result.market_value equals $2,100.00
  definition result.uses_official_used_vehicle_tables equals false
  definition result.official_table_value equals $1,900.00
  assertion result.official_tables_applied = false
  assertion result.movables_value = $2,100.00
```
