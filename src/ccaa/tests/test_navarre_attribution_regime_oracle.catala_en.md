> Using Navarre_attribution_regime

# Tests (Oracle) — W2-NA-21

Casos calculados manualmente desde `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, arts. 47 a 49,
con la interfaz congelada en `docs/wave2_backlog/navarra.json`. La renta mantiene la naturaleza de
su fuente (art. 48); a falta de pactos fehacientes, se divide en partes iguales (art. 49.2). El exceso
de renta negativa sobre la positiva de igual país y fuente se suma al saldo negativo pendiente
(art. 49.1.3.ª).

```catala
#[test]
declaration scope Test_Navarre_W2NA21_Equal_Attribution_Three_Members:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_Navarre_W2NA21_Equal_Attribution_Three_Members:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals $1,200.00
  definition result.positive_income_by_country_and_source equals $500.00
  definition result.negative_income_by_country_and_source equals $200.00
  definition result.carryforward_negative_income equals $50.00
  definition result.members_count equals 3
  assertion result.attributable_income_per_member = $400.00
  assertion result.pending_negative_income = $50.00

#[test]
declaration scope Test_Navarre_W2NA21_Equal_Attribution_Single_Member:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_Navarre_W2NA21_Equal_Attribution_Single_Member:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals $900.00
  definition result.positive_income_by_country_and_source equals $0.00
  definition result.negative_income_by_country_and_source equals $0.00
  definition result.carryforward_negative_income equals $0.00
  definition result.members_count equals 1
  assertion result.attributable_income_per_member = $900.00
  assertion result.pending_negative_income = $0.00

#[test]
declaration scope Test_Navarre_W2NA21_Zero_Member_Divisor_Is_Protected:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_Navarre_W2NA21_Zero_Member_Divisor_Is_Protected:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals $900.00
  definition result.positive_income_by_country_and_source equals $0.00
  definition result.negative_income_by_country_and_source equals $0.00
  definition result.carryforward_negative_income equals $0.00
  definition result.members_count equals 0
  assertion result.attributable_income_per_member = $900.00
  assertion result.pending_negative_income = $0.00

#[test]
declaration scope Test_Navarre_W2NA21_Negative_Income_Excess_Carries_Forward:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_Navarre_W2NA21_Negative_Income_Excess_Carries_Forward:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals -$300.00
  definition result.positive_income_by_country_and_source equals $200.00
  definition result.negative_income_by_country_and_source equals $500.00
  definition result.carryforward_negative_income equals $100.00
  definition result.members_count equals 2
  assertion result.attributable_income_per_member = -$150.00
  # El exceso negativo es 500 - 200 = 300; con 100 ya pendiente, el saldo es 400.
  assertion result.pending_negative_income = $400.00

#[test]
declaration scope Test_Navarre_W2NA21_Negative_Money_No_Excess:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_Navarre_W2NA21_Negative_Money_No_Excess:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals -$100.00
  definition result.positive_income_by_country_and_source equals $600.00
  definition result.negative_income_by_country_and_source equals $200.00
  definition result.carryforward_negative_income equals $75.00
  definition result.members_count equals 2
  assertion result.attributable_income_per_member = -$50.00
  assertion result.pending_negative_income = $75.00

#[test]
declaration scope Test_Navarre_W2NA21_Negative_Carryforward_Input:
  output result scope Navarre_attribution_regime.NavarreAttributionRegime

scope Test_Navarre_W2NA21_Negative_Carryforward_Input:
  definition result.entity_carries_out_business_or_professional_activity equals false
  definition result.member_carries_out_activity equals false
  definition result.member_attribution_share equals 0.0
  definition result.entity_is_income_attribution_regime equals true
  definition result.attributed_income_amount equals $0.00
  definition result.positive_income_by_country_and_source equals $0.00
  definition result.negative_income_by_country_and_source equals $0.00
  definition result.carryforward_negative_income equals -$25.00
  definition result.members_count equals 1
  assertion result.attributable_income_per_member = $0.00
  assertion result.pending_negative_income = -$25.00
```
