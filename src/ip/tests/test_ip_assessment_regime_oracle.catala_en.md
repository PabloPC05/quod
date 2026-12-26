> Using Ip_assessment_regime

```catala
#[test]
declaration scope TestIpDirectAssessmentMovablesPericial_Oracle:
  output computation content Ip_assessment_regime.IpBaseAssessmentRegime
scope TestIpDirectAssessmentMovablesPericial_Oracle:
  definition computation equals output of Ip_assessment_regime.IpBaseAssessmentRegime with {
    -- article_50_lgt_circumstances_present: false
    -- asset_class: Ip_assessment_regime.IpAssetClass.MovableMarketValued
    -- uses_official_tables_article_18: false
  }
  assertion (computation.assessment_regime = Ip_assessment_regime.IpAssessmentRegime.Direct)
  assertion (computation.pericial_valuation_available = true)

#[test]
declaration scope TestIpIndirectAssessmentExcludesPericialOther_Oracle:
  output computation content Ip_assessment_regime.IpBaseAssessmentRegime
scope TestIpIndirectAssessmentExcludesPericialOther_Oracle:
  definition computation equals output of Ip_assessment_regime.IpBaseAssessmentRegime with {
    -- article_50_lgt_circumstances_present: true
    -- asset_class: Ip_assessment_regime.IpAssetClass.OtherAssets
    -- uses_official_tables_article_18: false
  }
  assertion (computation.assessment_regime = Ip_assessment_regime.IpAssessmentRegime.Indirect)
  assertion (computation.pericial_valuation_available = false)

#[test]
declaration scope TestIpArtResidualPericialAvailable_Oracle:
  output computation content Ip_assessment_regime.IpBaseAssessmentRegime
scope TestIpArtResidualPericialAvailable_Oracle:
  definition computation equals output of Ip_assessment_regime.IpBaseAssessmentRegime with {
    -- article_50_lgt_circumstances_present: false
    -- asset_class: Ip_assessment_regime.IpAssetClass.ArtAntiqueOrResidual
    -- uses_official_tables_article_18: false
  }
  assertion (computation.assessment_regime = Ip_assessment_regime.IpAssessmentRegime.Direct)
  assertion (computation.pericial_valuation_available = true)

#[test]
declaration scope TestIpOfficialTablesExcludePericial_Oracle:
  output computation content Ip_assessment_regime.IpBaseAssessmentRegime
scope TestIpOfficialTablesExcludePericial_Oracle:
  definition computation equals output of Ip_assessment_regime.IpBaseAssessmentRegime with {
    -- article_50_lgt_circumstances_present: false
    -- asset_class: Ip_assessment_regime.IpAssetClass.MovableMarketValued
    -- uses_official_tables_article_18: true
  }
  assertion (computation.pericial_valuation_available = false)
```
