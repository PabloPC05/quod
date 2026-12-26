> Using Navarre_attribution_regime

# Tests (Coder) — W2-NA-21 arts. 47 a 49

```catala
#[test]
declaration scope Test_NegativeMoneyEdge:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_NegativeMoneyEdge:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals $100
  definition result.positive_income_by_country_and_source equals $20
  definition result.negative_income_by_country_and_source equals -$50
  definition result.carryforward_negative_income equals $10
  definition result.members_count equals 2
  assertion result.attributable_income_per_member = $50
  assertion result.pending_negative_income = $40

#[test]
declaration scope Test_ZeroDivisorEdge:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_ZeroDivisorEdge:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals $0
  definition result.positive_income_by_country_and_source equals $20
  definition result.negative_income_by_country_and_source equals -$50
  definition result.carryforward_negative_income equals $10
  definition result.members_count equals 0
  assertion result.attributable_income_per_member = $0
  assertion result.pending_negative_income = $40
```
