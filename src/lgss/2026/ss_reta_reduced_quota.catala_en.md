> Module Ss_reta_reduced_quota

# W4-SS-06 — RETA: cuota reducida por inicio de actividad (tarifa plana) y sus períodos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-06`; artículos: LETA 38 ter, RDL 13/2022 DT 5.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0d094da1f49007393d926fad15308fbd957144650998229d95213a4cb30c15e1`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration SsReducedQuotaPeriod:
  # Art. 38 ter.1, 2 y 10: período de disfrute de la cuota reducida aplicable a la fecha de
  # referencia.
  -- FirstPeriod
  -- SecondPeriod
  -- OutsideReducedQuotaPeriod

declaration scope SsRetaReducedQuotaEligibility:
  # Art. 38 ter, párrafo introductorio y apartados 3, 4 y 11: alta inicial o ausencia de alta en
  # los dos años inmediatamente anteriores, solicitud expresa en el alta, ausencia de alta durante
  # el período exigido y exclusiones de los familiares hasta el segundo grado y de los miembros de
  # institutos de vida consagrada.
  input initial_registration content boolean
  input years_since_previous_registration content integer
  input requested_at_registration content boolean
  input family_member_up_to_second_degree content boolean
  input member_of_consecrated_life_institute content boolean
  input previously_enjoyed_reductions content boolean
  internal required_absence_years content integer
  output reduced_quota_applies content boolean

declaration scope SsRetaReducedQuota:
  # Art. 38 ter.1, 2, 5, 6, 9 y 10: cuota reducida mensual, exención de la cotización por cese de
  # actividad y formación profesional, base de cotización a efectos de prestaciones y alcance de la
  # regularización del art. 308.1.c).
  input registration_effective_date content date
  input reference_date content date
  input reduced_quota_applies content boolean
  input severe_disability_gender_violence_or_terrorism_victim content boolean
  input annual_net_computable_income content money
  input annual_minimum_interprofessional_wage content money
  input prior_natural_year_income_below_interprofessional_wage content boolean
  input second_period_spans_two_natural_years content boolean
  input monthly_reduced_quota content money
  input monthly_reduced_quota_from_twenty_fifth_month content money
  input first_general_table_bracket_minimum_base content money
  input months_of_the_second_period_affected_by_reduction content integer
  internal months_since_registration content integer
  internal applicable_period content SsReducedQuotaPeriod
  internal income_below_interprofessional_wage content boolean
  output monthly_quota content money
  output cessation_of_activity_and_training_contribution_due content boolean
  output contribution_base_for_benefits content money
  output regularisation_applies content boolean
```
