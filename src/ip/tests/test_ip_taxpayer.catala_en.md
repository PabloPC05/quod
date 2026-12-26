> Module Test_Ip_taxpayer
> Using Ip_taxpayer
> Using Fiscal_types

# Tests (Coder) — W5-IP-02 Sujeto pasivo por obligación personal y real y ámbito territorial del impuesto

```catala
#[test]
declaration scope Test_W5IP02_Spanish_Real_Estate_0:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope Test_W5IP02_Spanish_Real_Estate_0:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 49.99%
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = false
  assertion result.taxes_worldwide_wealth = false

#[test]
declaration scope Test_W5IP02_Spanish_Real_Estate_1:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope Test_W5IP02_Spanish_Real_Estate_1:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 50%
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = true
  assertion result.taxes_worldwide_wealth = false

#[test]
declaration scope Test_W5IP02_Spanish_Real_Estate_2:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope Test_W5IP02_Spanish_Real_Estate_2:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 50.01%
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = true
  assertion result.taxes_worldwide_wealth = false

#[test]
declaration scope Test_W5IP02_Resident_Personal_Obligation:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope Test_W5IP02_Resident_Personal_Obligation:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals true
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 0%
  definition result.is_state_representative_abroad equals false
  assertion result.taxes_worldwide_wealth = true
#[test]
declaration scope Test_W5IP02_Spanish_Real_Estate_Zero:
  output result scope Ip_taxpayer.IpTaxpayerObligation

scope Test_W5IP02_Spanish_Real_Estate_Zero:
  definition result.residence_territory equals Fiscal_types.ResidenceTerritory.AbroadRegime
  definition result.opt_to_keep_personal_obligation equals false
  definition result.holds_assets_situated_in_spain equals false
  definition result.shares_spanish_real_estate_ratio equals 0%
  definition result.is_state_representative_abroad equals false
  assertion result.shares_located_in_spain = false
```
