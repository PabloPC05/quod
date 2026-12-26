> Using Ip_art_and_residual_assets

```catala
#[test]
declaration scope TestIpArtThresholdAgeZero_Oracle:
  output computation content Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope TestIpArtThresholdAgeZero_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpArtAndAntiquesValue with {
    -- market_value: $100
    -- is_original_work: false
    -- age_years: 0
    -- original_characteristics_unmodified: true
  }
  assertion (computation.qualifies_as_art_or_antique = false)
  assertion (computation.art_and_antiques_value = $0)

#[test]
declaration scope TestIpArtThresholdAgeNinetyNine_Oracle:
  output computation content Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope TestIpArtThresholdAgeNinetyNine_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpArtAndAntiquesValue with {
    -- market_value: $1,000
    -- is_original_work: false
    -- age_years: 99
    -- original_characteristics_unmodified: true
  }
  assertion (computation.qualifies_as_art_or_antique = false)
  assertion (computation.art_and_antiques_value = $0)

#[test]
declaration scope TestIpArtThresholdAgeOneHundred_Oracle:
  output computation content Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope TestIpArtThresholdAgeOneHundred_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpArtAndAntiquesValue with {
    -- market_value: $1,000
    -- is_original_work: false
    -- age_years: 100
    -- original_characteristics_unmodified: true
  }
  assertion (computation.qualifies_as_art_or_antique = false)
  assertion (computation.art_and_antiques_value = $0)

#[test]
declaration scope TestIpArtThresholdAgeOneHundredOne_Oracle:
  output computation content Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope TestIpArtThresholdAgeOneHundredOne_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpArtAndAntiquesValue with {
    -- market_value: $1,000
    -- is_original_work: false
    -- age_years: 101
    -- original_characteristics_unmodified: true
  }
  assertion (computation.qualifies_as_art_or_antique = true)
  assertion (computation.art_and_antiques_value = $1,000)

#[test]
declaration scope TestIpArtOriginalWork_Oracle:
  output computation content Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope TestIpArtOriginalWork_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpArtAndAntiquesValue with {
    -- market_value: $2,400
    -- is_original_work: true
    -- age_years: 0
    -- original_characteristics_unmodified: false
  }
  assertion (computation.qualifies_as_art_or_antique = true)
  assertion (computation.art_and_antiques_value = $2,400)

#[test]
declaration scope TestIpAntiqueAlteredCharacteristics_Oracle:
  output computation content Ip_art_and_residual_assets.IpArtAndAntiquesValue
scope TestIpAntiqueAlteredCharacteristics_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpArtAndAntiquesValue with {
    -- market_value: $2,400
    -- is_original_work: false
    -- age_years: 101
    -- original_characteristics_unmodified: false
  }
  assertion (computation.qualifies_as_art_or_antique = false)
  assertion (computation.art_and_antiques_value = $0)

#[test]
declaration scope TestIpResidualMarketPrice_Oracle:
  output computation content Ip_art_and_residual_assets.IpResidualAssetsValue
scope TestIpResidualMarketPrice_Oracle:
  definition computation equals output of Ip_art_and_residual_assets.IpResidualAssetsValue with {
    -- market_price: $3,456.78
  }
  assertion (computation.residual_assets_value = $3,456.78)
```
