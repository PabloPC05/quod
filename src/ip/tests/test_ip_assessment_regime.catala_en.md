> Using Ip_assessment_regime

# Tests (Coder) — W5-IP-15

```catala
#[test]
declaration scope Test_Direct_Assessment_Default:
  output result scope Ip_assessment_regime.IpBaseAssessmentRegime
scope Test_Direct_Assessment_Default:
  definition result.article_50_lgt_circumstances_present equals false
  definition result.asset_class equals OtherAssets
  definition result.uses_official_tables_article_18 equals false
  assertion result.assessment_regime = Direct
  assertion result.pericial_valuation_available = false

#[test]
declaration scope Test_Indirect_Assessment:
  output result scope Ip_assessment_regime.IpBaseAssessmentRegime
scope Test_Indirect_Assessment:
  definition result.article_50_lgt_circumstances_present equals true
  definition result.asset_class equals OtherAssets
  definition result.uses_official_tables_article_18 equals false
  assertion result.assessment_regime = Indirect
  assertion result.pericial_valuation_available = false

#[test]
declaration scope Test_Pericial_Valuation_For_Movable:
  output result scope Ip_assessment_regime.IpBaseAssessmentRegime
scope Test_Pericial_Valuation_For_Movable:
  definition result.article_50_lgt_circumstances_present equals false
  definition result.asset_class equals MovableMarketValued
  definition result.uses_official_tables_article_18 equals false
  assertion result.pericial_valuation_available = true

#[test]
declaration scope Test_Official_Tables_Preclude_Pericial_Valuation:
  output result scope Ip_assessment_regime.IpBaseAssessmentRegime
scope Test_Official_Tables_Preclude_Pericial_Valuation:
  definition result.article_50_lgt_circumstances_present equals false
  definition result.asset_class equals MovableMarketValued
  definition result.uses_official_tables_article_18 equals true
  assertion result.pericial_valuation_available = false
```
