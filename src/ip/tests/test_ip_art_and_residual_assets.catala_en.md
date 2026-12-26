> Using Ip_art_and_residual_assets

# Tests (Coder) — W5-IP-12

```catala
#[test]
declaration scope Test_Original_Art_Qualifies:
  output result scope Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope Test_Original_Art_Qualifies:
  definition result.market_value equals $500.00
  definition result.is_original_work equals true
  definition result.age_years equals 0
  definition result.original_characteristics_unmodified equals false
  assertion result.qualifies_as_art_or_antique = true
  assertion result.art_and_antiques_value = $500.00

#[test]
declaration scope Test_Antique_Exactly_One_Hundred_Years:
  output result scope Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope Test_Antique_Exactly_One_Hundred_Years:
  definition result.market_value equals $500.00
  definition result.is_original_work equals false
  definition result.age_years equals 100
  definition result.original_characteristics_unmodified equals true
  assertion result.qualifies_as_art_or_antique = false
  assertion result.art_and_antiques_value = $0.00

#[test]
declaration scope Test_Antique_Ninety_Nine_Years:
  output result scope Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope Test_Antique_Ninety_Nine_Years:
  definition result.market_value equals $500.00
  definition result.is_original_work equals false
  definition result.age_years equals 99
  definition result.original_characteristics_unmodified equals true
  assertion result.qualifies_as_art_or_antique = false
  assertion result.art_and_antiques_value = $0.00

#[test]
declaration scope Test_Antique_One_Hundred_One_Years:
  output result scope Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope Test_Antique_One_Hundred_One_Years:
  definition result.market_value equals $500.00
  definition result.is_original_work equals false
  definition result.age_years equals 101
  definition result.original_characteristics_unmodified equals true
  assertion result.qualifies_as_art_or_antique = true
  assertion result.art_and_antiques_value = $500.00

#[test]
declaration scope Test_Antique_One_Hundred_Two_Years:
  output result scope Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope Test_Antique_One_Hundred_Two_Years:
  definition result.market_value equals $500.00
  definition result.is_original_work equals false
  definition result.age_years equals 102
  definition result.original_characteristics_unmodified equals true
  assertion result.qualifies_as_art_or_antique = true
  assertion result.art_and_antiques_value = $500.00

#[test]
declaration scope Test_Antique_Altered_Characteristics:
  output result scope Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope Test_Antique_Altered_Characteristics:
  definition result.market_value equals $500.00
  definition result.is_original_work equals false
  definition result.age_years equals 101
  definition result.original_characteristics_unmodified equals false
  assertion result.qualifies_as_art_or_antique = false
  assertion result.art_and_antiques_value = $0.00

#[test]
declaration scope Test_Residual_Assets_Price:
  output result scope Ip_art_and_residual_assets.IpResidualAssetsValue
scope Test_Residual_Assets_Price:
  definition result.market_price equals $0.00
  assertion result.residual_assets_value = $0.00

#[test]
declaration scope Test_Residual_Assets_Negative_Input_Preserved:
  output result scope Ip_art_and_residual_assets.IpResidualAssetsValue
scope Test_Residual_Assets_Negative_Input_Preserved:
  definition result.market_price equals -$1.00
  assertion result.residual_assets_value = -$1.00
```
