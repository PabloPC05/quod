> Using Ip_taxpayer
> Using Fiscal_types

# Oracle — W5-IP-02 (arts. 2 y 5 LIP)

```catala
#[test]
declaration scope IpTaxpayerObligation_ratio_zero_Oracle:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope IpTaxpayerObligation_ratio_zero_Oracle:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 0.0
  definition result.is_state_representative_abroad equals false
  assertion result.obligation_type = Ip_taxpayer.IpObligationType.NoObligation
  assertion result.shares_located_in_spain = false

#[test]
declaration scope IpTaxpayerObligation_ratio_below_50_percent_Oracle:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope IpTaxpayerObligation_ratio_below_50_percent_Oracle:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 0.49
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = false
  assertion result.obligation_type = Ip_taxpayer.IpObligationType.NoObligation

#[test]
declaration scope IpTaxpayerObligation_ratio_at_50_percent_Oracle:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope IpTaxpayerObligation_ratio_at_50_percent_Oracle:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 0.5
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = true
  assertion result.obligation_type = Ip_taxpayer.IpObligationType.Real

#[test]
declaration scope IpTaxpayerObligation_ratio_above_50_percent_Oracle:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope IpTaxpayerObligation_ratio_above_50_percent_Oracle:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 0.51
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = true
  assertion result.obligation_type = Ip_taxpayer.IpObligationType.Real
```
