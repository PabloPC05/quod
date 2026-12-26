> Using Ip_insurance_and_market_assets

```catala
#[test]
declaration scope TestIpInsuranceRescueAndCapitalizedAnnuity_Oracle:
  output computation content Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue
scope TestIpInsuranceRescueAndCapitalizedAnnuity_Oracle:
  definition computation equals output of Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue with {
    -- surrender_value: $1,200
    -- policyholder_can_exercise_full_surrender: true
    -- mathematical_provision_value: $900
    -- temporary_policy_only_death_or_disability: false
    -- annuity_capitalization_value: $800
    -- annuity_comes_from_life_insurance: false
  }
  assertion (computation.insurance_value = $1,200)
  assertion (computation.annuity_value = $800)

#[test]
declaration scope TestIpInsuranceNoFullRescue_Oracle:
  output computation content Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue
scope TestIpInsuranceNoFullRescue_Oracle:
  definition computation equals output of Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue with {
    -- surrender_value: $1,200
    -- policyholder_can_exercise_full_surrender: false
    -- mathematical_provision_value: $900
    -- temporary_policy_only_death_or_disability: false
    -- annuity_capitalization_value: $800
    -- annuity_comes_from_life_insurance: true
  }
  assertion (computation.insurance_value = $900)
  assertion (computation.annuity_value = $900)

#[test]
declaration scope TestIpInsuranceTemporaryRiskOnly_Oracle:
  output computation content Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue
scope TestIpInsuranceTemporaryRiskOnly_Oracle:
  definition computation equals output of Ip_insurance_and_market_assets.IpInsuranceAndAnnuitiesValue with {
    -- surrender_value: $1,200
    -- policyholder_can_exercise_full_surrender: true
    -- mathematical_provision_value: $900
    -- temporary_policy_only_death_or_disability: true
    -- annuity_capitalization_value: $800
    -- annuity_comes_from_life_insurance: false
  }
  assertion (computation.insurance_value = $0)
  assertion (computation.annuity_value = $800)

#[test]
declaration scope TestIpMarketMovableValue_Oracle:
  output computation content Ip_insurance_and_market_assets.IpMarketValuedMovables
scope TestIpMarketMovableValue_Oracle:
  definition computation equals output of Ip_insurance_and_market_assets.IpMarketValuedMovables with {
    -- market_value: $4,250
    -- uses_official_used_vehicle_tables: false
    -- official_table_value: $3,900
  }
  assertion (computation.movables_value = $4,250)
  assertion (computation.official_tables_applied = false)

#[test]
declaration scope TestIpOfficialUsedVehicleTables_Oracle:
  output computation content Ip_insurance_and_market_assets.IpMarketValuedMovables
scope TestIpOfficialUsedVehicleTables_Oracle:
  definition computation equals output of Ip_insurance_and_market_assets.IpMarketValuedMovables with {
    -- market_value: $4,250
    -- uses_official_used_vehicle_tables: true
    -- official_table_value: $3,900
  }
  assertion (computation.movables_value = $3,900)
  assertion (computation.official_tables_applied = true)
```
