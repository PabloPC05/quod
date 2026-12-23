> Using Ss_reta_reduced_quota

# Tests (Coder) — W4-SS-06 RETA: cuota reducida por inicio de actividad (tarifa plana) y sus períodos

Fronteras cubiertas: dos y tres años desde el alta anterior, doce/veinticuatro/treinta y seis meses, mes vigesimoquinto, 33 por ciento, SMI − $0.01 / exacto / + $0.01 y cuota mensual de 80 euros.

```catala
#[test]
declaration scope Test_Reta_Reduced_Quota_80_Euros:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Reduced_Quota_80_Euros:
  definition result.registration_effective_date equals |2026-01-01|
  definition result.reference_date equals |2026-12-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $0.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $80.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 0
  assertion result.monthly_quota = $80.00
  assertion result.cessation_of_activity_and_training_contribution_due = false
  assertion result.contribution_base_for_benefits = $1,200.00

#[test]
declaration scope Test_Reta_Second_Period_Below_SMI:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Second_Period_Below_SMI:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-02-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $16,999.99
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals true
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $80.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 1
  assertion result.monthly_quota = $80.00
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_Reta_Prior_Year_Above_SMI:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Prior_Year_Above_SMI:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-02-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $16,999.99
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  # Ingreso del año previo exactamente igual a su SMI: el booleano estricto debe ser falso.
  definition result.prior_natural_year_income_below_interprofessional_wage equals false
  definition result.second_period_spans_two_natural_years equals true
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $80.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 1
  assertion result.monthly_quota = $0.00
  assertion result.regularisation_applies = true

#[test]
declaration scope Test_Reta_Twelve_Month_Boundary:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Twelve_Month_Boundary:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-01-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $0.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 0
  assertion result.monthly_quota = $80.00

#[test]
declaration scope Test_Reta_Leap_Day_Registration_Boundary:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Leap_Day_Registration_Boundary:
  definition result.registration_effective_date equals |2024-02-29|
  definition result.reference_date equals |2025-02-28|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals -$1.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 0
  assertion result.monthly_quota = $80.00

#[test]
declaration scope Test_Reta_Twenty_Four_Month_Boundary:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Twenty_Four_Month_Boundary:
  definition result.registration_effective_date equals |2024-01-01|
  definition result.reference_date equals |2026-01-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals true
  definition result.annual_net_computable_income equals $0.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 0
  assertion result.monthly_quota = $90.00

#[test]
declaration scope Test_Reta_Thirty_Six_Month_Boundary:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Thirty_Six_Month_Boundary:
  definition result.registration_effective_date equals |2024-01-01|
  definition result.reference_date equals |2027-01-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals true
  definition result.annual_net_computable_income equals $0.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 0
  assertion result.monthly_quota = $0.00

#[test]
declaration scope Test_Reta_Second_Period_At_SMI_Does_Not_Regularise:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Second_Period_At_SMI_Does_Not_Regularise:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-02-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $17,000.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 1
  assertion result.monthly_quota = $0.00
  assertion result.regularisation_applies = false

#[test]
declaration scope Test_Reta_Second_Period_Above_SMI_Regularises:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Second_Period_Above_SMI_Regularises:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-02-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $17,000.01
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 1
  assertion result.monthly_quota = $0.00
  assertion result.regularisation_applies = true

#[test]
declaration scope Test_Reta_Month_Twenty_Five_Uses_Second_Amount:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Month_Twenty_Five_Uses_Second_Amount:
  definition result.registration_effective_date equals |2024-01-01|
  definition result.reference_date equals |2026-02-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals true
  definition result.annual_net_computable_income equals $0.00
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $90.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 1
  assertion result.monthly_quota = $90.00

#[test]
declaration scope Test_Reta_Eligibility_Requires_Three_Years_After_Reduction:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Reta_Eligibility_Requires_Three_Years_After_Reduction:
  definition result.initial_registration equals false
  definition result.years_since_previous_registration equals 2
  definition result.requested_at_registration equals true
  definition result.family_member_up_to_second_degree equals false
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals true
  assertion result.reduced_quota_applies = false

#[test]
declaration scope Test_Reta_Eligibility_At_Three_Years:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Reta_Eligibility_At_Three_Years:
  definition result.initial_registration equals false
  definition result.years_since_previous_registration equals 3
  definition result.requested_at_registration equals true
  definition result.family_member_up_to_second_degree equals false
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals true
  assertion result.reduced_quota_applies = true

#[test]
declaration scope Test_Reta_Eligibility_Without_Registration_Request:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Reta_Eligibility_Without_Registration_Request:
  definition result.initial_registration equals true
  definition result.years_since_previous_registration equals 0
  definition result.requested_at_registration equals false
  definition result.family_member_up_to_second_degree equals false
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals false
  assertion result.reduced_quota_applies = false

#[test]
declaration scope Test_Reta_Prior_Year_At_SMI_Does_Not_Grant_Second_Period:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Reta_Prior_Year_At_SMI_Does_Not_Grant_Second_Period:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-02-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $16,999.99
  definition result.annual_minimum_interprofessional_wage equals $17,000.00
  # Ingreso del año previo exactamente igual a su SMI: el booleano estricto debe ser falso.
  definition result.prior_natural_year_income_below_interprofessional_wage equals false
  definition result.second_period_spans_two_natural_years equals true
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $80.00
  definition result.first_general_table_bracket_minimum_base equals $1,200.00
  definition result.months_of_the_second_period_affected_by_reduction equals 1
  assertion result.monthly_quota = $0.00
```
