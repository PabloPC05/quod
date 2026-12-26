> Using Ss_reta_reduced_quota

# Tests (Oracle) — W4-SS-06: cuota reducida por inicio de actividad

Casos deducidos del art. 38 ter LETA, fijado en `sources/aux/2026/BOE-A-2007-13409.md`, y de la
interfaz congelada en `docs/wave4_backlog/cotizaciones.json`. La cuota y el SMI anual son parámetros
del llamador; sus importes no se inventan.

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuotaEligibility_Initial_Registration_Requested:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Oracle_SsRetaReducedQuotaEligibility_Initial_Registration_Requested:
  definition result.initial_registration equals true
  definition result.years_since_previous_registration equals 0
  definition result.requested_at_registration equals true
  definition result.family_member_up_to_second_degree equals false
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals false
  assertion result.reduced_quota_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuotaEligibility_Two_Year_Absence_Boundary:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Oracle_SsRetaReducedQuotaEligibility_Two_Year_Absence_Boundary:
  definition result.initial_registration equals false
  definition result.years_since_previous_registration equals 2
  definition result.requested_at_registration equals true
  definition result.family_member_up_to_second_degree equals false
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals false
  assertion result.reduced_quota_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuotaEligibility_Three_Year_Absence_After_Prior_Reduction:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Oracle_SsRetaReducedQuotaEligibility_Three_Year_Absence_After_Prior_Reduction:
  definition result.initial_registration equals false
  definition result.years_since_previous_registration equals 3
  definition result.requested_at_registration equals true
  definition result.family_member_up_to_second_degree equals false
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals true
  assertion result.reduced_quota_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuotaEligibility_Family_Exclusion:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuotaEligibility
scope Test_Oracle_SsRetaReducedQuotaEligibility_Family_Exclusion:
  definition result.initial_registration equals true
  definition result.years_since_previous_registration equals 0
  definition result.requested_at_registration equals true
  definition result.family_member_up_to_second_degree equals true
  definition result.member_of_consecrated_life_institute equals false
  definition result.previously_enjoyed_reductions equals false
  assertion result.reduced_quota_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuota_First_Period_Twelve_Complete_Months:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Oracle_SsRetaReducedQuota_First_Period_Twelve_Complete_Months:
  definition result.registration_effective_date equals |2026-01-01|
  definition result.reference_date equals |2026-12-31|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals -$0.01
  definition result.annual_minimum_interprofessional_wage equals $18,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $160.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.months_of_the_second_period_affected_by_reduction equals 12
  assertion result.monthly_quota = $80.00
  assertion result.cessation_of_activity_and_training_contribution_due = false
  assertion result.contribution_base_for_benefits = $1,000.00
  assertion result.regularisation_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuota_Last_Day_Of_First_Complete_Year:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Oracle_SsRetaReducedQuota_Last_Day_Of_First_Complete_Year:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2025-12-31|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $0.00
  definition result.annual_minimum_interprofessional_wage equals $18,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $160.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.months_of_the_second_period_affected_by_reduction equals 12
  assertion result.monthly_quota = $80.00
  assertion result.cessation_of_activity_and_training_contribution_due = false
  assertion result.regularisation_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuota_Second_Period_Above_Smi_Threshold:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Oracle_SsRetaReducedQuota_Second_Period_Above_Smi_Threshold:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-01-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $18,000.01
  definition result.annual_minimum_interprofessional_wage equals $18,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $160.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.months_of_the_second_period_affected_by_reduction equals 12
  assertion result.monthly_quota = $0.00
  assertion result.cessation_of_activity_and_training_contribution_due = true
  assertion result.regularisation_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuota_Second_Period_Below_Smi_Threshold:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Oracle_SsRetaReducedQuota_Second_Period_Below_Smi_Threshold:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-01-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $17,999.99
  definition result.annual_minimum_interprofessional_wage equals $18,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $160.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.months_of_the_second_period_affected_by_reduction equals 12
  assertion result.monthly_quota = $80.00
  assertion result.cessation_of_activity_and_training_contribution_due = true
  assertion result.contribution_base_for_benefits = $1,000.00
  assertion result.regularisation_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaReducedQuota_Zero_Months_Affected_No_Regularisation:
  output result scope Ss_reta_reduced_quota.SsRetaReducedQuota
scope Test_Oracle_SsRetaReducedQuota_Zero_Months_Affected_No_Regularisation:
  definition result.registration_effective_date equals |2025-01-01|
  definition result.reference_date equals |2026-01-01|
  definition result.reduced_quota_applies equals true
  definition result.severe_disability_gender_violence_or_terrorism_victim equals false
  definition result.annual_net_computable_income equals $20,000.00
  definition result.annual_minimum_interprofessional_wage equals $18,000.00
  definition result.prior_natural_year_income_below_interprofessional_wage equals true
  definition result.second_period_spans_two_natural_years equals false
  definition result.monthly_reduced_quota equals $80.00
  definition result.monthly_reduced_quota_from_twenty_fifth_month equals $160.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.months_of_the_second_period_affected_by_reduction equals 0
  assertion result.regularisation_applies = false
```

Los 12/24/36 meses completos, el mes vigesimoquinto, la tasa de discapacidad del 33 % y las fechas
exactas de baja son condiciones parametrizadas o incorporadas en el alcance de este módulo; la
interfaz congelada solo recibe fechas, un booleano de circunstancias protegidas y cuota/SMI aportados
por el llamador. En particular, el umbral del 33 % no es una entrada numérica de esta interfaz.
