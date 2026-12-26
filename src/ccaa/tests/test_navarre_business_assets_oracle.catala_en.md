> Using Navarre_business_assets

# Tests (Oracle) — W2-NA-16 · arts. 37 y 38

Los casos se calculan desde el texto fijado de los arts. 37 y 38 en
`sources/ccaa/2026/navarra/BON-n-2008-90013.md`. Un bien parcialmente utilizado queda afecto solo
por la proporción realmente usada; los activos de participación o crédito y los bienes de uso
personal/recreo no quedan afectos. Los rendimientos se individualizan a quien dirige habitual,
personal y directamente la actividad.

```catala
#[test]
declaration scope Test_W2NA16_Navarre_Affected_Asset_Half_Use:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_W2NA16_Navarre_Affected_Asset_Half_Use:
  definition result.asset_value equals $10,000.00
  definition result.share_really_used_in_activity equals 50%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $5,000.00

#[test]
declaration scope Test_W2NA16_Navarre_Zero_Affected_Share:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_W2NA16_Navarre_Zero_Affected_Share:
  definition result.asset_value equals $10,000.00
  definition result.share_really_used_in_activity equals 0%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $0.00

#[test]
declaration scope Test_W2NA16_Navarre_Excluded_Equity_Asset:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_W2NA16_Navarre_Excluded_Equity_Asset:
  definition result.asset_value equals $10,000.00
  definition result.share_really_used_in_activity equals 100%
  definition result.asset_is_equity_or_loan_instrument equals true
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = $0.00

#[test]
declaration scope Test_W2NA16_Navarre_Negative_Asset_Value:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_W2NA16_Navarre_Negative_Asset_Value:
  definition result.asset_value equals -$1,000.00
  definition result.share_really_used_in_activity equals 50%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals false
  assertion result.affected_asset_value = -$500.00

#[test]
declaration scope Test_W2NA16_Navarre_Leisure_Asset_Excluded:
  output result scope Navarre_business_assets.NavarreAffectedAssets

scope Test_W2NA16_Navarre_Leisure_Asset_Excluded:
  definition result.asset_value equals $8,000.00
  definition result.share_really_used_in_activity equals 100%
  definition result.asset_is_equity_or_loan_instrument equals false
  definition result.asset_used_for_personal_leisure equals true
  assertion result.affected_asset_value = $0.00

#[test]
declaration scope Test_W2NA16_Navarre_Income_Individualized_To_Active_Manager:
  output result scope Navarre_business_assets.NavarreBusinessIndividualization

scope Test_W2NA16_Navarre_Income_Individualized_To_Active_Manager:
  definition result.business_income_amount equals $12,345.67
  definition result.performs_habitual_personal_direct_management equals true
  assertion result.individual_business_income = $12,345.67

#[test]
declaration scope Test_W2NA16_Navarre_Income_Not_Individualized_To_Nonmanager:
  output result scope Navarre_business_assets.NavarreBusinessIndividualization

scope Test_W2NA16_Navarre_Income_Not_Individualized_To_Nonmanager:
  definition result.business_income_amount equals $12,345.67
  definition result.performs_habitual_personal_direct_management equals false
  assertion result.individual_business_income = $0.00
```
