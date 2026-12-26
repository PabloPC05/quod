> Using Navarre_business_assets
> Using Fiscal_types

# Tests — W2-NA-16

```catala
#[test]
declaration scope Test_NavarreAffectedAssets_ZeroValue:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_NavarreAffectedAssets_ZeroValue:
  definition result.asset_value equals $0.00
  definition result.share_really_used_in_activity equals 100%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $0

#[test]
declaration scope Test_NavarreAffectedAssets_NegativeAsset:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_NavarreAffectedAssets_NegativeAsset:
  definition result.asset_value equals -$100.00
  definition result.share_really_used_in_activity equals 50%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = -$50.00

#[test]
declaration scope Test_NavarreAffectedAssets_ZeroShareDivisor:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_NavarreAffectedAssets_ZeroShareDivisor:
  definition result.asset_value equals $100.00
  definition result.share_really_used_in_activity equals 0%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $0

#[test]
declaration scope Test_NavarreAffectedAssets_PartialUse:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_NavarreAffectedAssets_PartialUse:
  definition result.asset_value equals $100.00
  definition result.share_really_used_in_activity equals 25%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $25.00

#[test]
declaration scope Test_NavarreAffectedAssets_ExcludedInstrument:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_NavarreAffectedAssets_ExcludedInstrument:
  definition result.asset_value equals $100.00
  definition result.share_really_used_in_activity equals 100%
  definition result.asset_is_equity_or_loan_instrument equals true
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $0

#[test]
declaration scope Test_NavarreAffectedAssets_PersonalLeisure:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_NavarreAffectedAssets_PersonalLeisure:
  definition result.asset_value equals $100.00
  definition result.share_really_used_in_activity equals 100%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals true
  assertion result.affected_asset_value = $0

#[test]
declaration scope Test_NavarreBusinessIndividualization:
  output result scope Navarre_business_assets.NavarreBusinessIndividualization

scope Test_NavarreBusinessIndividualization:
  definition result.business_income_amount equals -$25.00
  definition result.performs_habitual_personal_direct_management equals true
  assertion result.individual_business_income = -$25.00

#[test]
declaration scope Test_NavarreBusinessIndividualization_No_Direct_Management:
  output result scope Navarre_business_assets.NavarreBusinessIndividualization

scope Test_NavarreBusinessIndividualization_No_Direct_Management:
  definition result.business_income_amount equals $25.00
  definition result.performs_habitual_personal_direct_management equals false
  assertion result.individual_business_income = $0
```
